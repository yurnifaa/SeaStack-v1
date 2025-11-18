import string
from lexer_token import Token
from delimiters import Delimiters

class LiteralHandler:
    """
    Handles the DFA logic for PARCH ('c') and SCROLL ("string") literals.
    
    Corrections:
    - Line 4 ("Hello + \n"): Now an ERROR. The string is rejected, but \n remains valid.
    - Line 5 ("Hi... \n \t \d"): VALID. Splits tokens correctly.
    - Errors: Logged to console but HIDDEN from the Token Table (returns []).
    """

    # --- Utility Functions ---
    def _get_parch_body_allowed(self):
        delims = Delimiters._get_delimiters()
        return delims["ASCII"] - set("'\n\r")

    def _get_parch_end_delims(self):
        delims = Delimiters._get_delimiters()
        return delims["WHITESPACE"] | set("!:")

    def _get_scroll_body_allowed(self):
        delims = Delimiters._get_delimiters()
        return delims["ASCII"] - set("\"\\\n\r")

    def _get_scroll_delims(self):
        return Delimiters._get_delimiters()["SCR_DELIM"]

    # --- Error Utility ---
    def _error_token(self, message, current_text=""):
        """
        Logs an error and returns an EMPTY LIST [].
        This ensures the invalid token does NOT appear in the Token Table,
        but the error message still appears in the Compiler Logs.
        """
        error_char = self.current_char if self.current_char is not None else "EOF"
        err_col = max(1, self.col - 1)
        
        # Attach error to the text we found so far
        error_token = Token("ERROR", current_text + error_char, self.line, err_col, message)
        self.errors.append(error_token)
        
        return []

    # =========================================================================
    # PARCH LITERAL (Single Character)
    # =========================================================================
    def p283(self):
        if self.current_char == "'":
            self.advance()
            return self.p284()
        return self._error_token("Internal Error: Expected opening single quote.")

    def p284(self):
        # 1. Check Empty ('')
        if self.current_char == "'":
            err = self._error_token("Parch literal cannot be empty.", current_text="'")
            self.advance() 
            return err

        # 2. Check Valid Char
        if self.current_char is not None and self._comp_delims(self._get_parch_body_allowed()):
            self.advance() 
            
            # 3. Expect Closing Quote
            if self.current_char == "'":
                self.advance() 
                return self.p285()
            
            return self._error_token("Parch literal must contain only one character.")

        if self.current_char == '\n':
            return self._error_token("Unterminated Parch literal. Newline not allowed.")
            
        return self._error_token("Invalid character in Parch literal.")

    def p285(self):
        if self._comp_delims(self._get_parch_end_delims()):
            return self.p286()
        
        char = self.current_char if self.current_char is not None else "EOF"
        return self._error_token(f"Invalid character '{char}' after Parch literal. Expected delimiter.")

    def p286(self):
        return [Token("PARCH-lit", self.current_token_text(), self.line, self.col)]

    # =========================================================================
    # SCROLL LITERAL (Splitting Logic)
    # =========================================================================

    def s287(self):
        """Entry: Consumes opening quote."""
        if self.current_char == '"':
            self.advance() # Consume opening "
            
            # [CHECK] Empty Literal ("")
            if self.current_char == '"':
                err = self._error_token("Scroll literal cannot be empty.", current_text='"')
                self.advance() # Consume closing " to prevent loops
                return err

            # Start Body
            return self.s288(current_text='"', start_line=self.line, start_col=self.col-1)
            
        return self._error_token("Internal Error: Expected opening double quote.")

    def s288(self, current_text, start_line, start_col):
        """State 288: Scroll Body."""
        
        while self.current_char is not None:
            # 1. Closing Quote -> Finish
            if self.current_char == '"':
                self.advance()
                return self.s289(current_text + '"', start_line, start_col)

            # 2. Escape Sequence -> Handle split
            if self.current_char == '\\':
                self.advance()
                return self.s291(current_text, start_line, start_col)
            
            # 3. Literal Newline -> ERROR
            if self.current_char == '\n':
                # [FIXED] "Hello" case: Unterminated string.
                # We report the error for "Hello" but do NOT consume \n.
                # The lexer loop will pick up \n as a separate NEWLINE token.
                return self._error_token("Unterminated Scroll literal. Newline not allowed.", current_text)

            # 4. Valid Body Character (Letters, Space, Symbols)
            if self._comp_delims(self._get_scroll_body_allowed()):
                current_text += self.current_char
                self.advance()
                continue
            
            # Fallback error
            err_char = self.current_char
            self.advance()
            return self._error_token(f"Invalid character '{err_char}' in Scroll literal.", current_text)

        return self._error_token("Unclosed Scroll literal.", current_text)

    def s291(self, current_text, start_line, start_col):
        """State 291: Check Escape Char."""
        if self.current_char is None:
            return self._error_token("Incomplete escape sequence.", current_text)

        char = self.current_char

        # [SPLIT] Tokens on \n, \t, \d
        if char in ['n', 't', 'd']:
            self.advance()
            return self.s292(current_text, start_line, start_col, escape_char=char)

        # [KEEP] Other escapes (like \" or \\) in the string
        if char == '"': 
            self.advance()
            return self.s288(current_text + '"', start_line, start_col)

        if char == '\\':
            self.advance()
            return self.s288(current_text + '\\', start_line, start_col)
            
        return self._error_token(f"Invalid escape sequence \\{char}", current_text)

    def s292(self, current_text, start_line, start_col, escape_char):
        """State 292: Perform Split."""
        tokens = []
        
        # 1. Emit current text part (if valid)
        # Emit if it has content, or if it's just the opening quote (SCROLL-lit: ")
        if len(current_text) > 0:
             tokens.append(Token("SCROLL-lit", current_text, start_line, start_col))

        # 2. Emit Special Token
        if escape_char == 'n':
            tokens.append(Token("NEWLINE", "\\n", self.line, self.col))
        elif escape_char == 't':
            tokens.append(Token("TAB", "\\t", self.line, self.col))
        elif escape_char == 'd':
            tokens.append(Token("DOUBLE_QUOTE", '"', self.line, self.col))
        
        # 3. Continue with empty buffer
        tokens.extend(self.s288("", self.line, self.col))
        return tokens

    def s289(self, current_text, start_line, start_col):
        """State 289: Delimiter Check."""
        
        final_tokens = [Token("SCROLL-lit", current_text, start_line, start_col)]
        
        if self._comp_delims(self._get_scroll_delims()):
            return final_tokens
        
        # Log Error for delimiter, but return valid token to table
        char = self.current_char if self.current_char is not None else "EOF"
        error_token = Token(
            "ERROR", 
            self.current_token_text() + char,
            self.line, 
            self.col, 
            f"Invalid character '{char}' after Scroll literal."
        )
        self.errors.append(error_token)
        
        return final_tokens