# Connects app.py and lexer.py

from lexer import tokenize
import sys

def get_tokens_from_code(code_string):
    """
    Takes a string of source code and returns a list of Token objects.
    This function is now the interface to YOUR regex-based lexer.
    """
    
    tokens_list, errors_list = tokenize(code_string)
    
    if errors_list:
        error_message = "\n".join(errors_list)
        print(f"Lexer errors found:\n{error_message}", file=sys.stderr)
        
        # Send the first error back to the UI
        return {
            "success": False,
            "error": error_message,
            "log": f"Lexical analysis failed. {len(errors_list)} error(s) found."
        }
    
    formatted_tokens = []
    for lexeme, token_type in tokens_list:
        if token_type == 'WHITESPACE':
            continue
            
        if token_type in ('COMMENT_SINGLE', 'COMMENT_MULTI'):
            continue
            
        formatted_tokens.append({
            "lexeme": lexeme,
            "token": token_type
        })
    
    return {
        "success": True,
        "tokens": formatted_tokens,
        "log": f"Lexical analysis successful. {len(formatted_tokens)} tokens found."
    }

if __name__ == "__main__":
    test_code = """
    COIN my_var = 100!!
    SCROLL my_string = "hello"!!
    
    ~ This is a single line comment
    ~~ This is a
    multi-line comment ~~
    
    AHOY (my_var > 50) {
        DROPLOOK "Greater!"!!
    }
    """
    
    print("--- Testing New Compiler Interface ---")
    print(f"Code:\n{test_code}")
    print("\n--- Tokens ---")
    
    try:
        result = get_tokens_from_code(test_code)
        
        if result["success"]:
            import json
            print(json.dumps(result["tokens"], indent=2))
            print("\n" + result["log"])
        else:
            print("Errors:")
            print(result["error"])
            print("\n" + result["log"])
            
    except Exception as e:
        print(f"An error occurred: {e}")