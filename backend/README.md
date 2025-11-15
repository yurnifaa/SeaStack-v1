### DONE:
## Lexer.py
```plaintext 
1. Token Class
    - its type (e.g., AHOY)
    - its value (the text it came from, e.g., "AHOY")
    - its precise line and col location for error reporting

2. Lexer Class
    - Sets up the lexer's "state." 
    - It stores the text, sets the initial pos, line, col, and current_char.
    - Creates the identifier_table (which is how we get id1, id2, etc.) and the tokens and errors lists.
    - advance(): It moves the pos forward by one character and updates line/col if it sees a newline.
    - peek(): "Looks ahead" one character without moving the pos. This is crucial for checking for multi-character tokens (like ! vs != or ~ vs ~().
    - save() / restore(): This is your backtracking mechanism. It's used in _make_keyword to try and match a word. If it fails (e.g., it sees "APPLE" but was trying to match "AHOY"), it "restores" the position to try something else.

3. tokenize() - runs a while loop until it's out of characters. In each loop, it looks at just the current_char and decides which "path" to take.
    - Is it whitespace? Call self.advance() and continue.
    - Is it ~? Call skip_comment().
    - Is it uppercase? It must be a keyword, so call _make_keyword().
    - Is it lowercase? It must be an identifier, so call _make_identifier().
    - Is it a digit or a - before a digit? It must be a number, so call _make_number(). 
    - basta you get it,,, and so on and so 4th " (string) and ' (parch).
    - If it's none of those, it must be a symbol, so call _make_symbol().

4. _make_string_literal() & _make_parch_literal() - The state machine for your string/char diagram
    - Correctly handles finding the start and end quotes (" or ') 
    - handles the \d, \n, and \t escape sequences.

.5 Build the full number DFA

6. Under "_make_keyword(self)", must implement all the other keyword branches by following the nested if/elif pattern:
    elif self.current_char == 'C': (for CHART, COIN, COURSE)
    elif self.current_char == 'D': (for DIME, DROP, DROPLOOK)
    elif self.current_char == 'E': (for ECHO)
    elif self.current_char == 'H': (for HAUL, HEAVE, HOIST)
...and so on for L, M, N, P, and S.

7. Under "_make_number()", must implement the full state machine for numbers.
    1. Check for an optional - sign and advance.
    2. Use a while loop and a counter to read 1-16 digits. This is your COIN part.
    3. If you see a . (dot), you are now in the DIME state.
    4. Use another while loop and counter to read 1-8 decimal digits.
    5. Check for delimiters (space, operator, etc.) to know you're at the end.
    6. Return a Token("COIN", ...) or Token("DIME", ...) based on whether you saw a dot.

8. Under "_make_symbol()" must implement all the remaining symbols:
    * and *=
    / and /=
    % and %=
    ^ and ^=
    & and && (Scroll concat and Logical AND)
    | and || (Logical OR)
    < and <=
    > and >=
    . (The dot operator for MAST structs)

9. Under "def skip_comment(self):" 
    1. Check if self.current_char is '~'.
    2.  If it is, 'peek()' to check for a '('.
    3.  If 'multi-line' (~():
    4. Loop and 'advance()' until you find a ')' followed by a '~'.
    5. Handle the case of an 'unterminated multi-line comment' (an error).
    6. Add the skipped comment to 'self.tokens' as a "comment_multi" token.
    7. Return True (to signal a comment was skipped).
        a.  If 'single-line' (~):
            -   Loop and 'advance()' until you find a '\n' (newline).
            -   Add the skipped comment to 'self.tokens' as a "comment_single" token.
            -   Return True (to signal a comment was skipped).
        b.  If self.current_char is not '~', just 'return False'.

10. Under "_make_identifier()" Bug to be fix because the current code "self.current_char.isalnum()" allows uppercase letters.
11. Restruct the delimiters where you just have to call it instead of manually changing each DFA's delim.
```

### TO DO:
## Lexer.py 
```plaintext 
1. Break down literal_handler into specific parts: scroll_handler & parch_handler

2. Update codes where it follows the states of the transitional diagram for reservedword_handler, symbol_handler, identifier_handler, scroll_handler, parch_handler, and comment_handler.

NOTE: when using state numbers, indicate its first letter. e.g. for the code in scroll_handler it would be s279, s280, s300”, … etc. Check jesh’s code sa digit_handler for reference if ‘di ma-visualize

3. Update all error messages from “Invalid delimiter” to “Invalid character”.

4. for “reservedword_handler” —> All uplets characters that are NOT included in the reserved words will be invalid. It shout NOT be read as a whole before the system decides if it’s INVALID.

5. for “identifier_literals” —> restructure the code so that it reads it Character by Character

6. for “scroll_literals” —> restructure the code so that it reads it Character by Character

7. for “parch_literals” —> restructure the code so that it reads it Character by Character

8. for “symbol_literals” —> restructure the code so that it reads it Character by Character

9. "6.5.!!" -> . after 5 eats the next character up. "." IS NOT A DELIM OF DIGITS!!!!
``` 