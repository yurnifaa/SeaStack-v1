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

    #
    # --- ALL _make_... and skip_... METHODS ARE NOW INHERITED ---
    #
    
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