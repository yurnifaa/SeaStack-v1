# backend/comment_handler.py
from lexer_token import Token

class CommentHandler:
    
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