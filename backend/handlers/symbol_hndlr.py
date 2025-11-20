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
                self.current_token_text() + (self.current_char or ""),
                self.line,
                self.col,
                "Invalid character",
            )
        )

    def rs121(self):  
        return Token("+", self.current_token_text(), self.line, self.col)

    # --- INC '+#' ---
    def rs122(self):  
        self.advance()
        if self._comp_delims(Delimiters._get_delimiters()["ALPHANUMERIC"]):
            return self.rs123()
        
        self.errors.append(
            Token(
                "ERROR",
                self.current_token_text() + (self.current_char or ""),
                self.line,
                self.col,
                "Invalid character",
            )
        )

    def rs123(self): return Token("+#", self.current_token_text(), self.line, self.col)
    
    # --- ADD-ASSIGN '+=' ---
    def rs124(self):  
        self.advance()
        if self._comp_delims(Delimiters._get_delimiters()["GEN_OP_DELIM"]):
            return self.rs125()
        
        self.errors.append(
            Token(
                "ERROR",
                self.current_token_text() + (self.current_char or ""),
                self.line,
                self.col,
                "Invalid character",
            )
        )

    def rs125(self): return Token("+=", self.current_token_text(), self.line, self.col)
    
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
                self.current_token_text() + (self.current_char or ""),
                self.line,
                self.col,
                "Invalid character",
            )
        )

    def rs127(self):  
        return Token("-", self.current_token_text(), self.line, self.col)

    # --- DEC '-#' ---
    def rs128(self): 
        self.advance()
        if self._comp_delims(Delimiters._get_delimiters()["ALPHANUMERIC"]):
            return self.rs129()
        
        self.errors.append(
            Token(
                "ERROR",
                self.current_token_text() + (self.current_char or ""),
                self.line,
                self.col,
                "Invalid character",
            )
        )

    def rs129(self): return Token("-#", self.current_token_text(), self.line, self.col)
    
    # --- SUB-ASSIGN '-=' ---
    def rs130(self):  
        self.advance()
        if self._comp_delims(Delimiters._get_delimiters()["GEN_OP_DELIM"]):
            return self.rs131()
        
        self.errors.append(
            Token(
                "ERROR",
                self.current_token_text() + (self.current_char or ""),
                self.line,
                self.col,
                "Invalid character",
            )
        )

    def rs131(self): return Token("-=", self.current_token_text(), self.line, self.col)
    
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
                self.current_token_text() + (self.current_char or ""),
                self.line,
                self.col,
                "Invalid character",
            )
        )

    def rs133(self):  
        return Token("*", self.current_token_text(), self.line, self.col)

    # --- MULTI-ASSIGN '*=' ---
    def rs134(self):  
        self.advance()
        if self._comp_delims(Delimiters._get_delimiters()["GEN_OP_DELIM"]):
            return self.rs135()
        
        self.errors.append(
            Token(
                "ERROR",
                self.current_token_text() + (self.current_char or ""),
                self.line,
                self.col,
                "Invalid character",
            )
        )

    def rs135(self): return Token("*=", self.current_token_text(), self.line, self.col)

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
                self.current_token_text() + (self.current_char or ""),
                self.line,
                self.col,
                "Invalid character",
            )
        )

    def rs137(self):  
        return Token("/", self.current_token_text(), self.line, self.col)

    # --- DIV-ASSIGN '/=' ---
    def rs138(self):  
        self.advance()
        if self._comp_delims(Delimiters._get_delimiters()["GEN_OP_DELIM"]):
            return self.rs139()
        
        self.errors.append(
            Token(
                "ERROR",
                self.current_token_text() + (self.current_char or ""),
                self.line,
                self.col,
                "Invalid character",
            )
        )

    def rs139(self): return Token("/=", self.current_token_text(), self.line, self.col)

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
                self.current_token_text() + (self.current_char or ""),
                self.line,
                self.col,
                "Invalid character",
            )
        )

    def rs141(self):  
        return Token("%", self.current_token_text(), self.line, self.col)

    # --- MOD-ASSIGN '%=' ---
    def rs142(self):  
        self.advance()
        if self._comp_delims(Delimiters._get_delimiters()["GEN_OP_DELIM"]):
            return self.rs143()
        
        self.errors.append(
            Token(
                "ERROR",
                self.current_token_text() + (self.current_char or ""),
                self.line,
                self.col,
                "Invalid character",
            )
        )

    def rs143(self): return Token("%=", self.current_token_text(), self.line, self.col)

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
                self.current_token_text() + (self.current_char or ""),
                self.line,
                self.col,
                "Invalid character",
            )
        )

    def rs145(self):  
        return Token("^", self.current_token_text(), self.line, self.col)

    # --- EXP-ASSIGN '^=' ---
    def rs146(self):  
        self.advance()
        if self._comp_delims(Delimiters._get_delimiters()["GEN_OP_DELIM"]):
            return self.rs147()
        
        self.errors.append(
            Token(
                "ERROR",
                self.current_token_text() + (self.current_char or ""),
                self.line,
                self.col,
                "Invalid character",
            )
        )

    def rs147(self): return Token("^=", self.current_token_text(), self.line, self.col)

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
                self.current_token_text() + (self.current_char or ""),
                self.line,
                self.col,
                "Invalid character",
            )
        )

    def rs149(self):  # End after 1 digit
        return Token("=", self.current_token_text(), self.line, self.col)

    # --- EQUAL '==' ---
    def rs150(self):  
        self.advance()
        if self._comp_delims(Delimiters._get_delimiters()["LOG_OP_DELIM"]):
            return self.rs151()
        
        self.errors.append(
            Token(
                "ERROR",
                self.current_token_text() + (self.current_char or ""),
                self.line,
                self.col,
                "Invalid character",
            )
        )

    def rs151(self): return Token("==", self.current_token_text(), self.line, self.col)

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
                self.current_token_text() + (self.current_char or ""),
                self.line,
                self.col,
                "Invalid character after !",
            )
        )

    def rs153(self):  
        return Token("!", self.current_token_text(), self.line, self.col)

    # --- STMT TERM '!!' ---
    def rs154(self):  
        self.advance()
        if self._comp_delims(Delimiters._get_delimiters()["TERM_DELIM"]):
            return self.rs155()
        
        self.errors.append(
            Token(
                "ERROR",
                self.current_token_text() + (self.current_char or ""),
                self.line,
                self.col,
                "Invalid character",
            )
        )

    def rs155(self): return Token("!!", self.current_token_text(), self.line, self.col)
    
    # --- DOUBLE-NOT '!#' ---
    def rs156(self):  
        self.advance()
        if self._comp_delims(Delimiters._get_delimiters()["NOT_DELIM"]):
            return self.rs157()
        
        self.errors.append(
            Token(
                "ERROR",
                self.current_token_text() + (self.current_char or ""),
                self.line,
                self.col,
                "Invalid character",
            )
        )

    def rs157(self): return Token("!#", self.current_token_text(), self.line, self.col)
    
    # --- NOT-EQUAL '!=' ---
    def rs158(self):  
        self.advance()
        if self._comp_delims(Delimiters._get_delimiters()["LOG_OP_DELIM"]):
            return self.rs159()
        
        self.errors.append(
            Token(
                "ERROR",
                self.current_token_text() + (self.current_char or ""),
                self.line,
                self.col,
                "Invalid character",
            )
        )

    def rs159(self): return Token("!=", self.current_token_text(), self.line, self.col)
    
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
                self.current_token_text() + (self.current_char or ""),
                self.line,
                self.col,
                "Invalid character",
            )
        )

    def rs161(self):  
        return Token("<", self.current_token_text(), self.line, self.col)

    # --- LESS-EQ '<=' ---
    def rs162(self):  
        self.advance()
        if self._comp_delims(Delimiters._get_delimiters()["GEN_OP_DELIM"]):
            return self.rs163()
        
        self.errors.append(
            Token(
                "ERROR",
                self.current_token_text() + (self.current_char or ""),
                self.line,
                self.col,
                "Invalid character",
            )
        )

    def rs163(self): return Token("<=", self.current_token_text(), self.line, self.col)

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
                self.current_token_text() + (self.current_char or ""),
                self.line,
                self.col,
                "Invalid character",
            )
        )

    def rs165(self): 
        return Token(">", self.current_token_text(), self.line, self.col)

    # --- GREAT-E '>=' ---
    def rs166(self):  
        self.advance()
        if self._comp_delims(Delimiters._get_delimiters()["GEN_OP_DELIM"]):
            return self.rs167()
        
        self.errors.append(
            Token(
                "ERROR",
                self.current_token_text() + (self.current_char or ""),
                self.line,
                self.col,
                "Invalid character",
            )
        )

    def rs167(self): return Token(">=", self.current_token_text(), self.line, self.col)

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
                self.current_token_text() + (self.current_char or ""),
                self.line,
                self.col,
                "Invalid character",
            )
        )

    def rs169(self):  
        return Token("&", self.current_token_text(), self.line, self.col)

    # --- AND '&&' ---
    def rs170(self):  
        self.advance()
        if self._comp_delims(Delimiters._get_delimiters()["LOG_OP_DELIM"]):
            return self.rs171()
        
        self.errors.append(
            Token(
                "ERROR",
                self.current_token_text() + (self.current_char or ""),
                self.line,
                self.col,
                "Invalid character",
            )
        )

    def rs171(self): return Token("&&", self.current_token_text(), self.line, self.col)

    # =============================================
    # OR '||': ||
    # =============================================
    def rs172(self): 
        self.advance()
        if self.current_char == "|": return self.rs173()

        self.errors.append(
            Token(
                "ERROR",
                self.current_token_text() + (self.current_char or ""),
                self.line,
                self.col,
                "Invalid character",
            )
        )

    def rs173(self): 
        self.advance()
        if self._comp_delims(Delimiters._get_delimiters()["LOG_OP_DELIM"]):
            return self.rs174()

        self.errors.append(
            Token(
                "ERROR",
                self.current_token_text() + (self.current_char or ""),
                self.line,
                self.col,
                "Invalid character",
            )
        )

    def rs174(self):  
        return Token("||", self.current_token_text(), self.line, self.col)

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
                self.current_token_text() + (self.current_char or ""),
                self.line,
                self.col,
                "Invalid character",
            )
        )

    def rs176(self): return Token("{", self.current_token_text(), self.line, self.col)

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
                self.current_token_text() + (self.current_char or ""),
                self.line,
                self.col,
                "Invalid character",
            )
        )

    def rs178(self): return Token("}", self.current_token_text(), self.line, self.col)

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
                self.current_token_text() + (self.current_char or ""),
                self.line,
                self.col,
                "Invalid character",
            )
        )

    def rs180(self): return Token("(", self.current_token_text(), self.line, self.col)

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
                self.current_token_text() + (self.current_char or ""),
                self.line,
                self.col,
                "Invalid character",
            )
        )

    def rs182(self): return Token(")", self.current_token_text(), self.line, self.col)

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
                self.current_token_text() + (self.current_char or ""),
                self.line,
                self.col,
                "Invalid character",
            )
        )

    def rs184(self): return Token("[", self.current_token_text(), self.line, self.col)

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
                self.current_token_text() + (self.current_char or ""),
                self.line,
                self.col,
                "Invalid character",
            )
        )

    def rs186(self): return Token("]", self.current_token_text(), self.line, self.col)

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
                self.current_token_text() + (self.current_char or ""),
                self.line,
                self.col,
                "Invalid character",
            )
        )

    def rs188(self): return Token("@", self.current_token_text(), self.line, self.col)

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
                self.current_token_text() + (self.current_char or ""),
                self.line,
                self.col,
                "Invalid character",
            )
        )

    def rs190(self): return Token(":", self.current_token_text(), self.line, self.col)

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
                self.current_token_text() + (self.current_char or ""),
                self.line,
                self.col,
                "Invalid character",
            )
        )

    def rs192(self): return Token("$", self.current_token_text(), self.line, self.col)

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
                self.current_token_text() + (self.current_char or ""),
                self.line,
                self.col,
                "Invalid character",
            )
        )

    def rs194(self): return Token(",", self.current_token_text(), self.line, self.col)