import eel
from backend.lexer import Lexer, Token
import sys
import json

# ==========================================================================================
# acts as the API endpoint or bridge between the backend Lexer (which processes the code) 
# and the Frontend User Interface (UI). Its main function is to receive raw source code and 
# return a structured JSON response suitable for display in an IDE.
# ==========================================================================================

@eel.expose 
def get_tokens_from_code(code_string):

    lexer = Lexer(code_string)                 # initializing it with the raw source code passed from the frontend.
    tokens, errors = lexer.tokenize()          # resulting in two lists: one for valid tokens and one for error tokens.
    
    # Processes the tokens that were successfully found
    ui_tokens = []
    for token in tokens:
        if token.type == 'newline':
            ui_tokens.append({"lexeme": "newline", "token": "newline"})
        elif token.type == 'space':
            ui_tokens.append({"lexeme": "space", "token": "space"})
        else:
            ui_tokens.append({"lexeme": token.value, "token": token.type})

    # COMPILER ERROR LOG: Checks if there were errors and prepare the response
    if errors:
        PREFIX_WIDTH = 16
        error_msg = "\n".join([f"{f'Line {e.line}, Col {e.col}'.ljust(PREFIX_WIDTH)}| {e.error_msg}: '{e.value}'" for e in errors])
        
        log_msg = f"Lexical analysis completed with {len(errors)} error(s)."
        success = False
    else:
        error_msg = ""
        log_msg = f"Lexical analysis successful. {len(ui_tokens)} tokens found."
        success = True

    # Return all information
    return {
        "success": success,
        "tokens": ui_tokens,  # The tokens are now always included
        "error": error_msg,
        "log": log_msg
    }

# --- Test block ---
if __name__ == "__main__":
    test_code = """
    ~ This should be skipped
    BOOL my_flag = AYE!!
    test
    ECHO
    """
    
    print("--- Testing New State Machine Lexer ---")
    
    result = get_tokens_from_code(test_code)
    
    print(f"Success: {result['success']}")
    
    print("\nTokens Found:")
    print(json.dumps(result["tokens"], indent=2))
    
    print("\nErrors Found:")
    print(result["error"])
        
    print("\nLog:")
    print(result["log"])

# --- Test block ---
if __name__ == "__main__":
    test_code = """
    ~ This should be skipped
    BOOL my_flag = AYE!!
    """
    
    print("--- Testing New State Machine Lexer ---")
    
    result = get_tokens_from_code(test_code)
    
    if result["success"]:
        print("Success!")
        print(json.dumps(result["tokens"], indent=2))
    else:
        print("Failed!")
        print(result["error"])
        
    print("\nLog: " + result["log"])