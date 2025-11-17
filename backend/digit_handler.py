# lexer_handlers/number_handler.py
from lexer_token import Token
from delimiters import Delimiters

class DigitHandler:
    # --- Entry point for digit DFA ---
    def c229(self):  # NULL ENTRY
        """NULL transition → do not consume → go directly to 230."""
        return self.c230()
    
    # --- Integer digit DFA (COIN-lit) up to 16 digits ---
    def c230(self):  # Digit 1
        self.advance()
        if self._comp_delims(Delimiters._get_delimiters()["DIGIT_DELIM"]):
            return self.c231()
        if self.current_char and self.current_char.isdigit(): 
            return self.c232()
        if self.current_char == ".": return self.s262()
        
        self.errors.append(
            Token(
                "ERROR",
                self.current_token_text() + (self.current_char or ""),
                self.line,
                self.col,
                "Invalid character in COIN literal",
            )
        )

    def c231(self):  # End after 1 digit
        return Token("COIN-lit", self.current_token_text(), self.line, self.col)

    def c232(self):  # Digit 2
        self.advance()
        if self._comp_delims(Delimiters._get_delimiters()["DIGIT_DELIM"]):
            return self.c233()
        if self.current_char and self.current_char.isdigit():
            return self.c234()
        if self.current_char == ".": return self.s262()
        
        self.errors.append(
            Token(
                "ERROR",
                self.current_token_text() + (self.current_char or ""),
                self.line,
                self.col,
                "Invalid character in COIN literal",
            )
        )

    def c233(self): return Token("COIN-lit", self.current_token_text(), self.line, self.col)
    
    def c234(self):  # Digit 3
        self.advance()
        if self._comp_delims(Delimiters._get_delimiters()["DIGIT_DELIM"]): return self.c235()
        if self.current_char and self.current_char.isdigit(): return self.c236()
        if self.current_char == ".": return self.s262()
        
        self.errors.append(
            Token(
                "ERROR",
                self.current_token_text() + (self.current_char or ""),
                self.line,
                self.col,
                "Invalid character in COIN literal",
            )
        )

    def c235(self): return Token("COIN-lit", self.current_token_text(), self.line, self.col)

    def c236(self):  # Digit 4
        self.advance()
        if self._comp_delims(Delimiters._get_delimiters()["DIGIT_DELIM"]): return self.c237()
        if self.current_char and self.current_char.isdigit(): return self.c238()
        if self.current_char == ".": return self.s262()
        self.errors.append(
            Token(
            "ERROR",
                self.current_token_text() + (self.current_char or ""),
                self.line,
                self.col,
                "Invalid character in COIN literal",
            )
        )
    
    def c237(self): return Token("COIN-lit", self.current_token_text(), self.line, self.col)

    def c238(self):  # Digit 5
        self.advance()
        if self._comp_delims(Delimiters._get_delimiters()["DIGIT_DELIM"]): return self.c239()
        if self.current_char and self.current_char.isdigit(): return self.c240()
        if self.current_char == ".": return self.s262()
        self.errors.append(
            Token(
                "ERROR",
                self.current_token_text() + (self.current_char or ""),
                self.line,
                self.col,
                "Invalid character in COIN literal",
            )
        )
    
    def c239(self): return Token("COIN-lit", self.current_token_text(), self.line, self.col)

    def c240(self):  # Digit 6
        self.advance()
        if self._comp_delims(Delimiters._get_delimiters()["DIGIT_DELIM"]): return self.c241()
        if self.current_char and self.current_char.isdigit(): return self.c242()
        if self.current_char == ".": return self.s262()
        self.errors.append(
            Token(
                "ERROR",
                self.current_token_text() + (self.current_char or ""),
                self.line,
                self.col,
                "Invalid character in COIN literal",
            )
        )

    
    def c241(self): return Token("COIN-lit", self.current_token_text(), self.line, self.col)

    def c242(self):  # Digit 7
        self.advance()
        if self._comp_delims(Delimiters._get_delimiters()["DIGIT_DELIM"]): return self.c243()
        if self.current_char and self.current_char.isdigit(): return self.c244()
        if self.current_char == ".": return self.s262()
        self.errors.append(
            Token(
                "ERROR",
                self.current_token_text() + (self.current_char or ""),
                self.line,
                self.col,
                "Invalid character in COIN literal",
            )
        )
    
    def c243(self): return Token("COIN-lit", self.current_token_text(), self.line, self.col)

    def c244(self):  # Digit 8
        self.advance()
        if self._comp_delims(Delimiters._get_delimiters()["DIGIT_DELIM"]): return self.c245()
        if self.current_char and self.current_char.isdigit(): return self.c246()
        if self.current_char == ".": return self.s262()
        self.errors.append(
            Token(
                "ERROR",
                self.current_token_text() + (self.current_char or ""),
                self.line,
                self.col,
                "Invalid character in COIN literal",
            )
        )
    
    def c245(self): return Token("COIN-lit", self.current_token_text(), self.line, self.col)

    def c246(self):  # Digit 9
        self.advance()
        if self._comp_delims(Delimiters._get_delimiters()["DIGIT_DELIM"]): return self.c247()
        if self.current_char and self.current_char.isdigit(): return self.c248()
        if self.current_char == ".": return self.s262()
        self.errors.append(
            Token(
                "ERROR",
                self.current_token_text() + (self.current_char or ""),
                self.line,
                self.col,
                "Invalid character in COIN literal",
            )
        )
    
    def c247(self): return Token("COIN-lit", self.current_token_text(), self.line, self.col)

    def c248(self):  # Digit 10
        self.advance()
        if self._comp_delims(Delimiters._get_delimiters()["DIGIT_DELIM"]): return self.c249()
        if self.current_char and self.current_char.isdigit(): return self.c250()
        if self.current_char == ".": return self.s262()
        self.errors.append(
            Token(
                "ERROR",
                self.current_token_text() + (self.current_char or ""),
                self.line,
                self.col,
                "Invalid character in COIN literal",
            )
        )
    
    def c249(self): return Token("COIN-lit", self.current_token_text(), self.line, self.col)

    def c250(self):  # Digit 11
        self.advance()
        if self._comp_delims(Delimiters._get_delimiters()["DIGIT_DELIM"]): return self.c251()
        if self.current_char and self.current_char.isdigit(): return self.c252()
        if self.current_char == ".": return self.s262()
        self.errors.append(
            Token(
                "ERROR",
                self.current_token_text() + (self.current_char or ""),
                self.line,
                self.col,
                "Invalid character in COIN literal",
            )
        )
    
    def c251(self): return Token("COIN-lit", self.current_token_text(), self.line, self.col)

    def c252(self):  # Digit 12
        self.advance()
        if self._comp_delims(Delimiters._get_delimiters()["DIGIT_DELIM"]): return self.c253()
        if self.current_char and self.current_char.isdigit(): return self.c254()
        if self.current_char == ".": return self.s262()
        self.errors.append(
            Token(
                "ERROR",
                self.current_token_text() + (self.current_char or ""),
                self.line,
                self.col,
                "Invalid character in COIN literal",
            )
        )
    
    def c253(self): return Token("COIN-lit", self.current_token_text(), self.line, self.col)

    def c254(self):  # Digit 13
        self.advance()
        if self._comp_delims(Delimiters._get_delimiters()["DIGIT_DELIM"]): return self.c255()
        if self.current_char and self.current_char.isdigit(): return self.c256()
        if self.current_char == ".": return self.s262()
        self.errors.append(
            Token(
                "ERROR",
                self.current_token_text() + (self.current_char or ""),
                self.line,
                self.col,
                "Invalid character in COIN literal",
            )
        )

    
    def c255(self): return Token("COIN-lit", self.current_token_text(), self.line, self.col)

    def c256(self):  # Digit 14
        self.advance()
        if self._comp_delims(Delimiters._get_delimiters()["DIGIT_DELIM"]): return self.c257()
        if self.current_char and self.current_char.isdigit(): return self.c258()
        if self.current_char == ".": return self.s262()
        self.errors.append(
                Token(
                    "ERROR",
                    self.current_token_text() + (self.current_char or ""),
                    self.line,
                    self.col,
                    "Invalid character in COIN literal",
                )
            )
    
    def c257(self): return Token("COIN-lit", self.current_token_text(), self.line, self.col)

    def c258(self):  # Digit 15
        self.advance()
        if self._comp_delims(Delimiters._get_delimiters()["DIGIT_DELIM"]): return self.c259()
        if self.current_char and self.current_char.isdigit(): return self.c260()
        if self.current_char == ".": return self.s262()
        self.errors.append(
                Token(
                    "ERROR",
                    self.current_token_text() + (self.current_char or ""),
                    self.line,
                    self.col,
                    "Invalid character in COIN literal",
                )
            )
    
    def c259(self): return Token("COIN-lit", self.current_token_text(), self.line, self.col)
    
    # --- COIN_LIT last digits ---
    def c260(self):  # 16th digit
        self.advance()

        # If the next char is a digit → EXCEEDS 16 digits
        if self.current_char and self.current_char.isdigit():
            # Record error for the first 16 digits
            self.errors.append(
                Token(
                    "ERROR",
                    self.text[self.token_start_pos:self.pos],  # the first 16 digits
                    self.line,
                    self.col,
                    "COIN integer literal exceeds 16 digits",
                )
            )

            self.token_start_pos = self.pos  # start new token
            return self.state0()  # treat current digit as first digit of new COIN-lit
        
        if self._comp_delims(Delimiters._get_delimiters()["DIGIT_DELIM"]): return self.c259()
        
    def c261(self):
        return Token("COIN-lit", self.current_token_text(), self.line, self.col)

    
    """def c261(self, peek_excess=False):
        # When peek_excess=True → do not include the extra digit in the token
        token_text = self.text[self.token_start_pos:self.pos]

        # If peek_excess → remove last character (the 17th digit)
        if peek_excess:
            token_text = token_text[:-16]  # Keep only first 16 digits"""


    # --- Decimal DFA (DIME-lit) ---
    def s262(self):  # Decimal point
        self.advance()
        if self.current_char and self.current_char.isdigit(): return self.d263()
        if self.current_char and self.current_char.isdigit():
            return [Token("ERROR", self.current_token_text(), self.line, self.col,
                        "invalid DIME literal: no digits after decimal point"),
                    self.errors.append(
                    Token(
                        "ERROR",
                        self.current_token_text() + (self.current_char or ""),
                        self.line,
                        self.col,
                        "Invalid character in DIME literal",
                    )
                )
            ]
        else: 
            self.token_start_pos = self.pos  # start new token
            return self.state0()  # treat current digit as first digit of new COIN-lit  

    def d263(self):  # First digit after decimal
        self.advance()
        if self._comp_delims(Delimiters._get_delimiters()["DIGIT_DELIM"]): return self.d264()
        if self.current_char and self.current_char.isdigit(): return self.d265()
        if self.current_char and self.current_char.isdigit():
            return [Token("DIME-lit", self.current_token_text(), self.line, self.col),
                    self.errors.append(
                    Token(
                        "ERROR",
                        self.current_token_text() + (self.current_char or ""),
                        self.line,
                        self.col,
                        "Invalid character in DIME literal",
                    )
                )
            ]
        else:
            self.token_start_pos = self.pos  # start new token
            return self.state0()  # treat current digit as first digit of new COIN-lit
    
    def d264(self): return Token("DIME-lit", self.current_token_text(), self.line, self.col)

    def d265(self):  # Second digit after decimal
        self.advance()
        if self._comp_delims(Delimiters._get_delimiters()["DIGIT_DELIM"]): return self.d266()
        if self.current_char and self.current_char.isdigit(): return self.d267()
        if self.current_char and self.current_char.isdigit():
            return [Token("DIME-lit", self.current_token_text(), self.line, self.col),
                    self.errors.append(
                    Token(
                        "ERROR",
                        self.current_token_text() + (self.current_char or ""),
                        self.line,
                        self.col,
                        "Invalid character in DIME literal",
                    )
                )
            ]
        else:
            self.token_start_pos = self.pos  # start new token
            return self.state0()  # treat current digit as first digit of new COIN-lit
    
    def d266(self): return Token("DIME-lit", self.current_token_text(), self.line, self.col)

    def d267(self):  # Third digit after decimal
        self.advance()
        if self._comp_delims(Delimiters._get_delimiters()["DIGIT_DELIM"]): return self.d268()
        if self.current_char and self.current_char.isdigit(): return self.d269()
        if self.current_char and self.current_char.isdigit():
            return [Token("DIME-lit", self.current_token_text(), self.line, self.col),
                    self.errors.append(
                    Token(
                        "ERROR",
                        self.current_token_text() + (self.current_char or ""),
                        self.line,
                        self.col,
                        "Invalid character in DIME literal",
                    )
                )
            ]
        else:
            self.token_start_pos = self.pos  # start new token
            return self.state0()  # treat current digit as first digit of new COIN-lit
    
    def d268(self): return Token("DIME-lit", self.current_token_text(), self.line, self.col)

    def d269(self):  # Fourth digit after decimal
        self.advance()
        if self._comp_delims(Delimiters._get_delimiters()["DIGIT_DELIM"]): return self.d270()
        if self.current_char and self.current_char.isdigit(): return self.d271()
        if self.current_char and self.current_char.isdigit():
            return [Token("DIME-lit", self.current_token_text(), self.line, self.col),
                    self.errors.append(
                    Token(
                        "ERROR",
                        self.current_token_text() + (self.current_char or ""),
                        self.line,
                        self.col,
                        "Invalid character in DIME literal",
                    )
                )
            ]
        else:
            self.token_start_pos = self.pos  # start new token
            return self.state0()  # treat current digit as first digit of new COIN-lit
    
    def d270(self): return Token("DIME-lit", self.current_token_text(), self.line, self.col)

    def d271(self):  # Fifth digit after decimal
        self.advance()
        if self._comp_delims(Delimiters._get_delimiters()["DIGIT_DELIM"]): return self.d272()
        if self.current_char and self.current_char.isdigit(): return self.d273()
        if self.current_char and self.current_char.isdigit():
            return [Token("DIME-lit", self.current_token_text(), self.line, self.col),
                    self.errors.append(
                    Token(
                        "ERROR",
                        self.current_token_text() + (self.current_char or ""),
                        self.line,
                        self.col,
                        "Invalid character in DIME literal",
                    )
                )
            ]
        else:
            self.token_start_pos = self.pos  # start new token
            return self.state0()  # treat current digit as first digit of new COIN-lit
    
    def d272(self): return Token("DIME-lit", self.current_token_text(), self.line, self.col)

    def d273(self):  # Sixth digit after decimal
        self.advance()
        if self._comp_delims(Delimiters._get_delimiters()["DIGIT_DELIM"]): return self.d274()
        if self.current_char and self.current_char.isdigit(): return self.d275()
        if self.current_char and self.current_char.isdigit():
            return [Token("DIME-lit", self.current_token_text(), self.line, self.col),
                    self.errors.append(
                    Token(
                        "ERROR",
                        self.current_token_text() + (self.current_char or ""),
                        self.line,
                        self.col,
                        "Invalid character in DIME literal",
                    )
                )
            ]
        else:
            self.token_start_pos = self.pos  # start new token
            return self.state0()  # treat current digit as first digit of new COIN-lit
    
    def d274(self): return Token("DIME-lit", self.current_token_text(), self.line, self.col)

    def d275(self):  # Seventh digit after decimal
        self.advance()
        if self._comp_delims(Delimiters._get_delimiters()["DIGIT_DELIM"]): return self.d276()
        if self.current_char and self.current_char.isdigit(): return self.d277()
        if self.current_char and self.current_char.isdigit():
            return [Token("DIME-lit", self.current_token_text(), self.line, self.col),
                    self.errors.append(
                    Token(
                        "ERROR",
                        self.current_token_text() + (self.current_char or ""),
                        self.line,
                        self.col,
                        "Invalid character in DIME literal",
                    )
                )
            ]
        else:
            self.token_start_pos = self.pos  # start new token
            return self.state0()  # treat current digit as first digit of new COIN-lit
    
    def d276(self): return Token("DIME-lit", self.current_token_text(), self.line, self.col)

    def d277(self):  # 8th fractional digit
        self.advance()
        if self._comp_delims(Delimiters._get_delimiters()["DIGIT_DELIM"]): return self.d278()
        if self.current_char and self.current_char.isdigit():
            # 9th digit → exceed 8 fractional digits
            self.errors.append(
                Token(
                    "ERROR",
                    self.current_token_text() + self.current_char,
                    self.line,
                    self.col,
                    "DIME decimal part exceeds 8 digits",
                )
            )
        else:
            self.token_start_pos = self.pos  # start new token
            return self.state0()  # treat current digit as first digit of new COIN-lit

    def d278(self): return Token("DIME-lit", self.current_token_text(), self.line, self.col)