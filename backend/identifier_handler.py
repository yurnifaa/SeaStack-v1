#backend/identifier_handler.py
from lexer_token import Token

class IdentifierHandler:
    
    def _make_identifier(self):
        """Handles identifiers (DFA pg 79)."""
        line, col = self.line, self.col
        result = ""

        if not (self.current_char.islower() or self.current_char == "_"):
            # This should be unreachable if called from get_next_token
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

        # Do it in TD style: 187 -> 226
        # Check length (max 20 chars)
        if len(result) > 20:
            self.errors.append(
                Token(
                    "ERROR",
                    result,
                    line,
                    col,
                    f"identifier '{result}' exceeds 20 character limit",
                )
            )
            return

        # We have a valid identifier. Check our Symbol Table.
        if result not in self.identifier_table:
            # New identifier, add it to the table
            self.identifier_table[result] = f"id{len(self.identifier_table) + 1}"

        token_type = self.identifier_table[result]
        self.tokens.append(Token(token_type, result, line, col))
        return