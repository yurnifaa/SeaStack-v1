import sys


# --- Token Class ---
class Token:
    """
    Represents a single token with its type, value, line, and column.
    """

    def __init__(self, type, value, line, col, error_msg=None):
        self.type = type
        self.value = value
        self.line = line
        self.col = col
        self.error_msg = error_msg  # Used for "ERROR" tokens

    def __repr__(self):
        return f"Token({self.type}, '{self.value}', L{self.line}:C{self.col})"


# --- Lexer Class ---
class Lexer:
    def __init__(self, text):
        self.text = text
        self.pos = 0
        self.line = 1
        self.col = 1
        self.current_char = self.text[self.pos] if self.pos < len(self.text) else None
        # Symbol Table for identifiers (e.g., my_var -> id1)
        self.identifier_table = {}
        # We will build a list of tokens and errors
        self.tokens = []
        self.errors = []
        # Definition of digits
        self.isDigit = "0123456789"

    # --- Helper Methods ---
    def advance(self):
        """Moves the 'pos' pointer and updates line/col."""
        if self.current_char == "\n":
            self.line += 1
            self.col = 1
        else:
            self.col += 1

        self.pos += 1
        if self.pos < len(self.text):
            self.current_char = self.text[self.pos]
        else:
            self.current_char = None

    def peek(self):
        """Looks at the next character without consuming the current one."""
        peek_pos = self.pos + 1
        if peek_pos < len(self.text):
            return self.text[peek_pos]
        return None

    # METHODS FOR BACKTRACKING
    def save(self):
        """Saves the current lexer state for backtracking."""
        return (self.pos, self.line, self.col, self.current_char)

    def restore(self, state):
        """Restores the lexer state from a saved point."""
        self.pos, self.line, self.col, self.current_char = state

    # --- FOR SKIP COMMENT ---
    # should be able to handle both ~ (single-line) and ~(...)~ (multi-line) comments.
    # should It correctly loop until the end of the comment and adds the comment token to the list (which compiler_interface.py should filters out of the UI).
    def skip_comment(self):
        """Handles single-line (~) and multi-line ~( ... )~ comments."""
        if self.current_char != "~":
            return False  # Not a comment

        line, col = self.line, self.col
        comment_text = ""
        self.advance()  # Consume the initial '~'

        # Check for multi-line comment ~( ... )~
        if self.current_char == "(":
            self.advance()  # Consume '('
            comment_text += "~("

            while self.current_char is not None:
                if self.current_char == ")":
                    # Peek to see if next char is '~' to close comment
                    if self.peek() == "~":
                        self.advance()  # consume ')'
                        self.advance()  # consume '~'
                        comment_text += ")~"
                        self.tokens.append(
                            Token("multi-comment", comment_text, line, col)
                        )
                        return True
                    else:
                        comment_text += self.current_char
                        self.advance()
                else:
                    comment_text += self.current_char
                    self.advance()
            # Unterminated multi-line comment
            self.errors.append(
                Token(
                    "ERROR", comment_text, line, col, "unterminated multi-line comment"
                )
            )
            return True
        # Single-line comment ~...
        else:
            comment_text += "~"
            while self.current_char is not None and self.current_char != "\n":
                comment_text += self.current_char
                self.advance()
            self.tokens.append(Token("single-comment", comment_text, line, col))
            return True

    def _make_number(self):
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
        # TODO: [BUG FIXED].
        while self.current_char is not None and (
            self.current_char.islower()
            or self.current_char.isdigit()
            or self.current_char == "_"
        ):
            result += self.current_char
            self.advance()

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

                # BACK
                if self.current_char == 'A':
                    self.advance()
                    if self.current_char == 'C':
                        self.advance()
                        if self.current_char == 'K':
                            self.advance()
                            # Delimiter: whitespace, (, !
                            if self.current_char is None or self.current_char.isspace() or self.current_char in "(!":
                                self.tokens.append(Token("BACK", "BACK", line, col))
                                return

                # BOOL
                if self.current_char == 'O':
                    self.advance()
                    if self.current_char == 'O':
                        self.advance()
                        if self.current_char == 'L':
                            self.advance()
                            # Delimiter: whitespace
                            if self.current_char is None or self.current_char.isspace():
                                self.tokens.append(Token("BOOL", "BOOL", line, col))
                                return

                # CHART
                if self.current_char == 'H':
                    self.advance()
                    if self.current_char == 'A':
                        self.advance()
                        if self.current_char == 'R':
                            self.advance()
                            if self.current_char == 'T':
                                self.advance()
                                # Delimiter: whitespace, (
                                if self.current_char is None or self.current_char.isspace() or self.current_char == '(':
                                    self.tokens.append(Token("CHART", "CHART", line, col))
                                    return

                # COIN
                if self.current_char == 'I':
                    self.advance()
                    if self.current_char == 'N':
                        self.advance()
                        # Delimiter: whitespace
                        if self.current_char is None or self.current_char.isspace():
                            self.tokens.append(Token("COIN", "COIN", line, col))
                            return

                # COURSE
                if self.current_char == 'U':
                    self.advance()
                    if self.current_char == 'R':
                        self.advance()
                        if self.current_char == 'S':
                            self.advance()
                            if self.current_char == 'E':
                                self.advance()
                                # Delimiter: whitespace, :
                                if self.current_char is None or self.current_char.isspace() or self.current_char == ':':
                                    self.tokens.append(Token("COURSE", "COURSE", line, col))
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
                        if self.current_char is None or self.current_char.isspace() or self.current_char in '(!(':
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
                            if self.current_char is None or self.current_char.isspace():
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
                        # Check for DROPLOOK first
                        if self.current_char == 'L':  # DROPLOOK
                            self.advance()
                            if self.current_char == 'O':
                                self.advance()
                                if self.current_char == 'O':
                                    self.advance()
                                    if self.current_char == 'K':
                                        self.advance()
                                        if self.current_char is None or self.current_char.isspace():
                                            self.tokens.append(Token("DROPLOOK", "DROPLOOK", line, col))
                                            return
                        # If not DROPLOOK, it's just DROP
                        elif self.current_char is None or self.current_char.isspace():
                            self.tokens.append(Token("DROP", "DROP", line, col))
                            return


        # --- Branch E WORDS ---
        elif self.current_char == 'E':
            self.advance()
            if self.current_char == 'C':  # ECHO
                self.advance()
                if self.current_char == 'H':
                    self.advance()
                    if self.current_char == 'O':
                        self.advance()
                        if self.current_char is None or self.current_char.isspace():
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
                        if self.current_char == '-':
                            self.advance()
                            if self.current_char == 'H':
                                self.advance()
                                if self.current_char == 'E':
                                    self.advance()
                                    if self.current_char == 'A':
                                        self.advance()
                                        if self.current_char == 'V':
                                            self.advance()
                                            if self.current_char == 'E':
                                                self.advance()
                                                if self.current_char is None or self.current_char.isspace():
                                                    self.tokens.append(Token("HAUL-HEAVE", "HAUL-HEAVE", line, col))
                                                    return
            elif self.current_char == 'E':  # HEAVE
                self.advance()
                if self.current_char == 'A':
                    self.advance()
                    if self.current_char == 'V':
                        self.advance()
                        if self.current_char == 'E':
                            self.advance()
                            if self.current_char is None or self.current_char.isspace():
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
                            if self.current_char is None or self.current_char.isspace():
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
                        if self.current_char is None or self.current_char.isspace():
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
                        if self.current_char is None or self.current_char.isspace():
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
                        if self.current_char is None or self.current_char.isspace():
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

    def _make_string_literal(self):
        """Handles SCROLL literals (DFA pg 84)."""
        line, col = self.line, self.col
        result = ""
        self.advance()  # consume the opening "

        while self.current_char is not None and self.current_char != '"':
            if self.current_char == "\\":
                # Handle escape sequences
                self.advance()
                if self.current_char == "n":
                    result += "\n"
                elif self.current_char == "t":
                    result += "\t"
                elif self.current_char == "d":
                    result += '"'
                else:
                    # Invalid escape sequence
                    self.errors.append(
                        Token(
                            "ERROR",
                            f"\\{self.current_char}",
                            self.line,
                            self.col - 1,
                            "invalid escape sequence",
                        )
                    )
                    result += self.current_char  # Add it anyway to continue parsing
            else:
                result += self.current_char

            self.advance()

        if self.current_char is None:
            # Unterminated string
            self.errors.append(
                Token("ERROR", f'"{result}', line, col, "unterminated string literal")
            )
            return

        # Consume the closing "
        self.advance()
        self.tokens.append(Token("SCROLL-lit", f'"{result}"', line, col))
        return

    def _make_parch_literal(self):
        """Handles PARCH literals (DFA pg 84)."""
        line, col = self.line, self.col
        self.advance()  # consume the opening '

        if self.current_char is None:
            self.errors.append(
                Token("ERROR", "'", line, col, "unterminated character literal")
            )
            return

        char = self.current_char
        self.advance()  # consume the char

        if self.current_char != "'":
            self.errors.append(
                Token(
                    "ERROR",
                    f"'{char}{self.current_char}",
                    line,
                    col,
                    "unclosed character literal",
                )
            )
            # Keep advancing until we find a ' or whitespace
            while (
                self.current_char is not None
                and self.current_char != "'"
                and not self.current_char.isspace()
            ):
                self.advance()
            if self.current_char == "'":
                self.advance()
            return

        # Consume the closing '
        self.advance()
        self.tokens.append(Token("PARCH-lit", f"'{char}'", line, col))
        return

    def _make_symbol(self):
        """Handles all symbols (DFAs pg 76-78)."""
        char = self.current_char
        line, col = self.line, self.col
        self.advance()  # Consume the character

        # This is where all the DFAs.

        if char == "+":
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

        # TODO: Add logic for all other symbols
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

    # --- Public Main Method ---

    def tokenize(self):
        """
        The main entry point. Consumes the entire text and returns
        a list of tokens and a list of errors.
        """

        while self.current_char is not None:

            line, col = self.line, self.col
            char = self.current_char

            # Handle ALL whitespace (space, tab, newline, carriage return, etc.)
            if char.isspace():
                if char == "\n":
                    self.tokens.append(Token("newline", "\\n", line, col))
                elif char == " ":
                    self.tokens.append(Token("space", "space", line, col))
                elif char == "\t":
                    self.tokens.append(Token("space", "space", line, col))
                # We ignore other whitespace like \r by just advancing
                self.advance()
                continue  # Go back to start of while loop

            # Skip comments
            if char == "~":
                if self.skip_comment():
                    continue  # Go back to start of while loop
                else:
                    # This case means we just have a '~' by itself,,, which is an invalid character.
                    self.errors.append(
                        Token("ERROR", char, line, col, f"invalid character '{char}'")
                    )
                    self.advance()
                    continue

            # Check for Keywords (Uppercase)
            if char.isupper():
                self._make_keyword()
                continue

            # Check for Identifiers (Lowercase or _)
            if char.islower() or char == "_":
                self._make_identifier()
                continue

            # Check for Numbers (COIN or DIME)
            # Note: We also check for '-' here, but _make_number()
            # needs to be smart enough to know if it's a number or
            # the subtraction operator.
            if char.isdigit() or (
                char == "-" and self.peek() is not None and self.peek().isdigit()
            ):
                self._make_number()
                continue

            # Check for SCROLL literal
            if char == '"':
                self._make_string_literal()
                continue

            # Check for PARCH literal
            if char == "'":
                self._make_parch_literal()
                continue

            # Check for all other symbols
            try:
                # This will catch symbols and any remaining invalid chars
                self._make_symbol()
            except Exception as e:
                self.errors.append(
                    Token("ERROR", char, line, col, f"unexpected lexer error: {e}")
                )
                self.advance()  # Ensure we don't loop forever

        # End of File
        return self.tokens, self.errors