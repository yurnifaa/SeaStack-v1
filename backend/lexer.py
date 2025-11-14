# lexer.py
import sys
from lexer_token import Token

# Import all the handler mixins
from comment_handler import CommentHandler
from digit_handler import DigitHandler
from identifier_handler import IdentifierHandler
from reservedword_handler import ReservedWordHandler
from literal_handler import LiteralHandler
from symbol_handler import SymbolHandler
from delimiters import Delimiters


# --- Lexer Class ---
class Lexer(
    CommentHandler,
    DigitHandler,
    IdentifierHandler,
    ReservedWordHandler,
    LiteralHandler,
    SymbolHandler
):
    def __init__(self, text):
        self.text = text
        self.pos = 0
        self.line = 1
        self.col = 1
        self.current_char = self.text[self.pos] if self.pos < len(self.text) else None
        self.identifier_table = {}
        self.tokens = []
        self.errors = []

        # --- Token start tracking (for lexeme extraction) ---
        self.token_start_pos = 0
        self.token_start_line = 1
        self.token_start_col = 1

        # --- Digit Sets ---
        self.isDigit = {'0', '1', '2', '3', '4', '5', '6', '7', '8', '9'}

    # Mark the start of a new token
    def mark_token_start(self):
        self.token_start_pos = self.pos
        self.token_start_line = self.line
        self.token_start_col = self.col

    # Extract the current token lexeme
    def current_token_text(self):
        return self.text[self.token_start_pos:self.pos]

    # --- Helper Methods ---
    def advance(self):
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
        peek_pos = self.pos + 1
        if peek_pos < len(self.text):
            return self.text[peek_pos]
        return None

    def save(self):
        return (self.pos, self.line, self.col, self.current_char)

    def restore(self, state):
        self.pos, self.line, self.col, self.current_char = state

    # Check if '-' should be unary negative
    def is_negative_start(self):
        """Return True if '-' should be treated as unary negative."""
        if self.pos == 0:
            return True  # start of input
        prev_char = self.text[self.pos - 1]
        # Pwede palitan galing sa regular definitions natin
        operator_set = {'+', '-', '*', '/', '%', '=', '!', '<', '>', '&', '|', '(', '[', '{', ',', ':'}
        if prev_char.isspace() or prev_char in operator_set:
            return True
        return False

    # --- Delimiter Comparison Helper ---
    def _comp_delims(self, delimiter_set):
            return self.current_char in delimiter_set or self.current_char is None

    # --- DFA Entry ---
    def state0(self):
        """DFA entry point for all token types"""
        if self.current_char is None:
            return None  # End of file

        saved_state = self.save()
        char = self.current_char

        # --- Reserved Words ---
        token = None
        if char == 'A': token = self.rw1()
        elif char == 'B': token = self.rw23()
        elif char == 'C': token = self.rw32()
        elif char == 'D': token = self.rw47()
        elif char == 'E': token = self.rw61()
        elif char == 'H': token = self.rw66()
        elif char == 'L': token = self.rw81()
        elif char == 'M': token = self.rw94()
        elif char == 'N': token = self.rw99()
        elif char == 'P': token = self.rw103()
        elif char == 'S': token = self.rw109()

        if token:
            return token
        else:
            self.restore(saved_state)

        # --- Symbols / Operators ---
        delims = Delimiters._get_delimiters()
        if char == "+" and self.peek() in delims["GEN_OP_DELIM"]: return self.rs120()
        if char == "*": return self.rs132()
        if char == "/": return self.rs136()
        if char == "%": return self.rs140()
        if char == "=": return self.rs144()
        if char == "!": return self.rs148()
        if char == "<": return self.rs156()
        if char == ">": return self.rs160()
        if char == "&": return self.rs164()
        if char == "|": return self.rs168()
        if char == "{": return self.rs171()
        if char == "}": return self.rs173()
        if char == "(": return self.rs175()
        if char == ")": return self.rs177()
        if char == "[": return self.rs179()
        if char == "]": return self.rs181()
        if char == "@": return self.rs183()
        if char == ":": return self.rs185()
        if char == ".": return self.rs185()

        # --- Numbers (COIN and DIME) ---
        if char == "-":
            if self.is_negative_start() and self.peek() and self.peek().isdigit():
                self.mark_token_start()
                return self.c229()  # negative number DFA
            else:
                return self.rs126()  # subtraction operator
        elif char.isdigit():
            self.mark_token_start()
            return self.c230() # positive number DFA

        # --- Literals ---
        if char == "'": return self.p277()  # Parch literal
        if char == '"': return self.s281()  # Scroll literal

        # --- Comments ---
        if char == "~": return self.cm287()

        # --- Identifiers ---
        if char.islower() or char == "_":
            return self.c_identifier()  # Define DFA for identifier in mixin

        # --- Whitespace / Newline handling ---
        if char.isspace():
            self.advance()
            return None  # Skip whitespace

        # --- Unknown / Error ---
        self.errors.append(Token("ERROR", char, self.line, self.col, f"Invalid character '{char}'"))
        self.advance()
        return None

    # --- Public Main Method ---
    def tokenize(self):
        """Tokenizes the entire input using the state0 DFA."""
        while self.current_char is not None:
            tok = self.state0()
            if tok:
                if isinstance(tok, list):
                    self.tokens.extend(tok)
                else:
                    self.tokens.append(tok)
        return self.tokens, self.errors

    """ def tokenize(self):
        
        The main entry point. Consumes the entire text and returns
        a list of tokens and a list of errors.

        # while self.current_char is not None:

            # line, col = self.line, self.col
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
                self.c230()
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
        return self.tokens, self.errors """