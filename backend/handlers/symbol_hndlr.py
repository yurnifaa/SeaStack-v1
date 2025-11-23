# lexer_handlers/symbol_handler.py
from lexer_token import Token
from handlers.delimiters import Delimiters

    # =========================================================================================
    # RESERVED SYMBOLS TD: Reserved SYMBOLS state machine (rs120)
    # ========================================================================================= 
class SymbolHandler:
    
    # =============================================
    # ADD '+': +, +#, +=
    # =============================================
    def rs120(self):  
        self.advance()
        if self._comp_delims(Delimiters._get_delimiters()["GEN_OP_DELIM"]):
            return self.rs121()
        if self.current_char == "#": return self.rs122()
        if self.current_char == "=": return self.rs124()

        self.errors.append(
            Token(
                "ERROR",
                self.current_token_text(),
                self.line,
                self.col - 1,
                "Invalid Character",
            )
        )

    def rs121(self):  
        return Token("+", self.current_token_text(), self.line, self.col - 1)

    # --- INC '+#' ---
    def rs122(self):  
        self.advance()
        if self._comp_delims(Delimiters._get_delimiters()["ALPHANUMERIC"]):
            return self.rs123()
        
        self.errors.append(
            Token(
                "ERROR",
                self.current_token_text(),
                self.line,
                self.col - 1,
                "Invalid Character",
            )
        )

    def rs123(self): return Token("+#", self.current_token_text(), self.line, self.col - 1)
    
    # --- ADD-ASSIGN '+=' ---
    def rs124(self):  
        self.advance()
        if self._comp_delims(Delimiters._get_delimiters()["GEN_OP_DELIM"]):
            return self.rs125()
        
        self.errors.append(
            Token(
                "ERROR",
                self.current_token_text(),
                self.line,
                self.col - 1,
                "Invalid Character",
            )
        )

    def rs125(self): return Token("+=", self.current_token_text(), self.line, self.col - 1)
    
    # =============================================
    # SUB '-': -, -#, -=
    # =============================================
    def rs126(self): 
        self.advance()
        if self._comp_delims(Delimiters._get_delimiters()["GEN_OP_DELIM"]):
            return self.rs127()
        if self.current_char == "#": return self.rs128()
        if self.current_char == "=": return self.rs130()

        self.errors.append(
            Token(
                "ERROR",
                self.current_token_text(),
                self.line,
                self.col - 1,
                "Invalid Character",
            )
        )

    def rs127(self):  
        return Token("-", self.current_token_text(), self.line, self.col - 1)

    # --- DEC '-#' ---
    def rs128(self): 
        self.advance()
        if self._comp_delims(Delimiters._get_delimiters()["ALPHANUMERIC"]):
            return self.rs129()
        
        self.errors.append(
            Token(
                "ERROR",
                self.current_token_text(),
                self.line,
                self.col - 1,
                "Invalid Character",
            )
        )

    def rs129(self): return Token("-#", self.current_token_text(), self.line, self.col - 1)
    
    # --- SUB-ASSIGN '-=' ---
    def rs130(self):  
        self.advance()
        if self._comp_delims(Delimiters._get_delimiters()["GEN_OP_DELIM"]):
            return self.rs131()
        
        self.errors.append(
            Token(
                "ERROR",
                self.current_token_text(),
                self.line,
                self.col - 1,
                "Invalid Character",
            )
        )

    def rs131(self): return Token("-=", self.current_token_text(), self.line, self.col - 1)
    
    # =============================================
    # MULTI '*': *, *=
    # =============================================
    def rs132(self): 
        self.advance()
        if self._comp_delims(Delimiters._get_delimiters()["GEN_OP_DELIM"]):
            return self.rs133()
        if self.current_char == "=": return self.rs134()

        self.errors.append(
            Token(
                "ERROR",
                self.current_token_text(),
                self.line,
                self.col - 1,
                "Invalid Character",
            )
        )

    def rs133(self):  
        return Token("*", self.current_token_text(), self.line, self.col - 1)

    # --- MULTI-ASSIGN '*=' ---
    def rs134(self):  
        self.advance()
        if self._comp_delims(Delimiters._get_delimiters()["GEN_OP_DELIM"]):
            return self.rs135()
        
        self.errors.append(
            Token(
                "ERROR",
                self.current_token_text(),
                self.line,
                self.col - 1,
                "Invalid Character",
            )
        )

    def rs135(self): return Token("*=", self.current_token_text(), self.line, self.col - 1)

    # =============================================
    # DIVIDE '/': /, /=
    # =============================================
    def rs136(self): 
        self.advance()
        if self._comp_delims(Delimiters._get_delimiters()["GEN_OP_DELIM"]):
            return self.rs137()
        if self.current_char == "=": return self.rs138()

        self.errors.append(
            Token(
                "ERROR",
                self.current_token_text(),
                self.line,
                self.col - 1,
                "Invalid Character",
            )
        )

    def rs137(self):  
        return Token("/", self.current_token_text(), self.line, self.col - 1)

    # --- DIV-ASSIGN '/=' ---
    def rs138(self):  
        self.advance()
        if self._comp_delims(Delimiters._get_delimiters()["GEN_OP_DELIM"]):
            return self.rs139()
        
        self.errors.append(
            Token(
                "ERROR",
                self.current_token_text(),
                self.line,
                self.col - 1,
                "Invalid Character",
            )
        )

    def rs139(self): return Token("/=", self.current_token_text(), self.line, self.col - 1)

    # =============================================
    # MOD '%': %, %=
    # =============================================
    def rs140(self): 
        self.advance()
        if self._comp_delims(Delimiters._get_delimiters()["MOD_DELIM"]):
            return self.rs141()
        if self.current_char == "=": return self.rs142()

        self.errors.append(
            Token(
                "ERROR",
                self.current_token_text(),
                self.line,
                self.col - 1,
                "Invalid Character",
            )
        )

    def rs141(self):  
        return Token("%", self.current_token_text(), self.line, self.col - 1)

    # --- MOD-ASSIGN '%=' ---
    def rs142(self):  
        self.advance()
        if self._comp_delims(Delimiters._get_delimiters()["GEN_OP_DELIM"]):
            return self.rs143()
        
        self.errors.append(
            Token(
                "ERROR",
                self.current_token_text(),
                self.line,
                self.col - 1,
                "Invalid Character",
            )
        )

    def rs143(self): return Token("%=", self.current_token_text(), self.line, self.col - 1)

    # =============================================
    # EXPONENT '^': ^, ^=
    # =============================================
    def rs144(self): 
        self.advance()
        if self._comp_delims(Delimiters._get_delimiters()["GEN_OP_DELIM"]):
            return self.rs145()
        if self.current_char == "=": return self.rs146()

        self.errors.append(
            Token(
                "ERROR",
                self.current_token_text(),
                self.line,
                self.col - 1,
                "Invalid Character",
            )
        )

    def rs145(self):  
        return Token("^", self.current_token_text(), self.line, self.col - 1)

    # --- EXP-ASSIGN '^=' ---
    def rs146(self):  
        self.advance()
        if self._comp_delims(Delimiters._get_delimiters()["GEN_OP_DELIM"]):
            return self.rs147()
        
        self.errors.append(
            Token(
                "ERROR",
                self.current_token_text(),
                self.line,
                self.col - 1,
                "Invalid Character",
            )
        )

    def rs147(self): return Token("^=", self.current_token_text(), self.line, self.col - 1)

    # =============================================
    # ASSIGN '=': =, ==
    # =============================================
    def rs148(self): 
        self.advance()
        if self._comp_delims(Delimiters._get_delimiters()["ASSIGN_DELIM"]):
            return self.rs149()
        if self.current_char == "=": return self.rs150()

        self.errors.append(
            Token(
                "ERROR",
                self.current_token_text(),
                self.line,
                self.col - 1,
                "Invalid Character",
            )
        )

    def rs149(self):  # End after 1 digit
        return Token("=", self.current_token_text(), self.line, self.col - 1)

    # --- EQUAL '==' ---
    def rs150(self):  
        self.advance()
        if self._comp_delims(Delimiters._get_delimiters()["LOG_OP_DELIM"]):
            return self.rs151()
        
        self.errors.append(
            Token(
                "ERROR",
                self.current_token_text(),
                self.line,
                self.col - 1,
                "Invalid Character",
            )
        )

    def rs151(self): return Token("==", self.current_token_text(), self.line, self.col - 1)

    # =============================================
    # NOT '!': !, !!, !#, !=
    # =============================================
    def rs152(self): 
        self.advance()
        if self._comp_delims(Delimiters._get_delimiters()["NOT_DELIM"]):
            return self.rs153()
        if self.current_char == "!": return self.rs154()
        if self.current_char == "#": return self.rs156()
        if self.current_char == "=": return self.rs158()

        self.errors.append(
            Token(
                "ERROR",
                self.current_token_text(),
                self.line,
                self.col - 1,
                "Invalid Character",
            )
        )

    def rs153(self):  
        return Token("!", self.current_token_text(), self.line, self.col - 1)

    # --- STMT TERM '!!' ---
    def rs154(self):  
        self.advance()
        if self._comp_delims(Delimiters._get_delimiters()["TERM_DELIM"]):
            return self.rs155()
        
        self.errors.append(
            Token(
                "ERROR",
                self.current_token_text(),
                self.line,
                self.col - 1,
                "Invalid Character",
            )
        )

    def rs155(self): return Token("!!", self.current_token_text(), self.line, self.col - 1)
    
    # --- DOUBLE-NOT '!#' ---
    def rs156(self):  
        self.advance()
        if self._comp_delims(Delimiters._get_delimiters()["NOT_DELIM"]):
            return self.rs157()
        
        self.errors.append(
            Token(
                "ERROR",
                self.current_token_text(),
                self.line,
                self.col - 1,
                "Invalid Character",
            )
        )

    def rs157(self): return Token("!#", self.current_token_text(), self.line, self.col - 1)
    
    # --- NOT-EQUAL '!=' ---
    def rs158(self):  
        self.advance()
        if self._comp_delims(Delimiters._get_delimiters()["LOG_OP_DELIM"]):
            return self.rs159()
        
        self.errors.append(
            Token(
                "ERROR",
                self.current_token_text(),
                self.line,
                self.col - 1,
                "Invalid Character",
            )
        )

    def rs159(self): return Token("!=", self.current_token_text(), self.line, self.col - 1)
    
    # =============================================
    # LESS '<': <, <=
    # =============================================
    def rs160(self): 
        self.advance()
        if self._comp_delims(Delimiters._get_delimiters()["GEN_OP_DELIM"]):
            return self.rs161()
        if self.current_char == "=": return self.rs162()

        self.errors.append(
            Token(
                "ERROR",
                self.current_token_text(),
                self.line,
                self.col - 1,
                "Invalid Character",
            )
        )

    def rs161(self):  
        return Token("<", self.current_token_text(), self.line, self.col - 1)

    # --- LESS-EQ '<=' ---
    def rs162(self):  
        self.advance()
        if self._comp_delims(Delimiters._get_delimiters()["GEN_OP_DELIM"]):
            return self.rs163()
        
        self.errors.append(
            Token(
                "ERROR",
                self.current_token_text(),
                self.line,
                self.col - 1,
                "Invalid Character",
            )
        )

    def rs163(self): return Token("<=", self.current_token_text(), self.line, self.col - 1)

    # =============================================
    # GREAT '>': >, >=
    # =============================================
    def rs164(self): 
        self.advance()
        if self._comp_delims(Delimiters._get_delimiters()["GEN_OP_DELIM"]):
            return self.rs165()
        if self.current_char == "=": return self.rs166()

        self.errors.append(
            Token(
                "ERROR",
                self.current_token_text(),
                self.line,
                self.col - 1,
                "Invalid Character",
            )
        )

    def rs165(self): 
        return Token(">", self.current_token_text(), self.line, self.col - 1)

    # --- GREAT-E '>=' ---
    def rs166(self):  
        self.advance()
        if self._comp_delims(Delimiters._get_delimiters()["GEN_OP_DELIM"]):
            return self.rs167()
        
        self.errors.append(
            Token(
                "ERROR",
                self.current_token_text(),
                self.line,
                self.col - 1,
                "Invalid Character",
            )
        )

    def rs167(self): return Token(">=", self.current_token_text(), self.line, self.col - 1)

    # =============================================
    # CONCAT '&': &, &&, &=
    # =============================================
    def rs168(self): 
        self.advance()
        if self._comp_delims(Delimiters._get_delimiters()["CONCAT_DELIM"]):
            return self.rs169()
        if self.current_char == "&": return self.rs170()

        self.errors.append(
            Token(
                "ERROR",
                self.current_token_text(),
                self.line,
                self.col - 1,
                "Invalid Character",
            )
        )

    def rs169(self):  
        return Token("&", self.current_token_text(), self.line, self.col - 1)

    # --- AND '&&' ---
    def rs170(self):  
        self.advance()
        if self._comp_delims(Delimiters._get_delimiters()["LOG_OP_DELIM"]):
            return self.rs171()
        
        self.errors.append(
            Token(
                "ERROR",
                self.current_token_text(),
                self.line,
                self.col - 1,
                "Invalid Character",
            )
        )

    def rs171(self): return Token("&&", self.current_token_text(), self.line, self.col - 1)

    # =============================================
    # OR '||': ||
    # =============================================
    def rs172(self): 
        self.advance()
        if self.current_char == "|": return self.rs173()

        self.errors.append(
            Token(
                "ERROR",
                self.current_token_text(),
                self.line,
                self.col - 1,
                "Invalid Character",
            )
        )

    def rs173(self): 
        self.advance()
        if self._comp_delims(Delimiters._get_delimiters()["LOG_OP_DELIM"]):
            return self.rs174()

        self.errors.append(
            Token(
                "ERROR",
                self.current_token_text(),
                self.line,
                self.col - 1,
                "Invalid Character",
            )
        )

    def rs174(self):  
        return Token("||", self.current_token_text(), self.line, self.col - 1)

    # =============================================
    # OPEN-CB '{'
    # =============================================
    def rs175(self):  
        self.advance()
        if self._comp_delims(Delimiters._get_delimiters()["ALPHANUMERIC"]):
            return self.rs176()
        
        self.errors.append(
            Token(
                "ERROR",
                self.current_token_text(),
                self.line,
                self.col - 1,
                "Invalid Character",
            )
        )

    def rs176(self): return Token("{", self.current_token_text(), self.line, self.col - 1)

    # =============================================
    # CLOSED-CB '}'
    # =============================================
    def rs177(self):  
        self.advance()
        if self._comp_delims(Delimiters._get_delimiters()["CLOSECB_DELIM"]):
            return self.rs178()
        
        self.errors.append(
            Token(
                "ERROR",
                self.current_token_text(),
                self.line,
                self.col - 1,
                "Invalid Character",
            )
        )

    def rs178(self): return Token("}", self.current_token_text(), self.line, self.col - 1)

    # =============================================
    # OPEN-P '('
    # =============================================
    def rs179(self):  
        self.advance()
        if self._comp_delims(Delimiters._get_delimiters()["OPENP_DELIM"]):
            return self.rs180()
        
        self.errors.append(
            Token(
                "ERROR",
                self.current_token_text(),
                self.line,
                self.col - 1,
                "Invalid Character",
            )
        )

    def rs180(self): return Token("(", self.current_token_text(), self.line, self.col - 1)

    # =============================================
    # CLOSED-P ')'
    # =============================================
    def rs181(self):  
        self.advance()
        if self._comp_delims(Delimiters._get_delimiters()["CLOSEP_DELIM"]):
            return self.rs182()
        
        self.errors.append(
            Token(
                "ERROR",
                self.current_token_text(),
                self.line,
                self.col - 1,
                "Invalid Character",
            )
        )

    def rs182(self): return Token(")", self.current_token_text(), self.line, self.col - 1)

    # =============================================
    # OPEN-SB '['
    # =============================================
    def rs183(self):  
        self.advance()
        if self._comp_delims(Delimiters._get_delimiters()["OPENSB_DELIM"]):
            return self.rs184()
        
        self.errors.append(
            Token(
                "ERROR",
                self.current_token_text(),
                self.line,
                self.col - 1,
                "Invalid Character",
            )
        )

    def rs184(self): return Token("[", self.current_token_text(), self.line, self.col - 1)

    # =============================================
    # CLOSED-SB ']'
    # =============================================
    def rs185(self):  
        self.advance()
        if self._comp_delims(Delimiters._get_delimiters()["CLOSESB_DELIM"]):
            return self.rs186()
        
        self.errors.append(
            Token(
                "ERROR",
                self.current_token_text(),
                self.line,
                self.col - 1,
                "Invalid Character",
            )
        )

    def rs186(self): return Token("]", self.current_token_text(), self.line, self.col - 1)

    # =============================================
    # ADDR '@'
    # =============================================
    def rs187(self):  
        self.advance()
        if self._comp_delims(Delimiters._get_delimiters()["LOWLET"]):
            return self.rs188()
        
        self.errors.append(
            Token(
                "ERROR",
                self.current_token_text(),
                self.line,
                self.col - 1,
                "Invalid Character",
            )
        )

    def rs188(self): return Token("@", self.current_token_text(), self.line, self.col - 1)

    # =============================================
    # COLON ':'
    # =============================================
    def rs189(self):  
        self.advance()
        if self._comp_delims(Delimiters._get_delimiters()["COLON_DELIM"]):
            return self.rs190()
        
        self.errors.append(
            Token(
                "ERROR",
                self.current_token_text(),
                self.line,
                self.col - 1,
                "Invalid Character",
            )
        )

    def rs190(self): return Token(":", self.current_token_text(), self.line, self.col - 1)

    # =============================================
    # MEM '$'
    # =============================================
    def rs191(self):  
        self.advance()
        if self._comp_delims(Delimiters._get_delimiters()["LOWLET"]):
            return self.rs192()
        
        self.errors.append(
            Token(
                "ERROR",
                self.current_token_text(),
                self.line,
                self.col - 1,
                "Invalid Character",
            )
        )

    def rs192(self): return Token("$", self.current_token_text(), self.line, self.col - 1)

    # =============================================
    # COMMA ','
    # =============================================
    def rs193(self):  
        self.advance()
        if self._comp_delims(Delimiters._get_delimiters()["COMMA_DELIM"]):
            return self.rs194()
        
        self.errors.append(
            Token(
                "ERROR",
                self.current_token_text(),
                self.line,
                self.col - 1,
                "Invalid Character",
            )
        )

    def rs194(self): return Token(",", self.current_token_text(), self.line, self.col - 1)