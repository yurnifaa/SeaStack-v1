#backend/identifier_handler.py
from lexer_token import Token

class IdentifierHandler:
    
    def _make_identifier(self):
        """Handles identifiers (DFA pg 79) and RETURNS the token."""
        line, col = self.line, self.col
        result = ""

        if not (self.current_char.islower() or self.current_char == "_"):
            return

        result += self.current_char
        self.advance()

        # Identifier loop
        while self.current_char is not None and (
            self.current_char.islower()
            or self.current_char.isdigit()
            or self.current_char == "_"
        ):
            result += self.current_char
            self.advance()

        # Check length (max 20 chars)
        if len(result) > 20:
            err_token = Token(
                "ERROR",
                result,
                line,
                col,
                f"identifier '{result}' exceeds 20 character limit",
            )
            self.errors.append(err_token)
            # Return the error token so the lexer can (optionally) handle it
            # Or just return None if you only want to log it
            return err_token 
            

        # We have a valid identifier. Check our Symbol Table.
        if result not in self.identifier_table:
            # New identifier, add it to the table
            self.identifier_table[result] = f"identifier #{len(self.identifier_table) + 1}"

        token_type = self.identifier_table[result]
        
        return Token(token_type, result, line, col)