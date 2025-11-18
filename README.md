# 🌊 SeaStack Compiler
A C-inspired programming language with an oceanic twist — built from scratch for automata theory and formal languages.

SeaStack is a high-level programming language designed to combine structured programming principles with a thematic and engaging syntax inspired by the Ocean Voyager theme. It takes its foundation from the C language, adapting familiar constructs such as functions, loops, conditionals, and data type. 

This built as part of an academic project in automata theory and formal languages, SeaStack includes its own lexer, parser, and GUI-based IDE.

## IDE Screenshots (to be added in the future)
### Light Mode
![alt text](frontend/assets/lightmode.png)

### Dark Mode
![alt text](frontend/assets/darkmode.png)

## Language Rules (to be added in the future)

## Project Structure
```plaintext
SEASTACK/
├── .gitignore                 # Tells Git which files to ignore
├── .vscode/
│   └── settings.json          # VS Code settings
├── app.py                     # --- MAIN APPLICATION (RUN THIS FILE) ---
│
├── backend/
│   ├── init.py                # Makes the 'backend' folder a Python package
│   ├── lexer.py               # The main lexer class
│   ├── lexer_token.py         # Defines the 'Token' class
│   │
│   ├── compiler_interface.py  # The main bridge called by app.py
│   │
│   ├── delimiters.py          # Holds all constant lists (delimiters, digits, etc.)
│   │
│   ├── comment_handler.py     # Logic for parsing comments (e.g., ~ and ~()~)
│   ├── digit_handler.py       # Logic for parsing COIN/DIME literals
│   ├── identifier_handler.py  # Logic for parsing identifiers (identifier #1, identifier #2...)
│   ├── literal_handler.py     # Logic for parsing SCROLL and PARCH
│   ├── reservedword_handler.py # Logic for parsing all keywords (AHOY, COIN, etc.)
│   └── symbol_handler.py      # Logic for parsing all symbols (+, =, !!, !=, etc.)
│
└── frontend/
├── assets/
│   └── LOGO.png               # The SeaStack logo
├── app.js                     # All frontend JavaScript logic
├── eel.js                     # Required Eel library 
├── main.html                  # The HTML skeleton for the UI
└── style.css                  # All CSS styling
 ```

## How to Run
Install Dependencies:
```plaintext 
This project requires eel: 
pip install eel
```

Run the Application:
```plaintext 
Execute the main app.py file:
python app.py
```
This will start the local server and open the desktop application window.

## Contributors
- ALISWAG, K. V. J.
- ALTEZA, J. R. D.
- CAYACAP, F. A. S.
- DEL ROSARIO, J. M. A.
- MAGAAN, F. M. V.
- MULLENO, J. M. A.