# =============================================================================================
# Contains the Token Class. Represents a single token with its type, value, line, and column.
# =============================================================================================

class Token:

    def __init__(self, type, value, line, col, error_msg=None):
        self.type = type
        self.value = value
        self.line = line
        self.col = col
        self.error_msg = error_msg  # Used for "ERROR" tokens

    def __repr__(self):
        return f"Token({self.type}, '{self.value}', L{self.line}:C{self.col})"