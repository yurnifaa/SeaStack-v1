# lexer_handlers/literal_handler.py
from lexer_token import Token

class LiteralHandler:
    
    def _make_string_literal(self):
        """Handles SCROLL literals (DFA pg 84)."""
        line, col = self.line, self.col
        result = ""
        self.advance()  # consume the opening "

        while self.current_char is not None and self.current_char != '"':
            if self.current_char == "\\":
                # Handle escape sequences
                self.advance()
                if self.current_char == "n":
                    result += "\n"
                elif self.current_char == "t":
                    result += "\t"
                elif self.current_char == "d":
                    result += '"'
                else:
                    # Invalid escape sequence
                    self.errors.append(
                        Token(
                            "ERROR",
                            f"\\{self.current_char}",
                            self.line,
                            self.col - 1,
                            "invalid escape sequence",
                        )
                    )
                    result += self.current_char  # Add it anyway to continue parsing
            else:
                result += self.current_char

            self.advance()

        if self.current_char is None:
            # Unterminated string
            self.errors.append(
                Token("ERROR", f'"{result}', line, col, "unterminated SCROLL literal")
            )
            return

        # Consume the closing "
        self.advance()
        self.tokens.append(Token("SCROLL-lit", f'"{result}"', line, col))
        return

    def _make_parch_literal(self):
        """Handles PARCH literals (DFA pg 84)."""
        line, col = self.line, self.col
        self.advance()  # consume the opening '

        if self.current_char is None:
            self.errors.append(
                Token("ERROR", "'", line, col, "unterminated PARCH literal")
            )
            return

        char = self.current_char
        self.advance()  # consume the char

        if self.current_char != "'":
            self.errors.append(
                Token(
                    "ERROR",
                    f"'{char}{self.current_char}",
                    line,
                    col,
                    "unclosed PARCH literal",
                )
            )
            # Keep advancing until we find a ' or whitespace
            while (
                self.current_char is not None
                and self.current_char != "'"
                and not self.current_char.isspace()
            ):
                self.advance()
            if self.current_char == "'":
                self.advance()
            return

        # Consume the closing '
        self.advance()
        self.tokens.append(Token("PARCH-lit", f"'{char}'", line, col))
        return