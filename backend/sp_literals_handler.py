# lexer_handlers/sp_literals_handler.py -> scroll and parch literals
from lexer_token import Token
from delimiters import Delimiters

class LiteralHandler:
    # --- Parch literal DFA ---
    def p283(self):  # Entry: expects opening single quote
        if self.current_char == "'":
            self.advance()
            return self.p284()
        else:
            self.errors.append(
                Token("ERROR", self.current_token_text(), self.line, self.col, "Expected opening single quote")
            )

    def p284(self):  # Accept any ASCII except single quote
        if self.current_char and ord(self.current_char) < 128 and self.current_char != "'":
            self.advance()
            return self.p285()
        else:
            self.errors.append(
                Token("ERROR", self.current_token_text(), self.line, self.col, "Invalid character in parch literal")
            )

    def p285(self):  # Accept closing single quote
        if self.current_char == "'":
            self.advance()
            return self.p286()
        else:
            self.errors.append(
                Token("ERROR", self.current_token_text(), self.line, self.col, "Expected closing single quote")
            )
    
    def p286(self):  # Accepting state: next char must be delim
        if self._comp_delims(Delimiters._get_delimiters()["WHITESPACE"] | set("!:")):
            return Token("PARCH-lit", self.current_token_text(), self.line, self.col)
        else:
            self.errors.append(
                Token("ERROR", self.current_token_text(), self.line, self.col, "Expected delim after parch literal")
            )

    # --- Scroll literal DFA ---
    def s287(self):  # Entry: expects opening double quote
        if self.current_char == '"':
            self.advance()
            return self.s288()
        else:
            self.errors.append(
                Token("ERROR", self.current_token_text(), self.line, self.col, "Expected opening double quote")
            )

    def s288(self):  # ASCII except " and \, loops
        if self.current_char and ord(self.current_char) < 128 and self.current_char not in ['"', '\\']:
            self.advance()
            return self.s288()  # Loop
        elif self.current_char == '"':
            return self.s289()
        elif self.current_char == '\\':
            return self.s291()
        else:
            self.errors.append(
                Token("ERROR", self.current_token_text(), self.line, self.col, "Invalid character in scroll literal")
            )

    def s289(self):  # Closing double quote
        if self.current_char == '"':
            self.advance()
            return self.s290()
        else:
            self.errors.append(
                Token("ERROR", self.current_token_text(), self.line, self.col, "Expected closing double quote")
            )

    def s290(self):  # Accepting delim
        SCR_DELIM = Delimiters._get_delimiters()["WHITESPACE"] | set("!)&,")
        if self._comp_delims(SCR_DELIM):
            return Token("SCROLL-lit", self.current_token_text(), self.line, self.col)
        else:
            self.errors.append(
                Token("ERROR", self.current_token_text(), self.line, self.col, "Expected delim after scroll literal")
            )

    def s291(self):  # Backslash escape
        if self.current_char == '\\':
            self.advance()
            return self.s292()
        else:
            self.errors.append(
                Token("ERROR", self.current_token_text(), self.line, self.col, "Expected backslash in scroll literal")
            )

    def s292(self):  # ASCII except " or loop through escape
        if self.current_char and ord(self.current_char) < 128 and self.current_char != '"':
            self.advance()
            return self.s288()  # Go back to normal ASCII loop
        elif self.current_char == '\\':
            return self.s291()  # Another escape
        elif self.current_char == '"':
            return self.s289()  # Close scroll
        else:
            self.errors.append(
                Token("ERROR", self.current_token_text(), self.line, self.col, "Invalid character in scroll literal")
            )

    
