# backend/comment_handler.py
from lexer_token import Token

class CommentHandler:

    def _report_comment_error(self, message):
        """
        Helper function to create and log an unterminated comment error.
        It returns None so the lexer's main loop gets no token.
        """
        err_token = Token(
            "ERROR",
            self.current_token_text(), # Show the partial comment
            self.token_start_line,
            self.token_start_col,
            message
        )
        self.errors.append(err_token)
        
        # We don't advance, allowing the lexer to handle the EOF
        # or error-causing character on its next loop.
        return None

    def cm287(self):
        """
        Entry point for comments. Consumes the initial '~' and
        transitions to the correct next state.
        This is the function your lexer's state0 should call.
        """
        self.advance() # Consume the initial '~'
        return self.cm289()

    def cm289(self):
        """
        State 289: Decides between single-line, multi-line, or empty-single-line.
        """
        char = self.current_char

        if char is None: # Case: "~"
            return self.cm290()
        
        if char == "\n": # Case: "~\n"
            self.advance() # Consume the newline
            return self.cm290()
        
        if char == "(":  # Case: Start of a multi-line comment "~("
            self.advance() # Consume the '('
            return self.cm292()
        
        # Case: Start of a single-line comment body ("~a", "~~")
        # We don't advance here; cm291 will consume the character.
        return self.cm291()

    def cm290(self):
        """
        State 290: Final state for a single-line comment.
        Creates and returns the token.
        """
        return Token(
            "single-comment", 
            self.current_token_text(), 
            self.token_start_line, 
            self.token_start_col
        )

    def cm291(self):
        """
        State 291: Consumes all characters in a single-line comment
        until a newline or EOF is reached.
        """
        # Loop: "ascii except newline"
        while self.current_char is not None and self.current_char != "\n":
            self.advance()
        
        if self.current_char == "\n":
            self.advance() # Consume the newline
            
        return self.cm290() # Go to the final state

    def cm292(self):
        """
        State 292: Inside a multi-line comment, after "~(".
        """
        if self.current_char is None:
            # Unterminated comment
            return self._report_comment_error("Invalid multi-line comment")
        
        if self.current_char == ")":
            self.advance() # Consume ')'
            return self.cm294()
        
        # Any ascii
        self.advance()
        return self.cm293()

    def cm293(self):
        """
        State 293: Looping inside a multi-line comment.
        Looks for the closing ")".
        """
        # Loop: "ascii except )"
        while self.current_char is not None:
            if self.current_char == ")":
                self.advance() # Consume ')'
                return self.cm294() # Go to check for '~'
            else:
                self.advance()
        
        # EOF reached before ')'
        return self._report_comment_error(f"Invalid multi-line comment. Expected ')' after.")

    def cm294(self):
        """
        State 294: After a ")", checking for the final "~".
        """
        if self.current_char is None:
            # Unterminated comment "~(... )"
            return self._report_comment_error("Invalid multi-line comment. Expected '~' after ')'.")
            
        if self.current_char == "~":
            # Found the end
            self.advance() # Consume the '~'
            return self.cm295() # Go to final multi-line state
        
        # Not a "~", so the ")" was not the end.
        # Loop back to the "in comment" state.
        # ascii except ~
        self.advance() # Consume the character
        return self.cm293()

    def cm295(self):
        """
        State 295/296: Final state for a multi-line comment.
        Creates and returns the token.
        """
        return Token(
            "multi-comment", 
            self.current_token_text(), 
            self.token_start_line, 
            self.token_start_col
        )