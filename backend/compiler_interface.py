from backend.lexer import Lexer, Token
import sys
import json

def get_tokens_from_code(code_string):
    """
    This is the new "driver" for the state machine lexer.
    It implements the exact output format your professor wants.
    """
    lexer = Lexer(code_string)
    tokens, errors = lexer.tokenize()
    
    
    if errors:
        first_error = errors[0]
        error_msg = f"Lexical error: line {first_error.line} col {first_error.col} - {first_error.error_msg}"
        return {"success": False, "error": error_msg, "log": "Lexical analysis failed."}
    
    ui_tokens = []
    for token in tokens:
        if token.type == 'newline':
            ui_tokens.append({"lexeme": "newline", "token": "newline"})
        elif token.type == 'space':
            ui_tokens.append({"lexeme": "space", "token": "space"})
        else:
            ui_tokens.append({"lexeme": token.value, "token": token.type})

    return {
        "success": True,
        "tokens": ui_tokens,
        "log": f"Lexical analysis successful. {len(ui_tokens)} tokens found."
    }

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