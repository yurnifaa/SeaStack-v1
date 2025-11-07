import sys

# --- Token Class ---
class Token:
    """
    Represents a single token with its type, value, line, and column.
    """
    def __init__(self, type, value, line, col, error_msg=None):
        self.type = type
        self.value = value
        self.line = line
        self.col = col
        self.error_msg = error_msg # Used for "ERROR" tokens

    def __repr__(self):
        return f"Token({self.type}, '{self.value}', L{self.line}:C{self.col})"

# --- Lexer Class ---
class Lexer:
    def __init__(self, text):
        self.text = text
        self.pos = 0
        self.line = 1
        self.col = 1
        self.current_char = self.text[self.pos] if self.pos < len(self.text) else None
        # Symbol Table for identifiers (e.g., my_var -> id1)
        self.identifier_table = {}
        # We will build a list of tokens and errors
        self.tokens = []
        self.errors = []

    # --- Helper Methods ---
    def advance(self):
        """ Moves the 'pos' pointer and updates line/col. """
        if self.current_char == '\n':
            self.line += 1
            self.col = 1
        else:
            self.col += 1
            
        self.pos += 1
        if self.pos < len(self.text):
            self.current_char = self.text[self.pos]
        else:
            self.current_char = None

    def peek(self):
        """ Looks at the next character without consuming the current one. """
        peek_pos = self.pos + 1
        if peek_pos < len(self.text):
            return self.text[peek_pos]
        return None

    # METHODS FOR BACKTRACKING
    def save(self):
        """ Saves the current lexer state for backtracking. """
        return (self.pos, self.line, self.col, self.current_char)

    def restore(self, state):
        """ Restores the lexer state from a saved point. """
        self.pos, self.line, self.col, self.current_char = state

    # --- START OF MODIFIED SECTION ---
    def skip_comment(self):
        """ 
        TODO: [Task for Team Member]
        Implement the logic for skipping single-line (~) and multi-line (~( ... )~) comments.
        This function should follow the "G. Comment Literals" diagram (Page 84) in the PDF.

        1.  Check if self.current_char is '~'.
        2.  If it is, 'peek()' to check for a '('.
        3.  If 'multi-line' (~():
            -   Loop and 'advance()' until you find a ')' followed by a '~'.
            -   Handle the case of an 'unterminated multi-line comment' (an error).
            -   Add the skipped comment to 'self.tokens' as a "comment_multi" token.
            -   Return True (to signal a comment was skipped).
        4.  If 'single-line' (~):
            -   Loop and 'advance()' until you find a '\n' (newline).
            -   Add the skipped comment to 'self.tokens' as a "comment_single" token.
            -   Return True (to signal a comment was skipped).
        5.  If self.current_char is not '~', just 'return False'.
        """
        # For now, just return False. The main tokenize() loop will
        # see this and report the '~' as an 'invalid character'.
        return False
    # --- END OF MODIFIED SECTION ---

    def _make_number(self):
        """ Handles COIN and DIME literals (DFA pg 81, 83). """
        # This is a stub... haven't implemented this logic yet.
        # For now, just consume the first char and return an error
        # to prevent an infinite loop.
        # TODO: Build the full number DFA
        char = self.current_char
        line, col = self.line, self.col
        self.advance()
        self.errors.append(Token("ERROR", char, line, col, "number parsing is not implemented"))
        return
            
    def _make_identifier(self):
        """ Handles identifiers (DFA pg 79). """
        line, col = self.line, self.col
        result = ""
        
        if not (self.current_char.islower() or self.current_char == '_'):
             # This should be unreachable if called from get_next_token
             return
 
        result += self.current_char
        self.advance()
        
        # Identifier loop
        # TODO: This is a bug. It should be (self.current_char.islower() or self.current_char.isdigit() or self.current_char == "_")
        while self.current_char is not None and (self.current_char.isalnum() or self.current_char == "_"):
            result += self.current_char
            self.advance()

        # Check length (max 20 chars)
        if len(result) > 20:
            self.errors.append(Token("ERROR", result, line, col, f"identifier '{result}' exceeds 20 character limit"))
            return

        # We have a valid identifier. Check our Symbol Table.
        if result not in self.identifier_table:
            # New identifier, add it to the table
            self.identifier_table[result] = f"id{len(self.identifier_table) + 1}"
            
        token_type = self.identifier_table[result]
        self.tokens.append(Token(token_type, result, line, col))
        return

    def _make_keyword(self):
        """ Handles all keywords by following the Transition Diagram (DFA Trie). """
        # This is the "start state" for all keywords
        state = self.save()
        line, col = self.line, self.col
        start_pos = self.pos
        
        # --- Branch A WORDS ---
        if self.current_char == 'A':
            self.advance()
            if self.current_char == 'B': # ABYSS
                self.advance()
                if self.current_char == 'Y':
                    self.advance()
                    if self.current_char == 'S':
                        self.advance()
                        if self.current_char == 'S':
                            self.advance()
                            # Delimiter: must be whitespace
                            if self.current_char is None or self.current_char.isspace():
                                self.tokens.append(Token("ABYSS", "ABYSS", line, col))
                                return
            elif self.current_char == 'D': # ADRIFT
                self.advance()
                if self.current_char == 'R':
                    self.advance()
                    if self.current_char == 'I':
                        self.advance()
                        if self.current_char == 'F':
                            self.advance()
                            if self.current_char == 'T':
                                self.advance()
                                # Delimiter: must be whitespace
                                if self.current_char is None or self.current_char.isspace():
                                    self.tokens.append(Token("ADRIFT", "ADRIFT", line, col))
                                    return
            elif self.current_char == 'H': # AHOY
                self.advance()
                if self.current_char == 'O':
                    self.advance()
                    if self.current_char == 'Y':
                        self.advance()
                        # Delimiter: must be ( or whitespace
                        if self.current_char == '(':
                            self.tokens.append(Token("AHOY", "AHOY", line, col))
                            return
            elif self.current_char == 'S': # ASK
                self.advance()
                if self.current_char == 'K':
                    self.advance()
                     # Delimiter: must be (
                    if self.current_char == '(':
                        self.tokens.append(Token("ASK", "ASK", line, col))
                        return
            elif self.current_char == 'Y': # AYE
                self.advance()
                if self.current_char == 'E':
                    self.advance()
                    # Delimiter: aye_nay_delim: {whitespace, &, |, !, )}
                    if self.current_char is None or self.current_char.isspace() or self.current_char in "&|!)":
                        self.tokens.append(Token("AYE", "AYE", line, col))
                        return
        
        # --- Branch B WORDS ---
        elif self.current_char == 'B':
            self.advance()
            if self.current_char == 'A': # BACK
                self.advance()
                if self.current_char == 'C':
                    self.advance()
                    if self.current_char == 'K':
                        self.advance()
                        # Delimiter: back_delim: {whitespace, (, !, COIN, DIME, PARCH, SCROLL, id, "}
                        # Simplified: whitespace or '!'
                        if self.current_char is None or self.current_char.isspace() or self.current_char == '!':
                           self.tokens.append(Token("BACK", "BACK", line, col))
                           return
            elif self.current_char == 'O': # BOOL
                self.advance()
                if self.current_char == 'O':
                    self.advance()
                    if self.current_char == 'L':
                        self.advance()
                        # Delimiter: must be whitespace
                        if self.current_char is None or self.current_char.isspace():
                            self.tokens.append(Token("BOOL", "BOOL", line, col))
                            return

        # TODO: Add all other keyword branches (C, D, E, H, L, M, N, P, S) here...
        
        # If we got here, it's an uppercase word but not a keyword.
        # We need to restore the state so the error function can read the whole word
        self.restore(state)
        # We also need to consume the one char we know is bad to prevent an infinite loop
        # self.advance() # <-- NO, _make_uppercase_error handles the advance.
        self._make_uppercase_error()
        return

    def _make_uppercase_error(self):
        """ Creates an ERROR token for an invalid uppercase identifier. """
        line, col = self.line, self.col
        # We need to read the whole invalid word
        result = ""
        while self.current_char is not None and (self.current_char.isalnum() or self.current_char == "_"):
            result += self.current_char
            self.advance()
        
        self.errors.append(Token("ERROR", result, line, col, f"invalid identifier '{result}': must start with a lowercase letter"))

    def _make_string_literal(self):
        """ Handles SCROLL literals (DFA pg 84). """
        line, col = self.line, self.col
        result = ""
        self.advance() # consume the opening "

        while self.current_char is not None and self.current_char != '"':
            if self.current_char == '\\':
                # Handle escape sequences
                self.advance()
                if self.current_char == 'n':
                    result += '\n'
                elif self.current_char == 't':
                    result += '\t'
                elif self.current_char == 'd':
                    result += '\"'
                else:
                    # Invalid escape sequence
                    self.errors.append(Token("ERROR", f"\\{self.current_char}", self.line, self.col - 1, "invalid escape sequence"))
                    result += self.current_char # Add it anyway to continue parsing
            else:
                result += self.current_char
            
            self.advance()

        if self.current_char is None:
            # Unterminated string
            self.errors.append(Token("ERROR", f"\"{result}", line, col, "unterminated string literal"))
            return

        # Consume the closing "
        self.advance()
        self.tokens.append(Token("stringlit", f"\"{result}\"", line, col)) 
        return

    def _make_parch_literal(self):
        """ Handles PARCH literals (DFA pg 84). """
        line, col = self.line, self.col
        self.advance() # consume the opening '

        if self.current_char is None:
            self.errors.append(Token("ERROR", "'", line, col, "unterminated character literal"))
            return

        char = self.current_char
        self.advance() # consume the char

        if self.current_char != "'":
            self.errors.append(Token("ERROR", f"'{char}{self.current_char}", line, col, "unclosed character literal"))
            # Keep advancing until we find a ' or whitespace
            while self.current_char is not None and self.current_char != "'" and not self.current_char.isspace():
                self.advance()
            if self.current_char == "'":
                self.advance()
            return

        # Consume the closing '
        self.advance()
        self.tokens.append(Token("PARCH", f"'{char}'", line, col))
        return

    def _make_symbol(self):
        """ Handles all symbols (DFAs pg 76-78). """
        char = self.current_char
        line, col = self.line, self.col
        self.advance() # Consume the character
        
        # This is where all the DFAs.
        
        if char == '+':
            if self.current_char == '#': # Unary +#
                self.advance()
                self.tokens.append(Token("+#", "+#", line, col))
                return
            elif self.current_char == '=': # +=
                self.advance()
                self.tokens.append(Token("+=", "+=", line, col))
                return
            self.tokens.append(Token("+", "+", line, col))
            return

        elif char == '-':
            # NOTE: We handle negative numbers in get_next_token
            # This is just for -# and -=
            if self.current_char == '#': # Unary -#
                self.advance()
                self.tokens.append(Token("-#", "-#", line, col))
                return
            elif self.current_char == '=': # -=
                self.advance()
                self.tokens.append(Token("-=", "-=", line, col))
                return
            self.tokens.append(Token("-", "-", line, col))
            return
            
        elif char == '!':
            if self.current_char == '!': # Terminator !!
                self.advance()
                self.tokens.append(Token("!!", "!!", line, col))
                return
            elif self.current_char == '=': # !=
                self.advance()
                self.tokens.append(Token("!=", "!=", line, col))
                return
            elif self.current_char == '#': # Logical !#
                self.advance()
                self.tokens.append(Token("!#", "!#", line, col))
                return
            self.tokens.append(Token("!", "!", line, col)) # Single '!' is also a token
            return

        elif char == '=':
            if self.current_char == '=': # ==
                self.advance()
                self.tokens.append(Token("==", "==", line, col))
                return
            self.tokens.append(Token("=", "=", line, col)) # Just a regular =
            return
        
        elif char == '(': 
            self.tokens.append(Token("(", "(", line, col))
            return
        elif char == ')': 
            self.tokens.append(Token(")", ")", line, col))
            return
        elif char == '[': 
            self.tokens.append(Token("[", "[", line, col))
            return
        elif char == ']': 
            self.tokens.append(Token("]", "]", line, col))
            return
        elif char == '{': 
            self.tokens.append(Token("{", "{", line, col))
            return
        elif char == '}': 
            self.tokens.append(Token("}", "}", line, col))
            return
        elif char == ',': 
            self.tokens.append(Token(",", ",", line, col))
            return
        elif char == '@': 
            self.tokens.append(Token("@", "@", line, col))
            return
        
        # TODO: Add logic for all other symbols
        # *, *=, /, /=, %, %=, ^, ^=, &, &&, |, ||, <, <=, >, >=, .

        # If we get here, it's a symbol we haven't implemented yet
        self.errors.append(Token("ERROR", char, line, col, f"invalid character '{char}'"))


    # --- Public Main Method ---

    def tokenize(self):
        """ 
        The main entry point. Consumes the entire text and returns
        a list of tokens and a list of errors.
        """
        
        while self.current_char is not None:
            
            line, col = self.line, self.col
            char = self.current_char

            # Handle ALL whitespace (space, tab, newline, carriage return, etc.)
            if char.isspace():
                if char == '\n':
                    self.tokens.append(Token("newline", "\\n", line, col))
                elif char == ' ':
                    self.tokens.append(Token("space", "space", line, col))
                elif char == '\t':
                    self.tokens.append(Token("space", "space", line, col))
                # We ignore other whitespace like \r by just advancing
                self.advance()
                continue # Go back to start of while loop

            # Skip comments
            if char == '~':
                if self.skip_comment():
                    continue # Go back to start of while loop
                else:
                    # This case means we just have a '~' by itself,,, which is an invalid character.
                    self.errors.append(Token("ERROR", char, line, col, f"invalid character '{char}'"))
                    self.advance()
                    continue
            
            # Check for Keywords (Uppercase)
            if char.isupper():
                self._make_keyword()
                continue
                
            # Check for Identifiers (Lowercase or _)
            if char.islower() or char == '_':
                self._make_identifier()
                continue
                
            # Check for Numbers (COIN or DIME)
            # Note: We also check for '-' here, but _make_number()
            # needs to be smart enough to know if it's a number or
            # the subtraction operator.
            if char.isdigit() or (char == '-' and self.peek() is not None and self.peek().isdigit()):
                self._make_number()
                continue

            # Check for SCROLL literal
            if char == '"':
                self._make_string_literal()
                continue

            # Check for PARCH literal
            if char == "'":
                self._make_parch_literal()
                continue

            # Check for all other symbols
            try:
                # This will catch symbols and any remaining invalid chars
                self._make_symbol()
            except Exception as e:
                self.errors.append(Token("ERROR", char, line, col, f"unexpected lexer error: {e}"))
                self.advance() # Ensure we don't loop forever

        # End of File
        return self.tokens, self.errors