import eel
import sys
import os

# Add the 'backend' folder to the Python path
# This allows us to import files from the 'backend' directory
script_dir = os.path.dirname(os.path.realpath(__file__))
backend_dir = os.path.join(script_dir, 'backend')
sys.path.append(backend_dir)

# Now we can import our compiler interface
import compiler_interface

# Initialize Eel to look for UI files in the 'web_ui' folder
eel.init('web_ui')

# --- Functions Exposed to JavaScript ---

@eel.expose  # This makes the function callable from JavaScript
def run_lexical_analysis(code):
    """
    Runs the lexical analysis on the given code string and returns
    a dictionary with tokens or an error message.
    """
    try:
        # Call the lexer function from our interface.
        # This function ALREADY returns the dictionary JavaScript expects.
        result = compiler_interface.get_tokens_from_code(code)
        
        # We just return the result directly now.
        return result
        
    except Exception as e:
        # Return an error object
        return {
            "success": False,
            "error": f"An unexpected error occurred in app.py: {e}",
            "log": "Lexical analysis failed."
        }

# --- Start the Application ---

print("Starting SeaStack application...")

# Start the Eel application. This opens the desktop window.
try:
    eel.start('main.html', size=(1280, 720), port=8080)
except (SystemExit, MemoryError, KeyboardInterrupt):
    # Handle common exit scenarios gracefully
    print("Application closed.")