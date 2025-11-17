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

    # --- Transition Diagram Entry ---
    def state0(self):
        """DFA entry point for all token types"""
        if self.current_char is None:
            return None 

        saved_state = self.save()
        char = self.current_char

        # --- Reserved Words ---
        if char.isupper():
            # We call the MAIN entry point, not the internal states.
            # _make_keyword() will call rw1, rw2, etc. internally.
            # This will return a valid token OR None (if it was an error)
            return self._make_keyword()
        
        # --- Identifiers ---
        if char.islower() or char == "_":
            return self._make_identifier()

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
        if char == "~":
            return self.cm293()

        # --- Whitespace / Newline handling ---
        if char.isspace():
            self.advance()
            return None  # Skip whitespace

        # --- CATCH-ALL for invalid characters ---
        # If we get here, no handler recognized the character.
        err_token = Token("ERROR", char, self.line, self.col, f"Invalid character '{char}'")
        self.errors.append(err_token)
        self.advance()
        return None # Return None so it's not tokenized
    
    # --- Public Main Method ---
    def tokenize(self):
        """Tokenizes the entire input using the state0 Transition Diagram."""
        while self.current_char is not None:
            self.mark_token_start() 
            
            tok = self.state0()
            if tok:
                if isinstance(tok, list):
                    self.tokens.extend(tok)
                else:
                    self.tokens.append(tok)
        return self.tokens, self.errors