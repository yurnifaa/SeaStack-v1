import eel
from backend.lexer import Lexer, Token
import sys
import json

@eel.expose  # <-- Make sure this is here, above the function
def get_tokens_from_code(code_string):
    """
    This is the new "driver" for the state machine lexer.
    It implements the exact output format your professor wants.
    """
    lexer = Lexer(code_string)
    tokens, errors = lexer.tokenize()
    
    # --- This part is new ---
    # 1. Always process the tokens that were successfully found
    ui_tokens = []
    for token in tokens:
        if token.type == 'newline':
            ui_tokens.append({"lexeme": "newline", "token": "newline"})
        elif token.type == 'space':
            ui_tokens.append({"lexeme": "space", "token": "space"})
        else:
            ui_tokens.append({"lexeme": token.value, "token": token.type})

    # 2. Now, check if there were errors and prepare the response
    if errors:
        # Join all error messages together, separated by a newline
        error_msg = "\n".join([f"Lexical error: line {e.line} col {e.col} - {e.error_msg}" for e in errors])
        log_msg = f"Lexical analysis completed with {len(errors)} error(s)."
        success = False
    else:
        error_msg = ""
        log_msg = f"Lexical analysis successful. {len(ui_tokens)} tokens found."
        success = True

    # 3. Always return all information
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