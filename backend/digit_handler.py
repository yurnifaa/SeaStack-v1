# lexer_handlers/number_handler.py
from lexer_token import Token
from delimiters import Delimiters

class DigitHandler:
    # --- Entry for digits or optional unary negative ---
    def c229(self):
        self.advance()  # consume '-'
        if self.current_char and self.current_char.isdigit():
            return self.c230()  # start digit DFA
        elif self.current_char == ".":
            return self.s262()  # decimal DFA
        # Lone '-' error
        self.errors.append(
            Token(
                "ERROR",
                self.current_token_text() + (self.current_char or ""),
                self.line,
                self.col,
                "Invalid lone '-'",
            )
        )
        return Token("ERROR", self.current_token_text(), self.line, self.col)

    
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
        if self._comp_delims(Delimiters._get_delimiters()["DIGIT_DELIM"]): return self.c244()
        if self.current_char and self.current_char.isdigit(): return self.c245()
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

    def c256(self):  # Digit 15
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
        if self.current_char and self.current_char.isdigit():
            # 17th digit → exceed 16 digits
            self.errors.append(
                Token(
                    "ERROR",
                    self.current_token_text() + self.current_char,
                    self.line,
                    self.col,
                    "COIN integer literal exceeds 16 digits",
                )
            )
            # Consume remaining digits until a delimiter or non-digit
            while self.current_char and self.current_char.isdigit():
                self.advance()
        return self.c261()
    
    # Return token only for first 16 digits
    def c261(self): return Token("COIN_LIT", self.text[self.token_start_pos:self.pos-1], self.line, self.col)

    # --- Decimal DFA (DIME-lit) ---
    def s262(self):  # Decimal point
        self.advance()
        if self.current_char and self.current_char.isdigit(): return self.d263()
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

    def d263(self):  # First digit after decimal
        self.advance()
        if self._comp_delims(Delimiters._get_delimiters()["DIGIT_DELIM"]): return self.d264()
        if self.current_char and self.current_char.isdigit(): return self.d265()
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
    
    def d264(self): return Token("DIME-lit", self.current_token_text(), self.line, self.col)

    def d265(self):  # Second digit after decimal
        self.advance()
        if self._comp_delims(Delimiters._get_delimiters()["DIGIT_DELIM"]): return self.d266()
        if self.current_char and self.current_char.isdigit(): return self.d267()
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
    
    def d266(self): return Token("DIME-lit", self.current_token_text(), self.line, self.col)

    def d267(self):  # Third digit after decimal
        self.advance()
        if self._comp_delims(Delimiters._get_delimiters()["DIGIT_DELIM"]): return self.d268()
        if self.current_char and self.current_char.isdigit(): return self.d269()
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
    
    def d268(self): return Token("DIME-lit", self.current_token_text(), self.line, self.col)

    def d269(self):  # Fourth digit after decimal
        self.advance()
        if self._comp_delims(Delimiters._get_delimiters()["DIGIT_DELIM"]): return self.d270()
        if self.current_char and self.current_char.isdigit(): return self.d271()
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
    
    def d270(self): return Token("DIME-lit", self.current_token_text(), self.line, self.col)

    def d271(self):  # Fifth digit after decimal
        self.advance()
        if self._comp_delims(Delimiters._get_delimiters()["DIGIT_DELIM"]): return self.d272()
        if self.current_char and self.current_char.isdigit(): return self.d273()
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
    
    def d272(self): return Token("DIME-lit", self.current_token_text(), self.line, self.col)

    def d273(self):  # Sixth digit after decimal
        self.advance()
        if self._comp_delims(Delimiters._get_delimiters()["DIGIT_DELIM"]): return self.d274()
        if self.current_char and self.current_char.isdigit(): return self.d275()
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
    
    def d274(self): return Token("DIME-lit", self.current_token_text(), self.line, self.col)

    def d275(self):  # Seventh digit after decimal
        self.advance()
        if self._comp_delims(Delimiters._get_delimiters()["DIGIT_DELIM"]): return self.d276()
        if self.current_char and self.current_char.isdigit(): return self.d277()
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
    
    def d276(self): return Token("DIME-lit", self.current_token_text(), self.line, self.col)

    def d277(self):  # 8th fractional digit
        self.advance()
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
            # Return DIME token up to 8 digits
            return Token("DIME_LIT", self.current_token_text(), self.line, self.col)
        # valid 8-digit DIME_LIT
        return Token("DIME_LIT", self.current_token_text(), self.line, self.col)

    def d278(self): return Token("DIME-lit", self.current_token_text(), self.line, self.col)