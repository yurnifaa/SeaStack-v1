# lexer_handlers/reservedword_handler.py
from lexer_token import Token

class ReservedWordHandler:
    
    def _make_keyword(self):
        """Handles all keywords by following the DFA Trie."""
        state = self.save()
        line, col = self.line, self.col

        # --- Branch A WORDS ---
        if self.current_char == 'A':
            self.advance()
            if self.current_char == 'B':  # ABYSS
                self.advance()
                if self.current_char == 'Y':
                    self.advance()
                    if self.current_char == 'S':
                        self.advance()
                        if self.current_char == 'S':
                            self.advance()
                            # Delimiter: whitespace 
                            if self.current_char is None or self.current_char.isspace():
                                self.tokens.append(Token("ABYSS", "ABYSS", line, col))
                                return
            elif self.current_char == 'D':  # ADRIFT
                self.advance()
                if self.current_char == 'R':
                    self.advance()
                    if self.current_char == 'I':
                        self.advance()
                        if self.current_char == 'F':
                            self.advance()
                            if self.current_char == 'T':
                                self.advance()
                                # Delimiter: whitespace, ':'
                                if self.current_char is None or self.current_char.isspace() or self.current_char == ':':
                                    self.tokens.append(Token("ADRIFT", "ADRIFT", line, col))
                                    return
            elif self.current_char == 'H':  # AHOY
                self.advance()
                if self.current_char == 'O':
                    self.advance()
                    if self.current_char == 'Y':
                        self.advance()
                        # Delimiter: '(' or whitespace 
                        if self.current_char is None or self.current_char.isspace() or self.current_char == '(':
                            self.tokens.append(Token("AHOY", "AHOY", line, col))
                            return
            elif self.current_char == 'S':  # ASK
                self.advance()
                if self.current_char == 'K':
                    self.advance()
                    # Delimiter: '(' or whitespace
                    if self.current_char is None or self.current_char.isspace() or self.current_char == '(':
                        self.tokens.append(Token("ASK", "ASK", line, col))
                        return
            elif self.current_char == 'Y':  # AYE
                self.advance()
                if self.current_char == 'E':
                    self.advance()
                    # Delimiter: whitespace, &, |, ), !
                    if self.current_char is None or self.current_char.isspace() or self.current_char in "&|!)":
                        self.tokens.append(Token("AYE", "AYE", line, col))
                        return

        # --- Branch B WORDS ---
        elif self.current_char == 'B':
            self.advance()
            if self.current_char == 'A':  # BACK
                self.advance()
                if self.current_char == 'C':
                    self.advance()
                    if self.current_char == 'K':
                        self.advance()
                        if self.current_char is None or self.current_char.isspace() or self.current_char in '(!':
                            self.tokens.append(Token("BACK", "BACK", line, col))
                            return
            elif self.current_char == 'O':  # BOOL
                self.advance()
                if self.current_char == 'O':
                    self.advance()
                    if self.current_char == 'L':
                        self.advance()
                        if self.current_char is None or self.current_char.isspace():
                            self.tokens.append(Token("BOOL", "BOOL", line, col))
                            return

        # --- Branch C WORDS ---
        elif self.current_char == 'C':
            self.advance()
            if self.current_char == 'H':  # CHART
                self.advance()
                if self.current_char == 'A':
                    self.advance()
                    if self.current_char == 'R':
                        self.advance()
                        if self.current_char == 'T':
                            self.advance()
                            if self.current_char is None or self.current_char.isspace() or self.current_char in '(':
                                self.tokens.append(Token("CHART", "CHART", line, col))
                                return
            elif self.current_char == 'O':  # COIN or COURSE
                self.advance()
                if self.current_char == 'I':  # COIN
                    self.advance()
                    if self.current_char == 'N':
                        self.advance()
                        if self.current_char is None or self.current_char.isspace():
                            self.tokens.append(Token("COIN", "COIN", line, col))
                            return
                elif self.current_char == 'U':  # COURSE
                    self.advance()
                    if self.current_char == 'R':
                        self.advance()
                        if self.current_char == 'S':
                            self.advance()
                            if self.current_char == 'E':
                                self.advance()
                                if self.current_char is None or self.current_char.isspace():
                                    self.tokens.append(Token("COURSE", "COURSE", line, col))
                                    return

        # --- Branch D WORDS ---
        elif self.current_char == 'D':
            self.advance()
            if self.current_char == 'I':  # DIME
                self.advance()
                if self.current_char == 'M':
                    self.advance()
                    if self.current_char == 'E':
                        self.advance()
                        if self.current_char is None or self.current_char.isspace():
                            self.tokens.append(Token("DIME", "DIME", line, col))
                            return
            elif self.current_char == 'R':  # DROP or DROPLOOK
                self.advance()
                if self.current_char == 'O':
                    self.advance()
                    if self.current_char == 'P':
                        self.advance()
                        if self.current_char is None or self.current_char.isspace() or self.current_char in '[':
                            self.tokens.append(Token("DROP", "DROP", line, col))
                            return
                        # Check for DROPLOOK first
                        if self.current_char == 'L':  # DROPLOOK
                            self.advance()
                            if self.current_char == 'O':
                                self.advance()
                                if self.current_char == 'O':
                                    self.advance()
                                    if self.current_char == 'K':
                                        self.advance()
                                        if self.current_char is None or self.current_char.isspace() or self.current_char in '(':
                                            self.tokens.append(Token("DROPLOOK", "DROPLOOK", line, col))
                                            return
                        # If not DROPLOOK, it's just DROP
                        #elif self.current_char is None or self.current_char.isspace():
                        #    self.tokens.append(Token("DROP", "DROP", line, col))
                        #    return


        # --- Branch E WORDS ---
        elif self.current_char == 'E':
            self.advance()
            if self.current_char == 'C':  # ECHO
                self.advance()
                if self.current_char == 'H':
                    self.advance()
                    if self.current_char == 'O':
                        self.advance()
                        if self.current_char is None or self.current_char.isspace() or self.current_char in '(':
                            self.tokens.append(Token("ECHO", "ECHO", line, col))
                            return

        # --- Branch H WORDS ---
        elif self.current_char == 'H':
            self.advance()
            if self.current_char == 'A':  # HAUL-HEAVE
                self.advance()
                if self.current_char == 'U':
                    self.advance()
                    if self.current_char == 'L':
                        self.advance()
                        if self.current_char is None or self.current_char.isspace() or self.current_char in '[':
                            self.tokens.append(Token("HAUL", "HAUL", line, col))
                            return
            elif self.current_char == 'E':  # HEAVE
                self.advance()
                if self.current_char == 'A':
                    self.advance()
                    if self.current_char == 'V':
                        self.advance()
                        if self.current_char == 'E':
                            self.advance()
                            if self.current_char is None or self.current_char.isspace() or self.current_char in '(':
                                self.tokens.append(Token("HEAVE", "HEAVE", line, col))
                                return
            elif self.current_char == 'O':  # HOIST
                self.advance()
                if self.current_char == 'I':
                    self.advance()
                    if self.current_char == 'S':
                        self.advance()
                        if self.current_char == 'T':
                            self.advance()
                            if self.current_char is None or self.current_char.isspace() or self.current_char in '(':
                                self.tokens.append(Token("HOIST", "HOIST", line, col))
                                return

        # --- Branch L WORDS ---
        elif self.current_char == 'L':
            self.advance()
            if self.current_char == 'A':  # LAND
                self.advance()
                if self.current_char == 'N':
                    self.advance()
                    if self.current_char == 'D':
                        self.advance()
                        if self.current_char is None or self.current_char.isspace() or self.current_char in '!':
                            self.tokens.append(Token("LAND", "LAND", line, col))
                            return
            elif self.current_char == 'O':  # LOCKE or LOOK
                self.advance()
                if self.current_char == 'C':  # LOCKE
                    self.advance()
                    if self.current_char == 'K':
                        self.advance()
                        if self.current_char == 'E':
                            self.advance()
                            if self.current_char is None or self.current_char.isspace():
                                self.tokens.append(Token("LOCKE", "LOCKE", line, col))
                                return
                elif self.current_char == 'O':  # LOOK
                    self.advance()
                    if self.current_char == 'K':
                        self.advance()
                        if self.current_char is None or self.current_char.isspace() or self.current_char in '(':
                            self.tokens.append(Token("LOOK", "LOOK", line, col))
                        return


        # --- Branch M WORDS ---
        elif self.current_char == 'M':
            self.advance()
            if self.current_char == 'A':  # MAST
                self.advance()
                if self.current_char == 'S':
                    self.advance()
                    if self.current_char == 'T':
                        self.advance()
                        if self.current_char is None or self.current_char.isspace():
                            self.tokens.append(Token("MAST", "MAST", line, col))
                            return

        # --- Branch N WORDS ---
        elif self.current_char == 'N':
            self.advance()
            if self.current_char == 'A':  # NAY
                self.advance()
                if self.current_char == 'Y':
                    self.advance()
                    if self.current_char is None or self.current_char.isspace() or self.current_char in "&|!)":
                        self.tokens.append(Token("NAY", "NAY", line, col))
                        return

        # --- Branch P WORDS ---
        elif self.current_char == 'P':
            self.advance()
            if self.current_char == 'A':  # PARCH
                self.advance()
                if self.current_char == 'R':
                    self.advance()
                    if self.current_char == 'C':
                        self.advance()
                        if self.current_char == 'H':
                            self.advance()
                            if self.current_char is None or self.current_char.isspace():
                                self.tokens.append(Token("PARCH", "PARCH", line, col))
                                return

        # --- Branch S WORDS ---
        elif self.current_char == 'S':
            self.advance()
            if self.current_char == 'A':  # SAIL
                self.advance()
                if self.current_char == 'I':
                    self.advance()
                    if self.current_char == 'L':
                        self.advance()
                        if self.current_char is None or self.current_char.isspace() or self.current_char in '!':
                            self.tokens.append(Token("SAIL", "SAIL", line, col))
                            return
            elif self.current_char == 'C':  # SCROLL
                self.advance()
                if self.current_char == 'R':
                    self.advance()
                    if self.current_char == 'O':
                        self.advance()
                        if self.current_char == 'L':
                            self.advance()
                            if self.current_char == 'L':
                                self.advance()
                                if self.current_char is None or self.current_char.isspace():
                                    self.tokens.append(Token("SCROLL", "SCROLL", line, col))
                                    return

        # Not a recognized keyword, restore state and trigger uppercase error
        self.restore(state)
        self._make_uppercase_error()


    def _make_uppercase_error(self):
        """Creates an ERROR token for an invalid uppercase identifier."""
        line, col = self.line, self.col
        # We need to read the whole invalid word
        result = ""
        while self.current_char is not None and (
            self.current_char.isalnum() or self.current_char == "_"
        ):
            result += self.current_char
            self.advance()

        self.errors.append(
            Token(
                "ERROR",
                result,
                line,
                col,
                f"invalid identifier '{result}': must start with a lowercase letter",
            )
        )