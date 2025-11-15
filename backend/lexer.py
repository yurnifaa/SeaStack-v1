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
        # From PDF Regular Definition
        self.isUplet = "ABCDEHLMNPS"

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

    # --- NEW HELPER FUNCTIONS FOR DELIMITERS ---

    def _is_valid_delimiter(self, delim_set_name):
        """
        Checks if self.current_char matches a named delimiter set from the PDF.
        The "universal" delimiters (whitespace, None/EOF) are handled by this function.
        """
        char = self.current_char

        # Universal delimiters: End of file or any whitespace
        if char is None or char.isspace():
            return True

        # PDF Alphanumeric = {lowlet, digit}
        is_alphanumeric = char.islower() or char.isdigit()
        is_lowlet = char.islower()

        # gen_op: {+, -, *, /,%, ^, <, >, =, !, &, |}
        gen_op_chars = "+-*/%^<>=!&|"

        # Delimiter sets from PDF
        if delim_set_name == "id_delim":  # {whitespace, gen_op, (, ), {, ],,}
            return char in gen_op_chars or char in "(){}[],"

        if delim_set_name == "digit_delim":  # {whitespace, gen_op, ), }, ], :,,}
            return char in gen_op_chars or char in ")}]:,"

        if delim_set_name == "gen_op_delim":  # {whitespace, alphanumeric, -, (}
            return is_alphanumeric or char in "-("

        if delim_set_name == "log_op_delim":  # {whitespace, alphanumeric, A, N, "", (}
            return is_alphanumeric or char in 'AN"('

        if delim_set_name == "assign_delim":  # {log_op_delim, [}
            return (is_alphanumeric or char in 'AN"(') or char == '['

        if delim_set_name == "not_delim":  # {lowlet, A, N, (}
            return is_lowlet or char in "AN("

        if delim_set_name == "unary_hash_delim":  # For +#, -#, !#
            return is_alphanumeric  # e.g., +#my_var

        if delim_set_name == "scr_delim":  # {whitespace, !, ), &,,}
            return char in "!)&,"

        if delim_set_name == "parch_delim":  # From diagram: {whitespace, !, :}
            return char in "!:"

        if delim_set_name == "opencb_delim":  # {whitespace, }, alphanumeric}
            return char == '}' or is_alphanumeric

        if delim_set_name == "closecb_delim":  # {whitespace, !, =}
            return char in "!="

        if delim_set_name == "openp_delim":  # {whitespace, alphanumeric, C, D, P, S, (, ), ""}
            return is_alphanumeric or char in 'CDPS()"'

        if delim_set_name == "closep_delim":  # {whitespace, gen_op, ), [, !}
            return char in gen_op_chars or char in ")[!"

        if delim_set_name == "opensb_delim":  # {whitespace, newline, alphanumeric, uplet,,"", [}
            return is_alphanumeric or char in self.isUplet or char in '""['

        if delim_set_name == "closesb_delim":  # {whitespace, newline, uplet, ], !,,}
            return char in self.isUplet or char in "]!,"

        if delim_set_name == "at_delim":  # @ (page 9)
            return is_lowlet

        if delim_set_name == "colon_delim":  # : (page 9)
            return char in self.isUplet  # newline is covered by .isspace()

        if delim_set_name == "dollar_delim":  # $ (page 9)
            return is_lowlet

        # Fallback for unlisted delims (e.g., comma)
        # We can assume any non-token-starting char is fine.
        # This is a safe assumption for simple symbols.
        if delim_set_name == "default":
            return True

        # If no set matches, fail safely
        return False

    def _add_or_error(self, token_type, token_value, line, col, delim_set_name):
        """Adds token if delimiter is valid, otherwise adds error."""
        if self._is_valid_delimiter(delim_set_name):
            self.tokens.append(Token(token_type, token_value, line, col))
        else:
            char = self.current_char if self.current_char else "EOF"
            error_msg = f"Invalid delimiter '{char}' after {token_type}."

            # --- specific error messages ---
            if delim_set_name == "digit_delim":
                error_msg = f"Invalid character '{char}' after number. Valid delimiters are: space, newline, or an operator (e.g., +, -, ), ], }})."
            elif delim_set_name == "id_delim":
                error_msg = f"Invalid character '{char}' after identifier. Valid delimiters are: space, newline, or an operator (e.g., +, -, (, ], }})."
            elif delim_set_name == "gen_op_delim":
                error_msg = f"Invalid delimiter '{char}' after operator. Valid delimiters are: space, newline, an alphanumeric character, '-', or '('."
            elif delim_set_name == "log_op_delim":
                error_msg = f"Invalid delimiter '{char}' after operator. Valid delimiters are: space, newline, an alphanumeric character, 'A', 'N', '\"', or '('."
            elif delim_set_name == "assign_delim":
                error_msg = f"Invalid delimiter '{char}' after operator. Valid delimiters are: space, newline, an alphanumeric character, 'A', 'N', '\"', '(', or '['."
            elif delim_set_name == "not_delim":
                error_msg = f"Invalid delimiter '{char}' after '!'. Valid delimiters are: space, newline, a lowercase letter, 'A', 'N', or '('."
            elif delim_set_name == "unary_hash_delim":
                error_msg = f"Invalid delimiter '{char}' after unary operator. Must be followed by an alphanumeric character."
            elif delim_set_name == "scr_delim":
                error_msg = f"Invalid delimiter '{char}' after SCROLL literal. Valid delimiters are: space, newline, '!', ')', '&', or ','."
            elif delim_set_name == "parch_delim":
                error_msg = f"Invalid delimiter '{char}' after PARCH literal. Valid delimiters are: space, newline, '!', or ':'."
            elif delim_set_name == "opencb_delim":
                error_msg = f"Invalid delimiter '{char}' after '{{'. Valid delimiters are: space, newline, '}}', or an alphanumeric character."
            elif delim_set_name == "closecb_delim":
                error_msg = f"Invalid delimiter '{char}' after '}}'. Valid delimiters are: space, newline, '!', or '='."
            elif delim_set_name == "openp_delim":
                error_msg = f"Invalid delimiter '{char}' after '('. Valid delimiters are: space, newline, an alphanumeric character, 'C', 'D', 'P', 'S', '(', ')', or '\"'."
            elif delim_set_name == "closep_delim":
                error_msg = f"Invalid delimiter '{char}' after ')'. Valid delimiters are: space, newline, an operator, ')', '[', or '!'."
            elif delim_set_name == "opensb_delim":
                error_msg = f"Invalid delimiter '{char}' after '['. Valid delimiters are: space, newline, an alphanumeric character, an uppercase letter (C, D, P, S...), '\"', or '['."
            elif delim_set_name == "closesb_delim":
                error_msg = f"Invalid delimiter '{char}' after ']'. Valid delimiters are: space, newline, an uppercase letter, ']', '!', or ','."
            elif delim_set_name == "at_delim":
                error_msg = f"Invalid delimiter '{char}' after '@'. Must be followed by a lowercase letter."
            elif delim_set_name == "colon_delim":
                error_msg = f"Invalid delimiter '{char}' after ':'. Valid delimiters are: space, newline, or an uppercase letter (A, B, C...)."
            elif delim_set_name == "dollar_delim":
                error_msg = f"Invalid delimiter '{char}' after '$'. Must be followed by a lowercase letter."

            self.errors.append(
                Token(
                    "ERROR",
                    token_value + (char if char != "EOF" else ""),
                    line,
                    col,
                    error_msg
                )
            )

    # --- FOR SKIP COMMENT ---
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
                    "ERROR", comment_text, line, col, "Unterminated multi-line comment. Expected ')~'."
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
        line, col = self.line, self.col
        result = ""

        # --- Handle optional minus sign ---
        if self.current_char == "-":
            result += "-"
            self.advance()

        # --- COIN integer part (1–16 digits) ---
        if self.current_char is not None and self.current_char in self.isDigit:
            # Need to capture the *start* of the integer part in case of leading zeros
            int_part_start = self.pos
            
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
        else:
            # This handles the case of just "-" which is not a number
            # We restore and let _make_symbol handle it.
            self.restore((self.pos - 1, line, col, "-"))
            return

        # Get the integer part of the string, handling the minus sign
        int_part = self.text[int_part_start:self.pos]
        if result.startswith("-"):
            int_part = "-" + int_part

        # Ignore leading zeroes in COIN
        # Handle "0" and "-0" correctly
        if int_part == "0" or int_part == "-0":
             result = int_part
        elif int_part.startswith("-"):
             result = "-" + int_part[1:].lstrip("0")
             if result == "-": result = "-0" # case "-000"
        else:
             result = int_part.lstrip("0")
        
        if result == "": result = "0" # case "000"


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
                    # Keep at least one zero if all are zeroes
                    decimal_part = "0"
                else:
                    decimal_part = decimal_part.rstrip("0")

                result += decimal_part

                # Record the full DIME token if within limit
                self._add_or_error("DIME-lit", result, line, col, "digit_delim")
            else:
                self.errors.append(
                    Token("ERROR", result, line, col, "DIME requires at least 1 digit after dot")
                )
        else:
            # No dot → emit COIN token
            self._add_or_error("COIN-lit", result, line, col, "digit_delim")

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
        
        self._add_or_error(token_type, result, line, col, "id_delim")
        return

    def _make_keyword(self):
        """Handles all keywords by following the DFA Trie."""
        state = self.save()
        line, col = self.line, self.col
        char = "" # Helper to build error message

        # --- Branch A WORDS ---
        if self.current_char == 'A':
            char = "A"
            self.advance()
            if self.current_char == 'B':  # ABYSS
                char = "AB"
                self.advance()
                if self.current_char == 'Y':
                    char = "ABY"
                    self.advance()
                    if self.current_char == 'S':
                        char = "ABYS"
                        self.advance()
                        if self.current_char == 'S':
                            char = "ABYSS"
                            self.advance()
                            # Delimiter: whitespace
                            if self.current_char is None or self.current_char.isspace():
                                self.tokens.append(Token("ABYSS", "ABYSS", line, col))
                                return
                            else:
                                err_char = self.current_char if self.current_char else "EOF"
                                self.errors.append(
                                    Token("ERROR", char + err_char, line, col,
                                          f"Invalid delimiter '{err_char}' after keyword ABYSS. Valid delimiters are: space, newline.")
                                )
                                return
            elif self.current_char == 'D':  # ADRIFT
                char = "AD"
                self.advance()
                if self.current_char == 'R':
                    char = "ADR"
                    self.advance()
                    if self.current_char == 'I':
                        char = "ADRI"
                        self.advance()
                        if self.current_char == 'F':
                            char = "ADRIF"
                            self.advance()
                            if self.current_char == 'T':
                                char = "ADRIFT"
                                self.advance()
                                # Delimiter: whitespace, ':'
                                if self.current_char is None or self.current_char.isspace() or self.current_char == ':':
                                    self.tokens.append(Token("ADRIFT", "ADRIFT", line, col))
                                    return
                                else:
                                    err_char = self.current_char if self.current_char else "EOF"
                                    self.errors.append(
                                        Token("ERROR", char + err_char, line, col,
                                              f"Invalid delimiter '{err_char}' after keyword ADRIFT. Valid delimiters are: space, newline, ':'")
                                    )
                                    return
            elif self.current_char == 'H':  # AHOY
                char = "AH"
                self.advance()
                if self.current_char == 'O':
                    char = "AHO"
                    self.advance()
                    if self.current_char == 'Y':
                        char = "AHOY"
                        self.advance()
                        # Delimiter: '(' or whitespace
                        if self.current_char is None or self.current_char.isspace() or self.current_char == '(':
                            self.tokens.append(Token("AHOY", "AHOY", line, col))
                            return
                        else:
                            err_char = self.current_char if self.current_char else "EOF"
                            self.errors.append(
                                Token("ERROR", char + err_char, line, col,
                                      f"Invalid delimiter '{err_char}' after keyword AHOY. Valid delimiters are: space, newline, '('")
                            )
                            return
            elif self.current_char == 'S':  # ASK
                char = "AS"
                self.advance()
                if self.current_char == 'K':
                    char = "ASK"
                    self.advance()
                    # Delimiter: '(' or whitespace
                    if self.current_char is None or self.current_char.isspace() or self.current_char == '(':
                        self.tokens.append(Token("ASK", "ASK", line, col))
                        return
                    else:
                        err_char = self.current_char if self.current_char else "EOF"
                        self.errors.append(
                            Token("ERROR", char + err_char, line, col,
                                  f"Invalid delimiter '{err_char}' after keyword ASK. Valid delimiters are: space, newline, '('")
                        )
                        return
            elif self.current_char == 'Y':  # AYE
                char = "AY"
                self.advance()
                if self.current_char == 'E':
                    char = "AYE"
                    self.advance()
                    # Delimiter: whitespace, &, |, ), !
                    if self.current_char is None or self.current_char.isspace() or self.current_char in "&|!)":
                        self.tokens.append(Token("AYE", "AYE", line, col))
                        return
                    else:
                        err_char = self.current_char if self.current_char else "EOF"
                        self.errors.append(
                            Token("ERROR", char + err_char, line, col,
                                  f"Invalid delimiter '{err_char}' after keyword AYE. Valid delimiters are: space, newline, '&', '|', ')', '!'")
                        )
                        return

        # --- Branch B WORDS ---
        elif self.current_char == 'B':
            char = "B"
            self.advance()
            if self.current_char == 'A':  # BACK
                char = "BA"
                self.advance()
                if self.current_char == 'C':
                    char = "BAC"
                    self.advance()
                    if self.current_char == 'K':
                        char = "BACK"
                        self.advance()
                        if self.current_char is None or self.current_char.isspace() or self.current_char in '(!':
                            self.tokens.append(Token("BACK", "BACK", line, col))
                            return
                        else:
                            err_char = self.current_char if self.current_char else "EOF"
                            self.errors.append(
                                Token("ERROR", char + err_char, line, col,
                                      f"Invalid delimiter '{err_char}' after keyword BACK. Valid delimiters are: space, newline, '(', '!'")
                            )
                            return
            elif self.current_char == 'O':  # BOOL
                char = "BO"
                self.advance()
                if self.current_char == 'O':
                    char = "BOO"
                    self.advance()
                    if self.current_char == 'L':
                        char = "BOOL"
                        self.advance()
                        if self.current_char is None or self.current_char.isspace():
                            self.tokens.append(Token("BOOL", "BOOL", line, col))
                            return
                        else:
                            err_char = self.current_char if self.current_char else "EOF"
                            self.errors.append(
                                Token("ERROR", char + err_char, line, col,
                                      f"Invalid delimiter '{err_char}' after keyword BOOL. Valid delimiters are: space, newline.")
                            )
                            return

        # --- Branch C WORDS ---
        elif self.current_char == 'C':
            char = "C"
            self.advance()
            if self.current_char == 'H':  # CHART
                char = "CH"
                self.advance()
                if self.current_char == 'A':
                    char = "CHA"
                    self.advance()
                    if self.current_char == 'R':
                        char = "CHAR"
                        self.advance()
                        if self.current_char == 'T':
                            char = "CHART"
                            self.advance()
                            if self.current_char is None or self.current_char.isspace() or self.current_char in '(':
                                self.tokens.append(Token("CHART", "CHART", line, col))
                                return
                            else:
                                err_char = self.current_char if self.current_char else "EOF"
                                self.errors.append(
                                    Token("ERROR", char + err_char, line, col,
                                          f"Invalid delimiter '{err_char}' after keyword CHART. Valid delimiters are: space, newline, '('")
                                )
                                return
            elif self.current_char == 'O':  # COIN or COURSE
                char = "CO"
                self.advance()
                if self.current_char == 'I':  # COIN
                    char = "COI"
                    self.advance()
                    if self.current_char == 'N':
                        char = "COIN"
                        self.advance()
                        if self.current_char is None or self.current_char.isspace():
                            self.tokens.append(Token("COIN", "COIN", line, col))
                            return
                        else:
                            err_char = self.current_char if self.current_char else "EOF"
                            self.errors.append(
                                Token("ERROR", char + err_char, line, col,
                                      f"Invalid delimiter '{err_char}' after keyword COIN. Valid delimiters are: space, newline.")
                            )
                            return
                elif self.current_char == 'U':  # COURSE
                    char = "COU"
                    self.advance()
                    if self.current_char == 'R':
                        char = "COUR"
                        self.advance()
                        if self.current_char == 'S':
                            char = "COURS"
                            self.advance()
                            if self.current_char == 'E':
                                char = "COURSE"
                                self.advance()
                                if self.current_char is None or self.current_char.isspace() or self.current_char == ':':
                                    self.tokens.append(Token("COURSE", "COURSE", line, col))
                                    return
                                else:
                                    err_char = self.current_char if self.current_char else "EOF"
                                    self.errors.append(
                                        Token("ERROR", char + err_char, line, col,
                                              f"Invalid delimiter '{err_char}' after keyword COURSE. Valid delimiters are: space, newline, ':'")
                                    )
                                    return

        # --- Branch D WORDS ---
        elif self.current_char == 'D':
            char = "D"
            self.advance()
            if self.current_char == 'I':  # DIME
                char = "DI"
                self.advance()
                if self.current_char == 'M':
                    char = "DIM"
                    self.advance()
                    if self.current_char == 'E':
                        char = "DIME"
                        self.advance()
                        if self.current_char is None or self.current_char.isspace():
                            self.tokens.append(Token("DIME", "DIME", line, col))
                            return
                        else:
                            err_char = self.current_char if self.current_char else "EOF"
                            self.errors.append(
                                Token("ERROR", char + err_char, line, col,
                                      f"Invalid delimiter '{err_char}' after keyword DIME. Valid delimiters are: space, newline.")
                            )
                            return
            elif self.current_char == 'R':  # DROP or DROPLOOK
                char = "DR"
                self.advance()
                if self.current_char == 'O':
                    char = "DRO"
                    self.advance()
                    if self.current_char == 'P':
                        char = "DROP"
                        self.advance()

                        # Check for DROPLOOK first
                        if self.current_char == 'L':  # DROPLOOK
                            char = "DROPL"
                            self.advance()
                            if self.current_char == 'O':
                                char = "DROPLO"
                                self.advance()
                                if self.current_char == 'O':
                                    char = "DROPLOO"
                                    self.advance()
                                    if self.current_char == 'K':
                                        char = "DROPLOOK"
                                        self.advance()
                                        if self.current_char is None or self.current_char.isspace() or self.current_char in '(':
                                            self.tokens.append(Token("DROPLOOK", "DROPLOOK", line, col))
                                            return
                                        else:
                                            err_char = self.current_char if self.current_char else "EOF"
                                            self.errors.append(
                                                Token("ERROR", char + err_char, line, col,
                                                      f"Invalid delimiter '{err_char}' after keyword DROPLOOK. Valid delimiters are: space, newline, '('")
                                            )
                                            return

                        # If not DROPLOOK, check for DROP
                        elif self.current_char is None or self.current_char.isspace() or self.current_char in '[':
                            self.tokens.append(Token("DROP", "DROP", line, col))
                            return
                        else:
                            # Neither DROP nor DROPLOOK had valid delimiters
                            err_char = self.current_char if self.current_char else "EOF"
                            self.errors.append(
                                Token("ERROR", char + err_char, line, col,
                                      f"Invalid delimiter '{err_char}' after keyword DROP. Valid delimiters are: space, newline, '[', or 'L' (for DROPLOOK).")
                            )
                            return


        # --- Branch E WORDS ---
        elif self.current_char == 'E':
            char = "E"
            self.advance()
            if self.current_char == 'C':  # ECHO
                char = "EC"
                self.advance()
                if self.current_char == 'H':
                    char = "ECH"
                    self.advance()
                    if self.current_char == 'O':
                        char = "ECHO"
                        self.advance()
                        if self.current_char is None or self.current_char.isspace() or self.current_char in '(':
                            self.tokens.append(Token("ECHO", "ECHO", line, col))
                            return
                        else:
                            err_char = self.current_char if self.current_char else "EOF"
                            self.errors.append(
                                Token("ERROR", char + err_char, line, col,
                                      f"Invalid delimiter '{err_char}' after keyword ECHO. Valid delimiters are: space, newline, '('")
                            )
                            return

        # --- Branch H WORDS ---
        elif self.current_char == 'H':
            char = "H"
            self.advance()
            if self.current_char == 'A':  # HAUL
                char = "HA"
                self.advance()
                if self.current_char == 'U':
                    char = "HAU"
                    self.advance()
                    if self.current_char == 'L':
                        char = "HAUL"
                        self.advance()
                        if self.current_char is None or self.current_char.isspace() or self.current_char in '[':
                            self.tokens.append(Token("HAUL", "HAUL", line, col))
                            return
                        else:
                            err_char = self.current_char if self.current_char else "EOF"
                            self.errors.append(
                                Token("ERROR", char + err_char, line, col,
                                      f"Invalid delimiter '{err_char}' after keyword HAUL. Valid delimiters are: space, newline, '['")
                            )
                            return
            elif self.current_char == 'E':  # HEAVE
                char = "HE"
                self.advance()
                if self.current_char == 'A':
                    char = "HEA"
                    self.advance()
                    if self.current_char == 'V':
                        char = "HEAV"
                        self.advance()
                        if self.current_char == 'E':
                            char = "HEAVE"
                            self.advance()
                            if self.current_char is None or self.current_char.isspace() or self.current_char in '(':
                                self.tokens.append(Token("HEAVE", "HEAVE", line, col))
                                return
                            else:
                                err_char = self.current_char if self.current_char else "EOF"
                                self.errors.append(
                                    Token("ERROR", char + err_char, line, col,
                                          f"Invalid delimiter '{err_char}' after keyword HEAVE. Valid delimiters are: space, newline, '('")
                                )
                                return
            elif self.current_char == 'O':  # HOIST
                char = "HO"
                self.advance()
                if self.current_char == 'I':
                    char = "HOI"
                    self.advance()
                    if self.current_char == 'S':
                        char = "HOIS"
                        self.advance()
                        if self.current_char == 'T':
                            char = "HOIST"
                            self.advance()
                            if self.current_char is None or self.current_char.isspace() or self.current_char in '(':
                                self.tokens.append(Token("HOIST", "HOIST", line, col))
                                return
                            else:
                                err_char = self.current_char if self.current_char else "EOF"
                                self.errors.append(
                                    Token("ERROR", char + err_char, line, col,
                                          f"Invalid delimiter '{err_char}' after keyword HOIST. Valid delimiters are: space, newline, '('")
                                )
                                return

        # --- Branch L WORDS ---
        elif self.current_char == 'L':
            char = "L"
            self.advance()
            if self.current_char == 'A':  # LAND
                char = "LA"
                self.advance()
                if self.current_char == 'N':
                    char = "LAN"
                    self.advance()
                    if self.current_char == 'D':
                        char = "LAND"
                        self.advance()
                        if self.current_char is None or self.current_char.isspace() or self.current_char in '!':
                            self.tokens.append(Token("LAND", "LAND", line, col))
                            return
                        else:
                            err_char = self.current_char if self.current_char else "EOF"
                            self.errors.append(
                                Token("ERROR", char + err_char, line, col,
                                      f"Invalid delimiter '{err_char}' after keyword LAND. Valid delimiters are: space, newline, '!'")
                            )
                            return
            elif self.current_char == 'O':  # LOCKE or LOOK
                char = "LO"
                self.advance()
                if self.current_char == 'C':  # LOCKE
                    char = "LOC"
                    self.advance()
                    if self.current_char == 'K':
                        char = "LOCK"
                        self.advance()
                        if self.current_char == 'E':
                            char = "LOCKE"
                            self.advance()
                            if self.current_char is None or self.current_char.isspace():
                                self.tokens.append(Token("LOCKE", "LOCKE", line, col))
                                return
                            else:
                                err_char = self.current_char if self.current_char else "EOF"
                                self.errors.append(
                                    Token("ERROR", char + err_char, line, col,
                                          f"Invalid delimiter '{err_char}' after keyword LOCKE. Valid delimiters are: space, newline.")
                                )
                                return
                elif self.current_char == 'O':  # LOOK
                    char = "LOO"
                    self.advance()
                    if self.current_char == 'K':
                        char = "LOOK"
                        self.advance()
                        if self.current_char is None or self.current_char.isspace() or self.current_char in '(':
                            self.tokens.append(Token("LOOK", "LOOK", line, col))
                        else:
                            err_char = self.current_char if self.current_char else "EOF"
                            self.errors.append(
                                Token("ERROR", char + err_char, line, col,
                                      f"Invalid delimiter '{err_char}' after keyword LOOK. Valid delimiters are: space, newline, '('")
                            )
                        return


        # --- Branch M WORDS ---
        elif self.current_char == 'M':
            char = "M"
            self.advance()
            if self.current_char == 'A':  # MAST
                char = "MA"
                self.advance()
                if self.current_char == 'S':
                    char = "MAS"
                    self.advance()
                    if self.current_char == 'T':
                        char = "MAST"
                        self.advance()
                        if self.current_char is None or self.current_char.isspace():
                            self.tokens.append(Token("MAST", "MAST", line, col))
                            return
                        else:
                            err_char = self.current_char if self.current_char else "EOF"
                            self.errors.append(
                                Token("ERROR", char + err_char, line, col,
                                      f"Invalid delimiter '{err_char}' after keyword MAST. Valid delimiters are: space, newline.")
                            )
                            return

        # --- Branch N WORDS ---
        elif self.current_char == 'N':
            char = "N"
            self.advance()
            if self.current_char == 'A':  # NAY
                char = "NA"
                self.advance()
                if self.current_char == 'Y':
                    char = "NAY"
                    self.advance()
                    if self.current_char is None or self.current_char.isspace() or self.current_char in "&|!)":
                        self.tokens.append(Token("NAY", "NAY", line, col))
                        return
                    else:
                        err_char = self.current_char if self.current_char else "EOF"
                        self.errors.append(
                            Token("ERROR", char + err_char, line, col,
                                  f"Invalid delimiter '{err_char}' after keyword NAY. Valid delimiters are: space, newline, '&', '|', ')', '!'")
                        )
                        return

        # --- Branch P WORDS ---
        elif self.current_char == 'P':
            char = "P"
            self.advance()
            if self.current_char == 'A':  # PARCH
                char = "PA"
                self.advance()
                if self.current_char == 'R':
                    char = "PAR"
                    self.advance()
                    if self.current_char == 'C':
                        char = "PARC"
                        self.advance()
                        if self.current_char == 'H':
                            char = "PARCH"
                            self.advance()
                            if self.current_char is None or self.current_char.isspace():
                                self.tokens.append(Token("PARCH", "PARCH", line, col))
                                return
                            else:
                                err_char = self.current_char if self.current_char else "EOF"
                                self.errors.append(
                                    Token("ERROR", char + err_char, line, col,
                                          f"Invalid delimiter '{err_char}' after keyword PARCH. Valid delimiters are: space, newline.")
                                )
                                return

        # --- Branch S WORDS ---
        elif self.current_char == 'S':
            char = "S"
            self.advance()
            if self.current_char == 'A':  # SAIL
                char = "SA"
                self.advance()
                if self.current_char == 'I':
                    char = "SAI"
                    self.advance()
                    if self.current_char == 'L':
                        char = "SAIL"
                        self.advance()
                        if self.current_char is None or self.current_char.isspace() or self.current_char in '!':
                            self.tokens.append(Token("SAIL", "SAIL", line, col))
                            return
                        else:
                            err_char = self.current_char if self.current_char else "EOF"
                            self.errors.append(
                                Token("ERROR", char + err_char, line, col,
                                      f"Invalid delimiter '{err_char}' after keyword SAIL. Valid delimiters are: space, newline, '!'")
                            )
                            return
            elif self.current_char == 'C':  # SCROLL
                char = "SC"
                self.advance()
                if self.current_char == 'R':
                    char = "SCR"
                    self.advance()
                    if self.current_char == 'O':
                        char = "SCRO"
                        self.advance()
                        if self.current_char == 'L':
                            char = "SCROL"
                            self.advance()
                            if self.current_char == 'L':
                                char = "SCROLL"
                                self.advance()
                                if self.current_char is None or self.current_char.isspace():
                                    self.tokens.append(Token("SCROLL", "SCROLL", line, col))
                                    return
                                else:
                                    err_char = self.current_char if self.current_char else "EOF"
                                    self.errors.append(
                                        Token("ERROR", char + err_char, line, col,
                                              f"Invalid delimiter '{err_char}' after keyword SCROLL. Valid delimiters are: space, newline.")
                                    )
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

        # --- MODIFIED: specific error ---
        if result.isupper():
             error_msg = f"Invalid keyword '{result}'. Check spelling or delimiters."
        else:
             error_msg = f"Invalid identifier or keyword '{result}'. Identifiers must start with a lowercase letter."

        self.errors.append(
            Token(
                "ERROR",
                result,
                line,
                col,
                error_msg,
            )
        )

    # SCROLL LITERALS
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
                Token("ERROR", f'"{result}', line, col, "Unterminated SCROLL literal. Expected '\"'.")
            )
            return

        # Consume the closing "
        self.advance()
        # Check for valid delimiter
        self._add_or_error("SCROLL-lit", f'"{result}"', line, col, "scr_delim")
        return

    def _make_parch_literal(self):
        """Handles PARCH literals (DFA pg 84)."""
        line, col = self.line, self.col
        self.advance()  # consume the opening '

        if self.current_char is None:
            self.errors.append(
                Token("ERROR", "'", line, col, "Empty or unterminated PARCH literal. Must be 'c'.")
            )
            return

        char = self.current_char
        self.advance()  # consume the char

        if self.current_char != "'":
            # We found an error. Consume until the closing ' or whitespace
            error_lexeme = f"'{char}"
            while (
                self.current_char is not None
                and self.current_char != "'"
                and not self.current_char.isspace()
            ):
                error_lexeme += self.current_char
                self.advance()

            error_msg = ""
            if self.current_char == "'":
                # Found 'abc'
                error_lexeme += "'"
                self.advance()  # Consume the closing quote
                error_msg = "PARCH literal must be exactly one character long."
            else:
                # Found 'abc or 'abc<space>
                error_msg = "Unclosed PARCH literal. Must be one character followed by '."

            self.errors.append(
                Token(
                    "ERROR",
                    error_lexeme,
                    line,
                    col,
                    error_msg,
                )
            )
            return

        # Consume the closing '
        self.advance()
        # Check for valid delimiter
        self._add_or_error("PARCH-lit", f"'{char}'", line, col, "parch_delim")
        return

    def _make_symbol(self):
        """Handles all symbols (DFAs pg 76-78)."""
        char = self.current_char
        line, col = self.line, self.col
        self.advance()  # Consume the first character

        # This is where all the DFAs are implemented
        # We use our helper _add_or_error(type, value, line, col, delim_set_name)

        if char == "+":
            if self.current_char == "#":  # Unary +#
                self.advance()
                self._add_or_error("+#", "+#", line, col, "unary_hash_delim")
            elif self.current_char == "=":  # +=
                self.advance()
                self._add_or_error("+=", "+=", line, col, "assign_delim")
            else:  # +
                self._add_or_error("+", "+", line, col, "gen_op_delim")
            return

        elif char == "-":
            # NOTE: Negative numbers are handled in tokenize()
            if self.current_char == "#":  # Unary -#
                self.advance()
                self._add_or_error("-#", "-#", line, col, "unary_hash_delim")
            elif self.current_char == "=":  # -=
                self.advance()
                self._add_or_error("-=", "-=", line, col, "assign_delim")
            else:  # -
                self._add_or_error("-", "-", line, col, "gen_op_delim")
            return

        elif char == "!":
            if self.current_char == "!":  # Terminator !!
                self.advance()
                self._add_or_error("!!", "!!", line, col, "default") # No delim specified, use default
            elif self.current_char == "=":  # !=
                self.advance()
                self._add_or_error("!=", "!=", line, col, "log_op_delim")
            elif self.current_char == "#":  # Logical !#
                self.advance()
                self._add_or_error("!#", "!#", line, col, "unary_hash_delim")
            else:  # !
                self._add_or_error("!", "!", line, col, "not_delim")
            return

        elif char == "=":
            if self.current_char == "=":  # ==
                self.advance()
                self._add_or_error("==", "==", line, col, "log_op_delim")
            else:  # =
                self.errors.append(
                    Token("ERROR", "=", line, col, f"Invalid character '='. Did you mean '==' or just ' '?")
                )
            return

        # Single-char grouping symbols
        elif char == "(":  #
            self._add_or_error("(", "(", line, col, "openp_delim")
            return
        elif char == ")":  #
            self._add_or_error(")", ")", line, col, "closep_delim")
            return
        elif char == "[":  #
            self._add_or_error("[", "[", line, col, "opensb_delim")
            return
        elif char == "]":  #
            self._add_or_error("]", "]", line, col, "closesb_delim")
            return
        elif char == "{":  #
            self._add_or_error("{", "{", line, col, "opencb_delim")
            return
        elif char == "}":  #
            self._add_or_error("}", "}", line, col, "closecb_delim")
            return

        # Other single-char symbols
        elif char == ",":
            self._add_or_error(",", ",", line, col, "default") # No delim specified, use default
            return
        elif char == "@":  #
            self._add_or_error("@", "@", line, col, "at_delim")
            return
        elif char == ":":  #
            self._add_or_error(":", ":", line, col, "colon_delim")
            return

        # Other arith/log operators
        elif char == "*":
            if self.current_char == "=":  # *=
                self.advance()
                self._add_or_error("*=", "*=", line, col, "assign_delim")
            else:  # *
                self._add_or_error("*", "*", line, col, "gen_op_delim")
            return

        elif char == "/":
            if self.current_char == "=":  # /=
                self.advance()
                self._add_or_error("/=", "/=", line, col, "assign_delim")
            else:  # /
                self._add_or_error("/", "/", line, col, "gen_op_delim")
            return

        elif char == "%":
            if self.current_char == "=":  # %=
                self.advance()
                self._add_or_error("%=", "%=", line, col, "assign_delim")
            else:  # %
                self._add_or_error("%", "%", line, col, "gen_op_delim")
            return

        elif char == "^":  # No ^_op_delim in PDF, using gen_op_anim
            if self.current_char == "=":
                self.advance()
                self._add_or_error("^=", "^=", line, col, "assign_delim")
            else:
                self.errors.append(
                    Token("ERROR", "^", line, col, f"Invalid character '^'. Did you mean '^='?")
                )
            return

        elif char == "&":
            if self.current_char == "&":  # &&
                self.advance()
                self._add_or_error("&&", "&&", line, col, "log_op_delim")
            else:  # &
                self.errors.append(
                    Token("ERROR", "&", line, col, f"Invalid character '&'. Did you mean '&&'?")
                )
            return

        elif char == "|":
            if self.current_char == "|":  # ||
                self.advance()
                self._add_or_error("||", "||", line, col, "log_op_delim")
            else: # Single '|' is not a token in the PDF
                self.errors.append(
                    Token("ERROR", char, line, col, f"Invalid character '{char}'. Did you mean '||'?")
                )
            return

        elif char == "<":
            if self.current_char == "=":  # <=
                self.advance()
                self._add_or_error("<=", "<=", line, col, "gen_op_delim")
            else:  # <
                self._add_or_error("<", "<", line, col, "gen_op_delim")
            return

        elif char == ">":
            if self.current_char == "=":  # >=
                self.advance()
                self._add_or_error(">=", ">=", line, col, "gen_op_delim")
            else:  # >
                self._add_or_error(">", ">", line, col, "gen_op_delim")
            return

        #Checks for invalid COIN/DIME literals starting with '.' e.g .13939001
        elif char == ".":
            # This is not a symbol in the PDF, so your error is correct.
            if self.current_char is not None and self.current_char.isdigit():
                invalid_lexeme = "."
                while self.current_char is not None and self.current_char.isdigit():
                        invalid_lexeme += self.current_char
                        self.advance()
                self.errors.append(
                    Token(
                        "ERROR",
                        invalid_lexeme,
                        line,
                        col,
                        "Invalid COIN/DIME literal: Cannot start with '.'"
                    )
                )
                return
            else:
                # A lone '.' is not in the reserved symbols
                self.errors.append(
                    Token("ERROR", char, line, col, f"Invalid character '{char}'.")
                )
            return

        # If we get here, it's a symbol we haven't implemented
        self.errors.append(
            Token("ERROR", char, line, col, f"Unrecognized character '{char}'.")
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
                # ignore other whitespace like \r by just advancing
                self.advance()
                continue  # Go back to start of while loop

            # Skip comments
            if char == "~":
                if self.skip_comment():
                    continue  # Go back to start of while loop
                else:
                    # This case means we just have a '~' by itself,,, which is an invalid character.
                    self.errors.append(
                        Token("ERROR", char, line, col, f"Invalid character '{char}'. Comments must be '~\n' (single-line) or '~( ... )~' (multi-line).")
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
                    Token("ERROR", char, line, col, f"Unexpected lexer error: {e}")
                )
                self.advance()  # Ensure we don't loop forever

        # End of File
        return self.tokens, self.errors