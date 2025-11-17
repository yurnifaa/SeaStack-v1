#backend/identifier_handler.py
from lexer_token import Token

class IdentifierHandler: 

    def _is_alphanumeric_or_underscore(self):
        #Checks if the current character is valid for an identifier body
        char = self.current_char
        return char is not None and (char.islower() or char.isdigit() or char == "_")

    # Initial State (Entry Point)
    def _make_identifier(self):
        if self.current_char is None:
            return
        
        return self.i193()

    # State i193 (Character 1 / New Start) 
    def i193(self):
        #Processes character 1 and transitions to the next state or acceptance
        if self._is_alphanumeric_or_underscore():
            self.advance()
            return self.i195()
        
        return self.i194()

    def i194(self):
        #Acceptance state for a 1-character identifier
        self.finalize_id("id")
        return None

    # State i195 (Character 2) 
    def i195(self):
        #Processes character 2 and transitions/accepts
        if self._is_alphanumeric_or_underscore():
            self.advance()
            return self.i197()
        
        return self.i196()

    def i196(self):
        #Acceptance state for a 2-character identifier
        self.finalize_id("id")
        return None

    # State i197 (Character 3) 
    def i197(self):
        #Processes character 3 and transitions/accepts
        if self._is_alphanumeric_or_underscore():
            self.advance()
            return self.i199()
        
        return self.i198()

    def i198(self):
        #Acceptance state for a 3-character identifier
        self.finalize_id("id")
        return None
    
    #  State i199 (Character 4)
    def i199(self):
        #Processes character 4 and transitions/accepts
        if self._is_alphanumeric_or_underscore():
            self.advance()
            return self.i201()
        
        return self.i200()

    def i200(self):
        #Acceptance state for a 4-character identifier
        self.finalize_id("id")
        return None

    #  State i201 (Character 5) 
    def i201(self):
        #Processes character 5 and transitions/accepts
        if self._is_alphanumeric_or_underscore():
            self.advance()
            return self.i203()
        
        return self.i202()

    def i202(self):
        #Acceptance state for a 5-character identifier
        self.finalize_id("id")
        return None

    #  State i203 (Character 6)
    def i203(self):
        #Processes character 6 and transitions/accepts
        if self._is_alphanumeric_or_underscore():
            self.advance()
            return self.i205()
        
        return self.i204()

    def i204(self):
        #Acceptance state for a 6-character identifier
        self.finalize_id("id")
        return None

    #  State i205 (Character 7) 
    def i205(self):
        #processes character 7 and transitions/accepts
        if self._is_alphanumeric_or_underscore():
            self.advance()
            return self.i207()
        
        return self.i206()

    def i206(self):
        #acceptance state for a 7-character identifier
        self.finalize_id("id")
        return None

    #State i207 (Character 8) 
    def i207(self):
        #Processes character 8 and transitions/accepts
        if self._is_alphanumeric_or_underscore():
            self.advance()
            return self.i209()
        
        return self.i208()

    def i208(self):
        #Acceptance state for an 8-character identifier
        self.finalize_id("id")
        return None

    #State i209 (Character 9)
    def i209(self):
        #Processes character 9 and transitions/accepts
        if self._is_alphanumeric_or_underscore():
            self.advance()
            return self.i211()
        
        return self.i210()

    def i210(self):
        #Acceptance state for a 9-character identifier
        self.finalize_id("id")
        return None

    #State i211 (Character 10)
    def i211(self):
        #Processes character 10 and transitions/accepts
        if self._is_alphanumeric_or_underscore():
            self.advance()
            return self.i213()
        
        return self.i212()

    def i212(self):
        #Acceptance state for a 10-character identifier
        self.finalize_id("id")
        return None

    # State i213 (Character 11) 
    def i213(self):
        #Processes character 11 and transitions/accepts
        if self._is_alphanumeric_or_underscore():
            self.advance()
            return self.i215()
        
        return self.i214()

    def i214(self):
        #Acceptance state for an 11-character identifier
        self.finalize_id("id")
        return None

    # State i215 (Character 12)
    def i215(self):
        #Processes character 12 and transitions/accepts
        if self._is_alphanumeric_or_underscore():
            self.advance()
            return self.i217()
        
        return self.i216()

    def i216(self):
        #Acceptance state for a 12-character identifier
        self.finalize_id("id")
        return None

    # State i217 (Character 13)
    def i217(self):
        #Processes character 13 and transitions/accepts
        if self._is_alphanumeric_or_underscore():
            self.advance()
            return self.i219()
        
        return self.i218()

    def i218(self):
        #Acceptance state for a 13-character identifier
        self.finalize_id("id")
        return None
    
    # State i219 (Character 14)
    def i219(self):
        #Processes character 14 and transitions/accepts
        if self._is_alphanumeric_or_underscore():
            self.advance()
            return self.i221()
        
        return self.i220()

    def i220(self):
        #Acceptance state for a 14-character identifier
        self.finalize_id("id")
        return None

    # State i221 (Character 15)
    def i221(self):
        #Processes character 15 and transitions/accepts
        if self._is_alphanumeric_or_underscore():
            self.advance()
            return self.i223()
        
        return self.i222()

    def i222(self):
        #Acceptance state for a 15-character identifier
        self.finalize_id("id")
        return None

    # State i223 (Character 16)
    def i223(self):
        #Processes character 16 and transitions/accepts
        if self._is_alphanumeric_or_underscore():
            self.advance()
            return self.i225()
        
        return self.i224()

    def i224(self):
        #Acceptance state for a 16-character identifier.
        self.finalize_id("id")
        return None

    # State i225 (Character 17)
    def i225(self):
        #Processes character 17 and transitions/accepts
        if self._is_alphanumeric_or_underscore():
            self.advance()
            return self.i227()
        
        return self.i226()

    def i226(self):
        #Acceptance state for a 17-character identifier
        self.finalize_id("id")
        return None

    # State i227 (Character 18)
    def i227(self):
        #Processes character 18 and transitions/accepts
        if self._is_alphanumeric_or_underscore():
            self.advance()
            return self.i229()
        
        return self.i228()

    def i228(self):
        #Acceptance state for an 18-character identifier
        self.finalize_id("id")
        return None
        
    # State i229 (Character 19) 
    def i229(self):
        #Processes character 19 and transitions/accepts
        if self._is_alphanumeric_or_underscore():
            self.advance()
            return self.i231()
        
        return self.i230()

    def i230(self):
        #Acceptance state for a 19-character identifier
        self.finalize_id("id")
        return None

    # State i231 (Character 20 - Max Length) 
    def i231(self):
        #Processes the 20th character and checks for the maximum length error (21st char)
        # Check for the 21st character
        if self._is_alphanumeric_or_underscore():
            self.advance()
            
            # Consume remaining invalid identifier characters
            while self._is_alphanumeric_or_underscore():
                self.advance()

            # Record the length limit error
            self.errors.append(
                Token(
                    "ERROR",
                    self.current_token_text(),
                    self.line,
                    self.col,
                    f"identifier '{self.current_token_text()}' exceeds 20 character limit",
                )
            )
            return None
        
        # Valid identifier of exact length 20
        return self.i232()

    def i232(self):
        #Acceptance state for a 20-character identifier
        self.finalize_id("id")
        return None

    # Final Acceptance Logic 
    def finalize_id(self, lexeme_type):
        #Finalizes the accepted identifier, manages the symbol table, and checks delimiters.
        result = self.current_token_text()
        line, col = self.line, self.col

        # Look up/assign an ID number
        if result not in self.identifier_table:
            self.identifier_table[result] = f"id{len(self.identifier_table) + 1}"

        token_type = self.identifier_table[result]
        
        # Check delimiter rule and append token/error
        self._add_or_error(token_type, result, line, col, "id_delim")
        return None

    def current_token_text(self):
        #Retrieves the full text of the token being built using Lexer's state pointers
        return self.text[self.token_start_pos:self.pos]