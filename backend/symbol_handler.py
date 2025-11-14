# lexer_handlers/symbol_handler.py
from lexer_token import Token

class SymbolHandler:
    
    def _make_symbol(self):
        """Handles all symbols (DFAs pg 76-78)."""
        char = self.current_char
        line, col = self.line, self.col
        self.advance()  # Consume the character

        # This is where all the DFAs.

        if char == "+":
            self.advance()
            if self.current_char is None or self.current_char.isspace() or self.current_char in 'abcdefghijklmnop':
                self.tokens.append(Token("+", "+", line, col))
                return
            if self.current_char == "#":  # Unary +#
                self.advance()
                self.tokens.append(Token("+#", "+#", line, col))
                return
            elif self.current_char == "=":  # +=
                self.advance()
                self.tokens.append(Token("+=", "+=", line, col))
                return
            self.tokens.append(Token("+", "+", line, col))
            return

        elif char == "-":
            # NOTE: We handle negative numbers in get_next_token
            # This is just for -# and -=
            if self.current_char == "#":  # Unary -#
                self.advance()
                self.tokens.append(Token("-#", "-#", line, col))
                return
            elif self.current_char == "=":  # -=
                self.advance()
                self.tokens.append(Token("-=", "-=", line, col))
                return
            self.tokens.append(Token("-", "-", line, col))
            return

        elif char == "!":
            if self.current_char == "!":  # Terminator !!
                self.advance()
                self.tokens.append(Token("!!", "!!", line, col))
                return
            elif self.current_char == "=":  # !=
                self.advance()
                self.tokens.append(Token("!=", "!=", line, col))
                return
            elif self.current_char == "#":  # Logical !#
                self.advance()
                self.tokens.append(Token("!#", "!#", line, col))
                return
            self.tokens.append(Token("!", "!", line, col))  # Single '!' is also a token
            return

        elif char == "=":
            if self.current_char == "=":  # ==
                self.advance()
                self.tokens.append(Token("==", "==", line, col))
                return
            self.tokens.append(Token("=", "=", line, col))  # Just a regular =
            return

        elif char == "(":
            self.tokens.append(Token("(", "(", line, col))
            return
        elif char == ")":
            self.tokens.append(Token(")", ")", line, col))
            return
        elif char == "[":
            self.tokens.append(Token("[", "[", line, col))
            return
        elif char == "]":
            self.tokens.append(Token("]", "]", line, col))
            return
        elif char == "{":
            self.tokens.append(Token("{", "{", line, col))
            return
        elif char == "}":
            self.tokens.append(Token("}", "}", line, col))
            return
        elif char == ",":
            self.tokens.append(Token(",", ",", line, col))
            return
        elif char == "@":
            self.tokens.append(Token("@", "@", line, col))
            return
        elif char == ":":
            self.tokens.append(Token(":", ":", line, col))
            return

        # *, *=, /, /=, %, %=, ^, ^=, &, &&, |, ||, <, <=, >, >=, .
        elif char == "*":
            if self.current_char == "=":  # *=
                self.advance()
                self.tokens.append(Token("*=", "*=", line, col))
                return
            self.tokens.append(Token("*", "*", line, col))
            return

        elif char == "/":
            if self.current_char == "=":  # /=
                self.advance()
                self.tokens.append(Token("/=", "/=", line, col))
                return
            self.tokens.append(Token("/", "/", line, col))
            return

        elif char == "%":
            if self.current_char == "=":  # %=
                self.advance()
                self.tokens.append(Token("%=", "%=", line, col))
                return
            self.tokens.append(Token("%", "%", line, col))
            return

        elif char == "^":
            if self.current_char == "=":  # ^=
                self.advance()
                self.tokens.append(Token("^=", "^=", line, col))
                return
            self.tokens.append(Token("^", "^", line, col))
            return

        elif char == "&":
            if self.current_char == "&":  # &&
                self.advance()
                self.tokens.append(Token("&&", "&&", line, col))
                return
            self.tokens.append(Token("&", "&", line, col))  # SCROLL concatenation
            return

        elif char == "|":
            if self.current_char == "|":  # ||
                self.advance()
                self.tokens.append(Token("||", "||", line, col))
                return
            self.tokens.append(Token("|", "|", line, col))
            return

        elif char == "<":
            if self.current_char == "=":  # <=
                self.advance()
                self.tokens.append(Token("<=", "<=", line, col))
                return
            self.tokens.append(Token("<", "<", line, col))
            return

        elif char == ">":
            if self.current_char == "=":  # >=
                self.advance()
                self.tokens.append(Token(">=", ">=", line, col))
                return
            self.tokens.append(Token(">", ">", line, col))
            return

        elif char == ".":
            next_char = self.peek()
            if next_char is not None and self.current_char.isdigit():
                invalid_lexeme = "."
                self.advance()

                while self.current_char is not None and self.current_char.isdigit():
                        invalid_lexeme += self.current_char
                        self.advance()
                # This is handled in _make_number
                self.errors.append(
                    Token(
                        "ERROR",
                        char,
                        line,
                        col,
                        "Invalid COIN/DIME literal: Cannot start with '.'"
                    )
                )
                return
            else:
                self.tokens.append(Token(".", ".", line, col))
                self.advance()
            return

        # If we get here, it's a symbol we haven't implemented yet
        self.errors.append(
            Token("ERROR", char, line, col, f"invalid character '{char}'")
        )