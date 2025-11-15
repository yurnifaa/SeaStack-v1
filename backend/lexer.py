import sys
import html 

# --- Token Class ---
class Token:
    """
    Represents a single token with its type, value, line, and column.
    The error_msg can be a multi-line string.
    """

    def __init__(self, type, value, line, col, error_msg=None):
        self.type = type
        self.value = value
        self.line = line
        self.col = col
        self.error_msg = error_msg  

    def __repr__(self):
        if self.error_msg:
             return f"Token({self.type}, '{self.value}', L{self.line}:C{self.col}, Error: {self.error_msg.splitlines()[0]})"
        return f"Token({self.type}, '{self.value}', L{self.line}:C{self.col})"


# --- Lexer Class ---
class Lexer:

    RESERVED_WORDS = {
        "ABYSS", "ADRIFT", "AHOY", "ASK", "AYE", "BACK", "BOOL",
        "CHART", "COIN", "COURSE", "DIME", "DROP", "DROPLOOK",
        "ECHO", "HAUL", "HEAVE", "HOIST", "LAND", "LOCKE",
        "LOOK", "MAST", "NAY", "PARCH", "SAIL", "SCROLL"
    }
    
    def __init__(self, text):
        self.text = text
        self.lines = text.splitlines() 
        self.pos = 0
        self.line = 1
        self.col = 1
        self.current_char = self.text[self.pos] if self.pos < len(self.text) else None
        
        # Symbol Table 
        self.identifier_table = {word: word for word in self.RESERVED_WORDS}
        
        self.tokens = []
        self.errors = []
        
        # DIGITS
        self.isDigit = "0123456789"
        # UPLET
        self.isUplet = "ABCDEHLMNPS"

    # --- CONTROL ---
    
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

    def save(self):
        """Saves the current lexer state for backtracking."""
        return (self.pos, self.line, self.col, self.current_char)

    def restore(self, state):
        """Restores the lexer state from a saved point."""
        self.pos, self.line, self.col, self.current_char = state

    # --- Error Formatting ---

    def _format_error(self, line, col, general_msg, specific_msg):
       
        line_content = ""
        # Adjust line index for error reporting
        error_line_index = line - 1
        
        if error_line_index < len(self.lines):
          
            line_content = self.lines[error_line_index]
            
            line_content = line_content.replace('\t', '    ')

        
        error_col_index = col - 1

        pointer = " " * error_col_index + "^"
        
        return (
            f"{general_msg}: {specific_msg}\n"
            f"  {line} | {line_content}\n"
            f"  {' ' * len(str(line))} | {pointer}"
        )

    # --- Delimiters ---

    def _is_valid_delimiter(self, delim_set_name):

        char = self.current_char

        # Universal delimiters: whitespace
        if char is None or char.isspace():
            return True

        # Alphanumeric = {lowlet, digit}
        is_alphanumeric = char.islower() or char.isdigit() or char == '_' # underscore is alphanumeric for identifiers
        is_lowlet = char.islower()

        # gen_op: {+, -, *, /,%, ^, <, >, =, !, &, |}
        gen_op_chars = "+-*/%^<>=!&|"

        # Delimiter sets
        if delim_set_name == "id_delim":  # {whitespace, gen_op, (, ), {, ],,}
            return char in gen_op_chars or char in "(){}[],"

        if delim_set_name == "digit_delim":  # {whitespace, gen_op, ), }, ], :,,}
            return char in gen_op_chars or char in ")}]:,"

        if delim_set_name == "gen_op_delim":  # {whitespace, alphanumeric, -, (}
            return is_alphanumeric or char in "-("
        
        if delim_set_name == "concat_delim":  # {whitespace, lowlet, ", (}
            return is_lowlet or char == '"('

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

        if delim_set_name == "closep_delim":  # {whitespace, gen_op, ), [, !, &}
            return char in gen_op_chars or char in ")[!"

        if delim_set_name == "opensb_delim":  # {whitespace, newline, alphanumeric, uplet,,"", [}
            return is_alphanumeric or char in self.isUplet or char in '""['

        if delim_set_name == "closesb_delim":  # {whitespace, newline, uplet, ], !,,}
            return char in self.isUplet or char in "]!,"

        if delim_set_name == "at_delim":  # @ (page 9)
            return is_lowlet

        if delim_set_name == "colon_delim":  # : (page 9)
            return char in self.isUplet  # isUplet is 'ABCDEHLMNPS'

        # Fallback for delims not explicitly defined (like '!!' or ',')
        if delim_set_name == "default":
            return True

        # If no set matches, fail safely
        return False

    def _add_or_error(self, token_type, token_value, start_line, start_col, delim_set_name):
        """Adds token if delimiter is valid, otherwise adds a formatted error."""
        if self._is_valid_delimiter(delim_set_name):
            self.tokens.append(Token(token_type, token_value, start_line, start_col))
            return True
        else:
            char = self.current_char if self.current_char else "EOF"
            
            general = "Invalid Delimiter"
            specific = f"Invalid character '{char}' following {token_type}."

            # --- Add specific error details ---
            if delim_set_name == "digit_delim":
                specific = f"Encountered '{char}'. Expected space, newline, or an operator (e.g., +, -, ), ], }})."
            elif delim_set_name == "id_delim":
                specific = f"Encountered '{char}'. Expected space, newline, or an operator (e.g., +, -, (, ], }})."
            elif delim_set_name == "at_delim":
                specific = f"Encountered '{char}'. '@' must be followed by a lowercase letter."
            elif delim_set_name == "colon_delim":
                specific = f"Encountered '{char}'. ':' must be followed by space, newline, or an uppercase letter."
            elif delim_set_name == "unary_hash_delim":
                 specific = f"Encountered '{char}'. Unary operator '{token_value}' must be followed by an alphanumeric character."

            self.errors.append(
                Token(
                    "ERROR",
                    token_value, # The value that was *supposed* to be a token
                    start_line, 
                    start_col,
                    self._format_error(self.line, self.col, general, specific) # Error is at the current position
                )
            )
            return False

    # --- Token Handlers ---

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
                    "ERROR", 
                    comment_text, 
                    line, col, 
                    self._format_error(self.line, self.col, "Unterminated Comment", "Multi-line comment is missing closing ')~'.")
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
        """
        Handles COIN and DIME literals (DFA pg 70, 73).
        This function now ONLY handles POSITIVE numbers.
        The '-' sign is handled by _make_symbol.
        """
        line, col = self.line, self.col
        int_part = ""
        dec_part = ""
        has_decimal = False
        full_lexeme = "" 
        
        # --- 1. Integer Part (States 227-258) ---
        int_start_col = self.col 
        while self.current_char is not None and self.current_char.isdigit():
            int_part += self.current_char
            self.advance()
        
        full_lexeme += int_part

        # --- 2. Decimal Part (State 260) ---
        if self.current_char == ".":
            has_decimal = True
            full_lexeme += "."
            self.advance() # Consume '.'
            
            # Must have a decimal part if '.' is present
            if self.current_char is None or not self.current_char.isdigit():
                self.errors.append(Token("ERROR", full_lexeme, line, col,
                    self._format_error(self.line, self.col, "Invalid DIME", "Missing digits after decimal point.")
                ))
                return
            
            while self.current_char is not None and self.current_char.isdigit():
                dec_part += self.current_char
                self.advance()
            
            full_lexeme += dec_part
                
        # --- 3. Validation and Formatting ---
        
        # Leading zeroes are allowed but ignored
        stripped_int = int_part.lstrip("0")
        
        # Check Integer Length 
        if len(stripped_int) > 16:
            # Find column of the 17th *significant* digit
            error_col = int_start_col + (len(int_part) - len(stripped_int))
            self.errors.append(Token("ERROR", full_lexeme, line, col,
                self._format_error(line, error_col, "Invalid Number", f"Integer part has {len(stripped_int)} significant digits, which exceeds the 16-digit limit.")
            ))
            return

        if has_decimal:
            # "trailing zeroes... must only be ignored IF they exceed the 8 digit limit"
            
            final_dec_part = dec_part
            
            if len(dec_part) > 8:
                valid_dec_part = dec_part[:8]
                extra_dec_part = dec_part[8:]
                
                # Check if all extra digits are '0'
                if all(c == '0' for c in extra_dec_part):

                    final_dec_part = valid_dec_part
                else:
                    error_col = col + len(int_part) + 1 + 8 
                    self.errors.append(Token("ERROR", full_lexeme, line, col,
                        self._format_error(line, error_col, "Invalid DIME", f"Decimal part exceeds 8-digit limit.")
                    ))
                    return
            
            # Format Value
            formatted_int = stripped_int or "0" # "00" becomes "0"
            
            # Final Decimal Part
            if final_dec_part == "":
                final_dec_part = "0" 
                
            final_val = f"{formatted_int}.{final_dec_part}"
            self._add_or_error("DIME-lit", final_val, line, col, "digit_delim")
        else:
            # COIN
            formatted_int = stripped_int or "0" # "000" becomes "0"
            final_val = f"{formatted_int}"
            self._add_or_error("COIN-lit", final_val, line, col, "digit_delim")
        return

    def _make_identifier(self):
        """Handles identifiers (DFA pg 69-70)."""
        line, col = self.line, self.col
        result = ""

        # This function is now only called if current_char is 'a'-'z'
        if not self.current_char.islower():
            return # Should be unreachable

        result += self.current_char
        self.advance()

        # Identifier loop (States 189, 191, ...)
        while self.current_char is not None and (
            self.current_char.islower()
            or self.current_char.isdigit()
            or self.current_char == "_"
        ):
            # Check length (max 20 chars) *before* adding
            if len(result) >= 20:
                # Consume the rest of the invalid identifier
                while self.current_char is not None and (
                    self.current_char.islower() or self.current_char.isdigit() or self.current_char == "_"
                ):
                    result += self.current_char
                    self.advance()
                
                self.errors.append(
                    Token(
                        "ERROR",
                        result,
                        line,
                        col,
                        self._format_error(line, col + 20, "Invalid Identifier", "Exceeds 20-character limit.")
                    )
                )
                return

            result += self.current_char
            self.advance()

        # We have a valid identifier. Check our Symbol Table.
        if result not in self.identifier_table:
            # New identifier, add it to the table
            self.identifier_table[result] = f"id{len(self.identifier_table) - len(self.RESERVED_WORDS) + 1}"

        token_type = "id" # The token *type* is 'id'
        
        # Check delimiter
        self._add_or_error(token_type, result, line, col, "id_delim")
        return

    def _make_keyword(self):
        """Handles all keywords by following the DFA Trie (pg 63-65)."""
        state = self.save()
        line, col = self.line, self.col
        char_build = "" # Helper to build error message

        # --- Branch A WORDS ---
        if self.current_char == 'A':
            char_build = "A"
            self.advance()
            if self.current_char == 'B':  # ABYSS
                char_build = "AB"
                self.advance()
                if self.current_char == 'Y':
                    char_build = "ABY"
                    self.advance()
                    if self.current_char == 'S':
                        char_build = "ABYS"
                        self.advance()
                        if self.current_char == 'S':
                            char_build = "ABYSS"
                            self.advance()
                            # Delimiter: whitespace 
                            if self.current_char is None or self.current_char.isspace():
                                self.tokens.append(Token("ABYSS", "ABYSS", line, col))
                                return
                            else:
                                err_char = self.current_char if self.current_char else "EOF"
                                self.errors.append(
                                    Token("ERROR", char_build, line, col,
                                          self._format_error(self.line, self.col, "Invalid Delimiter", f"Expected whitespace after 'ABYSS', but got '{err_char}'.")
                                    )
                                )
                                return
            elif self.current_char == 'D':  # ADRIFT
                char_build = "AD"
                self.advance()
                if self.current_char == 'R':
                    char_build = "ADR"
                    self.advance()
                    if self.current_char == 'I':
                        char_build = "ADRI"
                        self.advance()
                        if self.current_char == 'F':
                            char_build = "ADRIF"
                            self.advance()
                            if self.current_char == 'T':
                                char_build = "ADRIFT"
                                self.advance()
                                # Delimiter: whitespace, ':' (TD pg 63, state 12)
                                if self.current_char is None or self.current_char.isspace() or self.current_char == ':':
                                    self.tokens.append(Token("ADRIFT", "ADRIFT", line, col))
                                    return
                                else:
                                    err_char = self.current_char if self.current_char else "EOF"
                                    self.errors.append(
                                        Token("ERROR", char_build, line, col,
                                              self._format_error(self.line, self.col, "Invalid Delimiter", f"Expected whitespace or ':' after 'ADRIFT', but got '{err_char}'.")
                                        )
                                    )
                                    return
            elif self.current_char == 'H':  # AHOY
                char_build = "AH"
                self.advance()
                if self.current_char == 'O':
                    char_build = "AHO"
                    self.advance()
                    if self.current_char == 'Y':
                        char_build = "AHOY"
                        self.advance()
                        # Delimiter: '(', whitespace (TD pg 63, state 16)
                        if self.current_char is None or self.current_char.isspace() or self.current_char == '(':
                            self.tokens.append(Token("AHOY", "AHOY", line, col))
                            return
                        else:
                            err_char = self.current_char if self.current_char else "EOF"
                            self.errors.append(
                                Token("ERROR", char_build, line, col,
                                      self._format_error(self.line, self.col, "Invalid Delimiter", f"Expected whitespace or '(' after 'AHOY', but got '{err_char}'.")
                                )
                            )
                            return
            elif self.current_char == 'S':  # ASK
                char_build = "AS"
                self.advance()
                if self.current_char == 'K':
                    char_build = "ASK"
                    self.advance()
                    # Delimiter: '(', whitespace (TD pg 63, state 19)
                    if self.current_char is None or self.current_char.isspace() or self.current_char == '(':
                        self.tokens.append(Token("ASK", "ASK", line, col))
                        return
                    else:
                        err_char = self.current_char if self.current_char else "EOF"
                        self.errors.append(
                                Token("ERROR", char_build, line, col,
                                      self._format_error(self.line, self.col, "Invalid Delimiter", f"Expected whitespace or '(' after 'ASK', but got '{err_char}'.")
                                )
                            )
                        return
            elif self.current_char == 'Y':  # AYE
                char_build = "AY"
                self.advance()
                if self.current_char == 'E':
                    char_build = "AYE"
                    self.advance()
                    # Delimiter: aye_nay_delim (TD pg 63, state 22)
                    if self._is_valid_delimiter("aye_nay_delim"):
                        self.tokens.append(Token("AYE", "AYE", line, col))
                        return
                    else:
                        err_char = self.current_char if self.current_char else "EOF"
                        self.errors.append(
                                Token("ERROR", char_build, line, col,
                                      self._format_error(self.line, self.col, "Invalid Delimiter", f"Expected whitespace, '&', '|', ')', or '!' after 'AYE', but got '{err_char}'.")
                                )
                            )
                        return

        # --- Branch B WORDS ---
        elif self.current_char == 'B':
            char_build = "B"
            self.advance()
            if self.current_char == 'A':  # BACK
                char_build = "BA"
                self.advance()
                if self.current_char == 'C':
                    char_build = "BAC"
                    self.advance()
                    if self.current_char == 'K':
                        char_build = "BACK"
                        self.advance()
                        # Delimiter: whitespace, '(', '!' (TD pg 63, state 27)
                        if self.current_char is None or self.current_char.isspace() or self.current_char in '(!':
                            self.tokens.append(Token("BACK", "BACK", line, col))
                            return
                        else:
                            err_char = self.current_char if self.current_char else "EOF"
                            self.errors.append(
                                Token("ERROR", char_build, line, col,
                                      self._format_error(self.line, self.col, "Invalid Delimiter", f"Expected whitespace, '(', or '!' after 'BACK', but got '{err_char}'.")
                                )
                            )
                            return
            elif self.current_char == 'O':  # BOOL
                char_build = "BO"
                self.advance()
                if self.current_char == 'O':
                    char_build = "BOO"
                    self.advance()
                    if self.current_char == 'L':
                        char_build = "BOOL"
                        self.advance()
                        # Delimiter: whitespace (TD pg 63, state 31)
                        if self.current_char is None or self.current_char.isspace():
                            self.tokens.append(Token("BOOL", "BOOL", line, col))
                            return
                        else:
                            err_char = self.current_char if self.current_char else "EOF"
                            self.errors.append(
                                Token("ERROR", char_build, line, col,
                                      self._format_error(self.line, self.col, "Invalid Delimiter", f"Expected whitespace after 'BOOL', but got '{err_char}'.")
                                )
                            )
                            return

        # --- Branch C WORDS ---
        elif self.current_char == 'C':
            char_build = "C"
            self.advance()
            if self.current_char == 'H':  # CHART
                char_build = "CH"
                self.advance()
                if self.current_char == 'A':
                    char_build = "CHA"
                    self.advance()
                    if self.current_char == 'R':
                        char_build = "CHAR"
                        self.advance()
                        if self.current_char == 'T':
                            char_build = "CHART"
                            self.advance()
                            # Delimiter: '(', whitespace (TD pg 63, state 37)
                            if self.current_char is None or self.current_char.isspace() or self.current_char in '(':
                                self.tokens.append(Token("CHART", "CHART", line, col))
                                return
                            else:
                                err_char = self.current_char if self.current_char else "EOF"
                                self.errors.append(
                                    Token("ERROR", char_build, line, col,
                                          self._format_error(self.line, self.col, "Invalid Delimiter", f"Expected whitespace or '(' after 'CHART', but got '{err_char}'.")
                                    )
                                )
                                return
            elif self.current_char == 'O':  # COIN or COURSE
                char_build = "CO"
                self.advance()
                if self.current_char == 'I':  # COIN
                    char_build = "COI"
                    self.advance()
                    if self.current_char == 'N':
                        char_build = "COIN"
                        self.advance()
                        # Delimiter: whitespace (TD pg 63, state 41)
                        if self.current_char is None or self.current_char.isspace():
                            self.tokens.append(Token("COIN", "COIN", line, col))
                            return
                        else:
                            err_char = self.current_char if self.current_char else "EOF"
                            self.errors.append(
                                Token("ERROR", char_build, line, col,
                                      self._format_error(self.line, self.col, "Invalid Delimiter", f"Expected whitespace after 'COIN', but got '{err_char}'.")
                                )
                            )
                            return
                elif self.current_char == 'U':  # COURSE
                    char_build = "COU"
                    self.advance()
                    if self.current_char == 'R':
                        char_build = "COUR"
                        self.advance()
                        if self.current_char == 'S':
                            char_build = "COURS"
                            self.advance()
                            if self.current_char == 'E':
                                char_build = "COURSE"
                                self.advance()
                                # Delimiter: whitespace, ':' (TD pg 63, state 46)
                                if self.current_char is None or self.current_char.isspace() or self.current_char == ':':
                                    self.tokens.append(Token("COURSE", "COURSE", line, col))
                                    return
                                else:
                                    err_char = self.current_char if self.current_char else "EOF"
                                    self.errors.append(
                                        Token("ERROR", char_build, line, col,
                                              self._format_error(self.line, self.col, "Invalid Delimiter", f"Expected whitespace or ':' after 'COURSE', but got '{err_char}'.")
                                        )
                                    )
                                    return

        # --- Branch D WORDS ---
        elif self.current_char == 'D':
            char_build = "D"
            self.advance()
            if self.current_char == 'I':  # DIME
                char_build = "DI"
                self.advance()
                if self.current_char == 'M':
                    char_build = "DIM"
                    self.advance()
                    if self.current_char == 'E':
                        char_build = "DIME"
                        self.advance()
                        # Delimiter: whitespace (TD pg 64, state 51)
                        if self.current_char is None or self.current_char.isspace():
                            self.tokens.append(Token("DIME", "DIME", line, col))
                            return
                        else:
                            err_char = self.current_char if self.current_char else "EOF"
                            self.errors.append(
                                Token("ERROR", char_build, line, col,
                                      self._format_error(self.line, self.col, "Invalid Delimiter", f"Expected whitespace after 'DIME', but got '{err_char}'.")
                                )
                            )
                            return
            elif self.current_char == 'R':  # DROP or DROPLOOK
                char_build = "DR"
                self.advance()
                if self.current_char == 'O':
                    char_build = "DRO"
                    self.advance()
                    if self.current_char == 'P':
                        char_build = "DROP"
                        self.advance()

                        # Check for DROPLOOK first
                        if self.current_char == 'L':  # DROPLOOK
                            char_build = "DROPL"
                            self.advance()
                            if self.current_char == 'O':
                                char_build = "DROPLO"
                                self.advance()
                                if self.current_char == 'O':
                                    char_build = "DROPLOO"
                                    self.advance()
                                    if self.current_char == 'K':
                                        char_build = "DROPLOOK"
                                        self.advance()
                                        # Delimiter: '(', whitespace (TD pg 64, state 60)
                                        if self.current_char is None or self.current_char.isspace() or self.current_char in '(':
                                            self.tokens.append(Token("DROPLOOK", "DROPLOOK", line, col))
                                            return
                                        else:
                                            err_char = self.current_char if self.current_char else "EOF"
                                            self.errors.append(
                                                Token("ERROR", char_build, line, col,
                                                      self._format_error(self.line, self.col, "Invalid Delimiter", f"Expected whitespace or '(' after 'DROPLOOK', but got '{err_char}'.")
                                                )
                                            )
                                            return
                        
                        # If not DROPLOOK, check for DROP
                        # Delimiter: '[', whitespace (TD pg 64, state 55)
                        elif self.current_char is None or self.current_char.isspace() or self.current_char in '[':
                            self.tokens.append(Token("DROP", "DROP", line, col))
                            return
                        else:
                            # Neither DROP nor DROPLOOK had valid delimiters
                            err_char = self.current_char if self.current_char else "EOF"
                            self.errors.append(
                                Token("ERROR", char_build, line, col,
                                      self._format_error(self.line, self.col, "Invalid Delimiter", f"Expected whitespace, '[', or 'L' (for DROPLOOK), but got '{err_char}'.")
                                )
                            )
                            return

        # --- Branch E WORDS ---
        elif self.current_char == 'E':
            char_build = "E"
            self.advance()
            if self.current_char == 'C':  # ECHO
                char_build = "EC"
                self.advance()
                if self.current_char == 'H':
                    char_build = "ECH"
                    self.advance()
                    if self.current_char == 'O':
                        char_build = "ECHO"
                        self.advance()
                        # Delimiter: '(', whitespace (TD pg 64, state 65)
                        if self.current_char is None or self.current_char.isspace() or self.current_char in '(':
                            self.tokens.append(Token("ECHO", "ECHO", line, col))
                            return
                        else:
                            err_char = self.current_char if self.current_char else "EOF"
                            self.errors.append(
                                Token("ERROR", char_build, line, col,
                                      self._format_error(self.line, self.col, "Invalid Delimiter", f"Expected whitespace or '(' after 'ECHO', but got '{err_char}'.")
                                )
                            )
                            return

        # --- Branch H WORDS ---
        elif self.current_char == 'H':
            char_build = "H"
            self.advance()
            if self.current_char == 'A':  # HAUL
                char_build = "HA"
                self.advance()
                if self.current_char == 'U':
                    char_build = "HAU"
                    self.advance()
                    if self.current_char == 'L':
                        char_build = "HAUL"
                        self.advance()
                        # Delimiter: '[', whitespace (TD pg 64, state 70)
                        if self.current_char is None or self.current_char.isspace() or self.current_char in '[':
                            self.tokens.append(Token("HAUL", "HAUL", line, col))
                            return
                        else:
                            err_char = self.current_char if self.current_char else "EOF"
                            self.errors.append(
                                Token("ERROR", char_build, line, col,
                                      self._format_error(self.line, self.col, "Invalid Delimiter", f"Expected whitespace or '[' after 'HAUL', but got '{err_char}'.")
                                )
                            )
                            return
            elif self.current_char == 'E':  # HEAVE
                char_build = "HE"
                self.advance()
                if self.current_char == 'A':
                    char_build = "HEA"
                    self.advance()
                    if self.current_char == 'V':
                        char_build = "HEAV"
                        self.advance()
                        if self.current_char == 'E':
                            char_build = "HEAVE"
                            self.advance()
                            # Delimiter: '(', whitespace (TD pg 64, state 75)
                            if self.current_char is None or self.current_char.isspace() or self.current_char in '(':
                                self.tokens.append(Token("HEAVE", "HEAVE", line, col))
                                return
                            else:
                                err_char = self.current_char if self.current_char else "EOF"
                                self.errors.append(
                                    Token("ERROR", char_build, line, col,
                                          self._format_error(self.line, self.col, "Invalid Delimiter", f"Expected whitespace or '(' after 'HEAVE', but got '{err_char}'.")
                                    )
                                )
                                return
            elif self.current_char == 'O':  # HOIST
                char_build = "HO"
                self.advance()
                if self.current_char == 'I':
                    char_build = "HOI"
                    self.advance()
                    if self.current_char == 'S':
                        char_build = "HOIS"
                        self.advance()
                        if self.current_char == 'T':
                            char_build = "HOIST"
                            self.advance()
                            # Delimiter: '(', whitespace (TD pg 64, state 80)
                            if self.current_char is None or self.current_char.isspace() or self.current_char in '(':
                                self.tokens.append(Token("HOIST", "HOIST", line, col))
                                return
                            else:
                                err_char = self.current_char if self.current_char else "EOF"
                                self.errors.append(
                                    Token("ERROR", char_build, line, col,
                                          self._format_error(self.line, self.col, "Invalid Delimiter", f"Expected whitespace or '(' after 'HOIST', but got '{err_char}'.")
                                    )
                                )
                                return

        # --- Branch L WORDS ---
        elif self.current_char == 'L':
            char_build = "L"
            self.advance()
            if self.current_char == 'A':  # LAND
                char_build = "LA"
                self.advance()
                if self.current_char == 'N':
                    char_build = "LAN"
                    self.advance()
                    if self.current_char == 'D':
                        char_build = "LAND"
                        self.advance()
                        # Delimiter: '!' (TD pg 64, state 85)
                        if self.current_char == '!':
                            self.tokens.append(Token("LAND", "LAND", line, col))
                            return
                        else:
                            err_char = self.current_char if self.current_char else "EOF"
                            self.errors.append(
                                Token("ERROR", char_build, line, col,
                                      self._format_error(self.line, self.col, "Invalid Delimiter", f"Expected '!' after 'LAND', but got '{err_char}'.")
                                )
                            )
                            return
            elif self.current_char == 'O':  # LOCKE or LOOK
                char_build = "LO"
                self.advance()
                if self.current_char == 'C':  # LOCKE
                    char_build = "LOC"
                    self.advance()
                    if self.current_char == 'K':
                        char_build = "LOCK"
                        self.advance()
                        if self.current_char == 'E':
                            char_build = "LOCKE"
                            self.advance()
                            # Delimiter: whitespace (TD pg 64, state 90)
                            if self.current_char is None or self.current_char.isspace():
                                self.tokens.append(Token("LOCKE", "LOCKE", line, col))
                                return
                            else:
                                err_char = self.current_char if self.current_char else "EOF"
                                self.errors.append(
                                    Token("ERROR", char_build, line, col,
                                          self._format_error(self.line, self.col, "Invalid Delimiter", f"Expected whitespace after 'LOCKE', but got '{err_char}'.")
                                    )
                                )
                                return
                elif self.current_char == 'O':  # LOOK
                    char_build = "LOO"
                    self.advance()
                    if self.current_char == 'K':
                        char_build = "LOOK"
                        self.advance()
                        # Delimiter: '(', whitespace (TD pg 64, state 93)
                        if self.current_char is None or self.current_char.isspace() or self.current_char in '(':
                            self.tokens.append(Token("LOOK", "LOOK", line, col))
                            return
                        else:
                            err_char = self.current_char if self.current_char else "EOF"
                            self.errors.append(
                                Token("ERROR", char_build, line, col,
                                      self._format_error(self.line, self.col, "Invalid Delimiter", f"Expected whitespace or '(' after 'LOOK', but got '{err_char}'.")
                                )
                            )
                            return

        # --- Branch M WORDS ---
        elif self.current_char == 'M':
            char_build = "M"
            self.advance()
            if self.current_char == 'A':  # MAST
                char_build = "MA"
                self.advance()
                if self.current_char == 'S':
                    char_build = "MAS"
                    self.advance()
                    if self.current_char == 'T':
                        char_build = "MAST"
                        self.advance()
                        # Delimiter: whitespace (TD pg 65, state 98)
                        if self.current_char is None or self.current_char.isspace():
                            self.tokens.append(Token("MAST", "MAST", line, col))
                            return
                        else:
                            err_char = self.current_char if self.current_char else "EOF"
                            self.errors.append(
                                Token("ERROR", char_build, line, col,
                                      self._format_error(self.line, self.col, "Invalid Delimiter", f"Expected whitespace after 'MAST', but got '{err_char}'.")
                                )
                            )
                            return

        # --- Branch N WORDS ---
        elif self.current_char == 'N':
            char_build = "N"
            self.advance()
            if self.current_char == 'A':  # NAY
                char_build = "NA"
                self.advance()
                if self.current_char == 'Y':
                    char_build = "NAY"
                    self.advance()
                    # Delimiter: aye_nay_delim (TD pg 65, state 102)
                    if self._is_valid_delimiter("aye_nay_delim"):
                        self.tokens.append(Token("NAY", "NAY", line, col))
                        return
                    else:
                        err_char = self.current_char if self.current_char else "EOF"
                        self.errors.append(
                                Token("ERROR", char_build, line, col,
                                      self._format_error(self.line, self.col, "Invalid Delimiter", f"Expected whitespace, '&', '|', ')', or '!' after 'NAY', but got '{err_char}'.")
                                )
                            )
                        return

        # --- Branch P WORDS ---
        elif self.current_char == 'P':
            char_build = "P"
            self.advance()
            if self.current_char == 'A':  # PARCH
                char_build = "PA"
                self.advance()
                if self.current_char == 'R':
                    char_build = "PAR"
                    self.advance()
                    if self.current_char == 'C':
                        char_build = "PARC"
                        self.advance()
                        if self.current_char == 'H':
                            char_build = "PARCH"
                            self.advance()
                            # Delimiter: whitespace (TD pg 65, state 108)
                            if self.current_char is None or self.current_char.isspace():
                                self.tokens.append(Token("PARCH", "PARCH", line, col))
                                return
                            else:
                                err_char = self.current_char if self.current_char else "EOF"
                                self.errors.append(
                                    Token("ERROR", char_build, line, col,
                                          self._format_error(self.line, self.col, "Invalid Delimiter", f"Expected whitespace after 'PARCH', but got '{err_char}'.")
                                    )
                                )
                                return

        # --- Branch S WORDS ---
        elif self.current_char == 'S':
            char_build = "S"
            self.advance()
            if self.current_char == 'A':  # SAIL
                char_build = "SA"
                self.advance()
                if self.current_char == 'I':
                    char_build = "SAI"
                    self.advance()
                    if self.current_char == 'L':
                        char_build = "SAIL"
                        self.advance()
                        # Delimiter: '!' (TD pg 65, state 113)
                        if self.current_char == '!':
                            self.tokens.append(Token("SAIL", "SAIL", line, col))
                            return
                        else:
                            err_char = self.current_char if self.current_char else "EOF"
                            self.errors.append(
                                Token("ERROR", char_build, line, col,
                                      self._format_error(self.line, self.col, "Invalid Delimiter", f"Expected '!' after 'SAIL', but got '{err_char}'.")
                                )
                            )
                            return
            elif self.current_char == 'C':  # SCROLL
                char_build = "SC"
                self.advance()
                if self.current_char == 'R':
                    char_build = "SCR"
                    self.advance()
                    if self.current_char == 'O':
                        char_build = "SCRO"
                        self.advance()
                        if self.current_char == 'L':
                            char_build = "SCROL"
                            self.advance()
                            if self.current_char == 'L':
                                char_build = "SCROLL"
                                self.advance()
                                # Delimiter: whitespace (TD pg 65, state 119)
                                if self.current_char is None or self.current_char.isspace():
                                    self.tokens.append(Token("SCROLL", "SCROLL", line, col))
                                    return
                                else:
                                    err_char = self.current_char if self.current_char else "EOF"
                                    self.errors.append(
                                        Token("ERROR", char_build, line, col,
                                              self._format_error(self.line, self.col, "Invalid Delimiter", f"Expected whitespace after 'SCROLL', but got '{err_char}'.")
                                        )
                                    )
                                    return

        # Not a recognized keyword, restore state and trigger uppercase error
        self.restore(state)
        self._make_uppercase_error()


    def _make_uppercase_error(self):
        """Creates an ERROR token for an invalid uppercase string."""
        line, col = self.line, self.col
        # We need to read the whole invalid word
        result = ""
        while self.current_char is not None and (
            self.current_char.isalnum() or self.current_char == "_"
        ):
            result += self.current_char
            self.advance()

        general = "Invalid Identifier"
        specific = f"'{result}' is not a valid identifier. Identifiers must start with a lowercase letter."
        
        # Specific Error: Check if it's an all-caps word that *isn't* a keyword
        if result.isupper() and result not in self.RESERVED_WORDS:
            general = "Invalid Keyword"
            specific = f"'{result}' is not a recognized reserved word. Check spelling."

        self.errors.append(
            Token(
                "ERROR",
                result,
                line,
                col,
                self._format_error(line, col, general, specific)
            )
        )

    def _make_string_literal(self):
        """Handles SCROLL literals (DFA pg 74)."""
        line, col = self.line, self.col
        result = ""
        self.advance()  # consume the opening "
        
        # We need to build the *visual* lexeme for error reporting
        visual_lexeme = '"'

        # --- MODIFIED: Check for empty string ---
        # Rule 2 (pg 13): "It must consist of at least one (1) ASCII character"
        if self.current_char == '"':
            visual_lexeme += '"'
            self.advance() # consume closing "
            self.errors.append(
                Token(
                    "ERROR",
                    visual_lexeme,
                    line,
                    col,
                    self._format_error(line, col, "Invalid SCROLL", "SCROLL literal cannot be empty.")
                )
            )
            return
        # --- End of modification ---

        while self.current_char is not None and self.current_char != '"':
            if self.current_char == "\n":
                # Unterminated string at newline
                self.errors.append(
                    Token("ERROR", visual_lexeme, line, col, 
                    self._format_error(line, col, "Invalid SCROLL", "Unterminated string literal. Reached newline."))
                )
                return

            if self.current_char == "\\":
                visual_lexeme += "\\"
                self.advance() # consume '\'
                
                if self.current_char is None:
                    self.errors.append(Token("ERROR", visual_lexeme, line, col,
                        self._format_error(self.line, self.col, "Invalid SCROLL", "Unterminated escape sequence at end of file.")))
                    return
                
                visual_lexeme += self.current_char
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
                            visual_lexeme,
                            self.line,
                            self.col - 1,
                            self._format_error(self.line, self.col - 1, "Invalid SCROLL", f"Unrecognized escape sequence '\\{self.current_char}'.")
                        )
                    )
                    # We consume the invalid char and continue
            else:
                result += self.current_char
                visual_lexeme += self.current_char

            self.advance()

        if self.current_char is None:
            # Unterminated string
            self.errors.append(
                Token("ERROR", visual_lexeme, line, col, self._format_error(line, col, "Unterminated SCROLL", "Reached end of file. Expected '\"'."))
            )
            return

        # Consume the closing "
        visual_lexeme += '"'
        self.advance()
        # Check for valid delimiter
        self._add_or_error("SCROLL-lit", visual_lexeme, line, col, "scr_delim")
        return

    def _make_parch_literal(self):
        """Handles PARCH literals (DFA pg 74)."""
        line, col = self.line, self.col
        visual_lexeme = "'"
        self.advance()  # consume the opening '

        if self.current_char is None:
            self.errors.append(
                Token("ERROR", visual_lexeme, line, col, self._format_error(line, col, "Invalid PARCH", "Empty or unterminated character literal. Must be 'c'."))
            )
            return
            
        if self.current_char == "'":
            # Empty PARCH: ''
            visual_lexeme += "'"
            self.advance() # consume closing '
            self.errors.append(
                Token("ERROR", visual_lexeme, line, col, self._format_error(line, col, "Invalid PARCH", "Empty character literal. Must be 'c'."))
            )
            return

        char = self.current_char
        visual_lexeme += char
        self.advance()  # consume the char

        if self.current_char != "'":
            # Error: 'ab' or 'ab...
            error_lexeme = visual_lexeme
            while (
                self.current_char is not None
                and self.current_char != "'"
                and not self.current_char.isspace()
            ):
                error_lexeme += self.current_char
                self.advance()

            error_msg = ""
            general = "Invalid PARCH"
            if self.current_char == "'":
                # Found 'abc'
                error_lexeme += "'"
                self.advance()  # Consume the closing quote
                specific = "Must be exactly one character long."
            else:
                # Found 'abc or 'abc<space>
                specific = "Unclosed character literal. Expected '."

            self.errors.append(
                Token(
                    "ERROR",
                    error_lexeme,
                    line,
                    col,
                    self._format_error(line, col, general, specific)
                )
            )
            return

        # Consume the closing '
        visual_lexeme += "'"
        self.advance()
        # Check for valid delimiter
        self._add_or_error("PARCH-lit", visual_lexeme, line, col, "parch_delim")
        return

    def _make_symbol(self):
        """Handles all symbols (DFAs pg 66-68)."""
        char = self.current_char
        line, col = self.line, self.col
        self.advance()  # Consume the first character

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
            # This is *only* a symbol, never part of a number.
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
                self._add_or_error("!!", "!!", line, col, "default") 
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
            else:  # = (Assignment)
                self._add_or_error("=", "=", line, col, "assign_delim")
            return

        # Single-char grouping symbols
        elif char == "(":
            self._add_or_error("(", "(", line, col, "openp_delim")
            return
        elif char == ")":
            self._add_or_error(")", ")", line, col, "closep_delim")
            return
        elif char == "[":
            self._add_or_error("[", "[", line, col, "opensb_delim")
            return
        elif char == "]":
            self._add_or_error("]", "]", line, col, "closesb_delim")
            return
        elif char == "{":
            self._add_or_error("{", "{", line, col, "opencb_delim")
            return
        elif char == "}":
            self._add_or_error("}", "}", line, col, "closecb_delim")
            return

        # Other single-char symbols
        elif char == ",":
            self._add_or_error(",", ",", line, col, "default") 
            return
        elif char == "@":
            self._add_or_error("@", "@", line, col, "at_delim")
            return
        elif char == ":":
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

        elif char == "^":
            if self.current_char == "=": # ^=
                self.advance()
                self._add_or_error("^=", "^=", line, col, "assign_delim")
            else: # ^ (Exponent)
                self._add_or_error("^", "^", line, col, "gen_op_delim")
            return

        elif char == "&":
            if self.current_char == "&":  # &&
                self.advance()
                self._add_or_error("&&", "&&", line, col, "log_op_delim")
            else:  # & (Concatenation)
                self._add_or_error("&", "&", line, col, "concat_delim")
            return

        elif char == "|":
            if self.current_char == "|":  # ||
                self.advance()
                self._add_or_error("||", "||", line, col, "log_op_delim")
            else: # Single '|' is not a token in the PDF
                self.errors.append(
                    Token("ERROR", char, line, col, self._format_error(line, col, "Invalid Symbol", "Single '|' is not an operator. Did you mean '||'?"))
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
                        self._format_error(line, col, "Invalid DIME", "Cannot start with '.'. Use '0.' for decimals.")
                    )
                )
                return
            else:
                # A lone '.' is not in the reserved symbols
                self.errors.append(
                    Token("ERROR", char, line, col, self._format_error(line, col, "Invalid Token", f"Unrecognized character '{char}'."))
                )
            return

        # If we get here, it's a symbol we haven't implemented
        self.errors.append(
            Token("ERROR", char, line, col, self._format_error(line, col, "Invalid Token", f"Unrecognized character '{char}'."))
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
                self.skip_comment() # This function appends its own tokens/errors
                continue  # Go back to start of while loop

            # Check for Keywords (Uppercase)
            if char.isupper():
                self._make_keyword()
                continue

            # Check for Identifiers (Lowercase or _)
            if char.islower():
                self._make_identifier() # Only call if it starts with lowercase
                continue
            elif char == '_':
                 self.errors.append(
                    Token(
                        "ERROR",
                        "_",
                        line,
                        col,
                        self._format_error(line, col, "Invalid Identifier", "Identifier must start with a lowercase letter.")
                    )
                )
                 self.advance() # consume the '_' to prevent looping
                 continue

            # Check for Numbers (COIN or DIME)
            # ONLY checks for digit
            if char.isdigit():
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
                # Catch any invalid symbols or characters
                self._make_symbol()
            except Exception as e:
                self.errors.append(
                    Token("ERROR", char, line, col, self._format_error(line, col, "Lexer Crash", f"Unexpected error: {e}"))
                )
                self.advance()  # Prevent looping

        # End of File 
        return self.tokens, self.errors