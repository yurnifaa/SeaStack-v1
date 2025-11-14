# lexer_handlers/number_handler.py
from lexer_token import Token

class DigitHandler:
    
    def _make_Digit(self):
        """Handles COIN and DIME literals (DFA pg 81, 83)."""
        # This is a stub... haven't implemented this logic yet.

        line, col = self.line, self.col
        result = ""

        # --- Handle optional minus sign ---
        if self.current_char == "-":
            result += "-"
            self.advance()

        # --- COIN integer part (1–16 digits) ---
        if self.current_char is not None and self.current_char in self.isDigit:
            result += self.current_char
            self.advance()

            # Digit 2
            if self.current_char is not None and self.current_char in self.isDigit:
                result += self.current_char
                self.advance()
                # Digit 3
                if self.current_char is not None and self.current_char in self.isDigit:
                    result += self.current_char
                    self.advance()
                    # Digit 4
                    if self.current_char is not None and self.current_char in self.isDigit:
                        result += self.current_char
                        self.advance()
                        # Digit 5
                        if self.current_char is not None and self.current_char in self.isDigit:
                            result += self.current_char
                            self.advance()
                            # Digit 6
                            if self.current_char is not None and self.current_char in self.isDigit:
                                result += self.current_char
                                self.advance()
                                # Digit 7
                                if self.current_char is not None and self.current_char in self.isDigit:
                                    result += self.current_char
                                    self.advance()
                                    # Digit 8
                                    if self.current_char is not None and self.current_char in self.isDigit:
                                        result += self.current_char
                                        self.advance()
                                        # Digit 9
                                        if self.current_char is not None and self.current_char in self.isDigit:
                                            result += self.current_char
                                            self.advance()
                                            # Digit 10
                                            if self.current_char is not None and self.current_char in self.isDigit:
                                                result += self.current_char
                                                self.advance()
                                                # Digit 11
                                                if self.current_char is not None and self.current_char in self.isDigit:
                                                    result += self.current_char
                                                    self.advance()
                                                    # Digit 12
                                                    if self.current_char is not None and self.current_char in self.isDigit:
                                                        result += self.current_char
                                                        self.advance()
                                                        # Digit 13
                                                        if self.current_char is not None and self.current_char in self.isDigit:
                                                            result += self.current_char
                                                            self.advance()
                                                            # Digit 14
                                                            if self.current_char is not None and self.current_char in self.isDigit:
                                                                result += self.current_char
                                                                self.advance()
                                                                # Digit 15
                                                                if self.current_char is not None and self.current_char in self.isDigit:
                                                                    result += self.current_char
                                                                    self.advance()
                                                                    # Digit 16
                                                                    if self.current_char is not None and self.current_char in self.isDigit:
                                                                        result += self.current_char
                                                                        self.advance()
                                                                        
                                                                        # Digit 17 → Error but still record full lexeme
                                                                        if self.current_char is not None and self.current_char in self.isDigit:
                                                                            while self.current_char is not None and self.current_char in self.isDigit:
                                                                                result += self.current_char
                                                                                self.advance()
                                                                            # Append error for exceeding limit
                                                                            self.errors.append(
                                                                                Token(
                                                                                    "ERROR",
                                                                                    result,
                                                                                    line,
                                                                                    col,
                                                                                    "COIN integer part exceeds 16 digits",
                                                                                )
                                                                            )
                                                                            return  # Do not add to lexeme table if error occurs

        # Ignore leading zeroes in COIN
        result = result.lstrip("0") or "0"  # Ensure at least one zero remains if all are stripped

        # --- Decimal part (DIME) ---
        if self.current_char == ".":
            result += "."
            self.advance()

            # Require at least one digit after dot
            if self.current_char is not None and self.current_char in self.isDigit:
                decimal_part = ""
                while self.current_char is not None and self.current_char in self.isDigit:
                    decimal_part += self.current_char
                    self.advance()

                # Check if the decimal part exceeds the limit
                if len(decimal_part) > 8:
                    # Append error for exceeding limit
                    self.errors.append(
                        Token(
                            "ERROR",
                            result + decimal_part,
                            line,
                            col,
                            "DIME decimal part exceeds 8 digits",
                        )
                    )
                    return  # Do not add to lexeme table if error occurs

                # Remove trailing zeroes in DIME, but keep at least one zero if it's the only digit
                if decimal_part.rstrip("0") == "":
                    decimal_part ="0"
                else:
                    decimal_part = decimal_part.rstrip("0")

                result += decimal_part

                # Record the full DIME token if within limit
                self.tokens.append(Token("DIME-lit", result, line, col))
            else:
                self.errors.append(
                    Token("ERROR", result, line, col, "DIME requires at least 1 digit after dot")
                )
        else:
            # No dot → emit COIN token
            self.tokens.append(Token("COIN-lit", result, line, col))

        # For now, just consume the first char and return an error
        # to prevent an infinite loop.

        return