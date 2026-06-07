# 🌊 SeaStack Compiler
A C-inspired programming language with an oceanic twist — built from scratch for automata theory and formal languages.

SeaStack is a high-level programming language designed to combine structured programming principles with a thematic and engaging syntax inspired by the Ocean Voyager theme. It takes its foundation from the C language, adapting familiar constructs such as functions, loops, conditionals, and data type. 

This built as part of an academic project in automata theory and formal languages, SeaStack includes its own lexer, parser, and GUI-based IDE.

## 📖 IDE Screenshots
### Light Mode
![alt text](frontend/assets/lightmode.png)

### Dark Mode
![alt text](frontend/assets/darkmode.png)

## 📖 Language Rules (General Rules to Transitional Diagram ONLY)

🔗 [Click here to view the Rules of this Language](./SeaStack-Specific-Rules.pdf)

## 📂 Project Structure
```plaintext
SEASTACK_PROJ/
├── backend/
│   ├── handlers/
│   │   ├── __init__.py
│   │   ├── comment_hndlr.py
│   │   ├── delimiters.py
│   │   ├── digit_hndlr.py
│   │   ├── identifier_hndlr.py
│   │   ├── resword_hndlr.py
│   │   ├── sp_lits_hndlr.py
│   │   ├── symbol_hndlr.py
│   │   └── lexer.py
│   ├── README.md
│   ├── __init__.py
│   ├── ide_interface.py
│   ├── lexer.py
│   └── lexer_token.py
├── frontend/
│   ├── assets/
│   │   ├── LOGO.jpg
│   │   ├── darkmode.png
│   │   └── lightmode.png
│   ├── README.md
│   ├── app.js
│   ├── eel.js
│   ├── main.html
│   └── style.css
├── .gitignore
├── LICENSE
├── README.md
└── app.py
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

## 👥 Contributors
- ALISWAG, K. V. J.
- CAYACAP, F. A. S.
- DEL ROSARIO, J. M. A.
- MAGAAN, F. M. V.
- MULLENO, J. M. A.
