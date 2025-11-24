import string
from lexer_token import Token
from handlers.delimiters import Delimiters

# =========================================================================================
# SCROLL and PARCH TD: ENTRY POINT
# Key Behaviors:
# - Token Splitting: \n -> "newline", \t -> "tab", \d -> "double quotation".
# - Errors: Logged but hidden from the table (returns []).
# - Validates delimiters strictly.
# =========================================================================================

class LiteralHandler:

    # --- Utility Functions ---
    def _get_parch_end_delims(self):
        delims = Delimiters._get_delimiters()
        return Delimiters._get_delimiters()["PARCH_DELIM"]

    def _get_scroll_body_allowed(self):
        delims = Delimiters._get_delimiters()
        return delims["ASCII"] - set("\"\\\n\r")

    def _get_scroll_delims(self):
        return Delimiters._get_delimiters()["SCR_DELIM"]

    # --- Error Utility ---
    def _error_token(self, message, current_text=""):
        """Logs error and returns empty list (hides from table)."""
        error_char = self.current_char if self.current_char is not None else ""        
        # Fix: We calculate err_col but we DO NOT append error_char to the token text anymore.
        err_col = max(1, self.col - 1)
        
        # CHANGED: 'current_text' is used alone. 
        # We no longer do 'current_text + error_char' to avoid "EOF" or invalid chars in the token.
        error_token = Token("ERROR", current_text, self.line, err_col, message)
        self.errors.append(error_token)
        
        return []

    # =========================================================================
    # PARCH LITERAL (Single Character)
    # =========================================================================
    def p283(self):
        if self.current_char == "'":
            self.advance()
            return self.p284()

    def p284(self):
        # 1. Check Empty ('')
        if self.current_char == "'":
            err = self._error_token(f"Invalid PARCH-Lit") 
            # REMOVED: self.advance() 
            return err
        
        # 2. Consume the character inside
        if self.current_char is not None:
            self.advance() 
            return self.p285()

        err_token = Token(
            "ERROR", 
            "'",          # The lexeme causing the issue
            self.line, 
            self.col - 1, # Point back to the opening quote we just consumed
            "Invalid PARCH-Lit"
        )
        self.errors.append(err_token)
        return []

    def p285(self):
        # 1. Check if we are at the closing quote
        if self.current_char == "'":
            
            # --- PEEK LOGIC ---
            next_pos = self.pos + 1
            if next_pos < len(self.text):
                peek_char = self.text[next_pos]
            else:
                peek_char = None 
            
            valid_delims = self._get_parch_end_delims() 

            # 2. Check Neighbor
            if peek_char is None or peek_char in valid_delims:
                self.advance() 
                return self.p286()
            
            else:
                # ERROR 1: Invalid Neighbor (e.g., 'a' followed by +)
                # FIX: We construct the full literal text ('a') as the error lexeme
                # instead of using the peek_char (+).
                
                # current_token_text() has "'a", we add current_char "'" to make "'a'"
                full_text = self.current_token_text() + "'"
                
                err_token = Token(
                    "ERROR", 
                    full_text, 
                    self.line, 
                    self.col - 1, 
                    f"Invalid PARCH-Lit"
                )
                self.errors.append(err_token)
                
                # Consume the closing quote so we move forward
                self.advance() 
                return []

        # 3. Malformed Literal Case (e.g., 'da)
        else:    
            char = self.current_char if self.current_char is not None else "EOF"
            
            # ERROR 2: Invalid char inside literal (e.g., the 'a' in 'da)
            # Current self.col is exactly on 'a' (11).
            # We use self.col directly (no subtraction).
            err_token = Token(
                "ERROR", 
                char, 
                self.line, 
                self.col - 1, # <--- Points exactly to 'a'
                f"Invalid PARCH-Lit"
            )
            self.errors.append(err_token)
            
            return []
    
    def p286(self):
        return [Token("PARCH-lit", self.current_token_text(), self.line, self.col - 1)]

    # =========================================================================
    # SCROLL LITERAL (Double Quoted String)
    # =========================================================================

    def s287(self):
        """Entry: Consumes opening quote."""
        if self.current_char == '"':
            self.advance() 
            
            # Check Empty ("")
            if self.current_char == '"':              
                # --- FIX FOR EMPTY STRING ERRORS (Cols 12 & 13) ---
                
                # 1. Error for the literal '""' (Point to Opening Quote: Col 12)
                # self.col is currently at the closing quote.
                lit_col = self.col - 1
                lit_err = Token(
                    "ERROR", 
                    '""', 
                    self.line, 
                    lit_col, 
                    "Invalid SCROLL literal"
                )
                self.errors.append(lit_err)

                # 2. Error for the character '"' (Point to Closing Quote: Col 13)
                # This treats the second quote as the invalid char.
                char_col = self.col
                char_err = Token(
                    "ERROR", 
                    '"', 
                    self.line, 
                    char_col, 
                    "Invalid character '\"'"
                )
                self.errors.append(char_err)

                # Consume the closing quote so we don't loop on it
                # FIX: We now explicitly pass '""' as the current_text
                err = self._error_token("Invalid SCROLL-Lit", current_text='""')
                self.advance() 
                return []

            return self.s288(current_text='"', start_line=self.line, start_col=self.col-1)
            
        return self._error_token("Internal Error: Expected opening double quote.")

    def s288(self, current_text, start_line, start_col):
        """State 288: Scroll Body."""
        while self.current_char is not None:
            if self.current_char == '"':
                self.advance()
                return self.s289(current_text + '"', start_line, start_col)

            if self.current_char == '\\':
                self.advance()
                return self.s291(current_text, start_line, start_col)
            
            if self.current_char == '\n':
                # Updated message
                return self._error_token("Invalid SCROLL literal", current_text)

            if self._comp_delims(self._get_scroll_body_allowed()):
                current_text += self.current_char
                self.advance()
                continue
            
            err_char = self.current_char
            self.advance()
            return self._error_token(f"Invalid character '{err_char}' in Scroll literal.", current_text)

        # Updated message for EOF case
        return self._error_token("Invalid SCROLL literal", current_text)

    def s291(self, current_text, start_line, start_col):
        """State 291: Check Escape Char."""
        if self.current_char is None:
            return self._error_token("Incomplete escape sequence.", current_text)

        char = self.current_char

        if char in ['n', 't', 'd']:
            self.advance()
            return self.s292(current_text, start_line, start_col, escape_char=char)

        if char == '"': 
            self.advance()
            return self.s288(current_text + '"', start_line, start_col)

        if char == '\\':
            self.advance()
            return self.s288(current_text + '\\', start_line, start_col)
            
        return self._error_token(f"Invalid escape sequence \\{char}", current_text)

    def s292(self, current_text, start_line, start_col, escape_char):
        tokens = []
        if len(current_text) > 0:
             tokens.append(Token("SCROLL-lit", current_text, start_line, start_col))

        if escape_char == 'n':
            tokens.append(Token("newline", "\\n", self.line, self.col - 1))
        elif escape_char == 't':
            tokens.append(Token("tab", "\\t", self.line, self.col - 1))
        elif escape_char == 'd':
            tokens.append(Token("double quotation", '\\d', self.line, self.col - 1))
        
        tokens.extend(self.s288("", self.line, self.col))
        return tokens

    def s289(self, current_text, start_line, start_col):
        """State 289: Delimiter Check."""
        
        final_tokens = self.s290(current_text, start_line, start_col)
        
        if self._comp_delims(self._get_scroll_delims()):
            return final_tokens
        
        char = self.current_char if self.current_char is not None else "EOF"
        
        # --- FIX FOR STANDARD STRING ERRORS (Cols 11 & 12) ---

        # 1. Error for Literal (Point to Closing Quote: Col 11)
        lit_error_col = self.col - 1
        token_error = Token(
            "ERROR", 
            current_text, 
            start_line, 
            lit_error_col, 
            "Invalid SCROLL literal"
        )
        self.errors.append(token_error)

        # 2. Error for Neighbor (Point to Neighbor: Col 12)
        neighbor_error_col = self.col 
        char_error = Token(
            "ERROR",
            char,
            self.line,
            neighbor_error_col,
            f"Invalid character '{char}'"
        )
        self.errors.append(char_error)
        
        # Log Error for delimiter (Invalid Character)
        char = self.current_char if self.current_char is not None else "EOF"
        error_token = Token(
            "ERROR", 
            self.current_token_text(),
            self.line, 
            self.col - 1, 
            f"Invalid SCROLL-Lit"
        )
        self.errors.append(error_token)
        
        return []

    def s290(self, current_text, start_line, start_col):
        return [Token("SCROLL-lit", current_text, start_line, start_col)]