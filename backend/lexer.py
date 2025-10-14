import re

def tokenize(source_code):

# NOTES: please practice putting comments so we can guide each other you feel me brotha?

# \b --> avoid matching unintended substrings (NOT BACKSPACE!!!!)
# SCROLL_LITERAL and PARCH_LITERAL before IDENTIFIER to avoid misclassification

    token_patterns = [
        # LITERALS
        ('SCROLL_LITERAL', r'".*?"'),
        ('PARCH_LITERAL', r"'[^'']'"), 
        ('INTEGER_LITERAL', r'\b-?\d{1,16}\b'), # COIN to 16 max
        ('DIME_LITERAL', r'\b-?\d{1,16}\.\d{1,8}\b'), # COIN to 16 max, DIME to 8 max
        ('BOOL_LITERAL', r'\b(AYE|NAY)\b'),
        
        # IDENTIFIERS
        ('IDENTIFIER', r'\b[a-z][a-z0-9_]{0,19}\b'), # lowercase only, 20 max
        
        # DATA TYPES
        ('DATA_TYPE', r'\b(COIN|DIME|SCROLL|BOOL|PARCH|ABYSS)\b'),

        # RESERVED WORDS
        ('RESERVED_WORD', r'\b(AHOY|LOOK|DROP|DROPLOOK|CHART|HOIST|HAUL|HAUL-HEAVE|ECHO|ASK|BACK|LOCKE|MAST|SAIL|LAND|COURSE|ADRIFT)\b'),
        
        # OPERATORS
        ('ASSIGNMENT_OPERATOR', r'(=|\+=|\-=|\*=|/=|%=|\^=)'),
        ('ARITHMETIC_OPERATOR', r'(\+|\-|\*|\/|%|\^)'),
        ('UNARY_OPERATOR', r'(\+#|\-#)'),
        ('RELATIONAL_OPERATOR', r'(==|!=|>=|<=|>|<)'),
        ('LOGICAL_OPERATOR', r'(&&|\|\||!#)'), # missing ! operator. having troubles coding it without overwritting the TERMINATOR
        ('SCROLL_OPERATOR', r'&'),
        ('ADDRESS_OPERATOR', r'@'),
        
        # SYMBOLS
        ('TERMINATOR', r'!!'),
        ('PARENTHESIS', r'[\(\)]'),
        ('SQUARE_BRACKET', r'[\[\]]'),
        ('CURLY_BRACKET', r'[\{\}]'),
        ('COMMA', r','),

        # COMMENTS
        ('COMMENT_SINGLE', r'~.*'),
        ('COMMENT_MULTI', r'~~.*?~~'),

        # WHITESPACE
        ('WHITESPACE', r'\s+'),
    ]
    
    # THE LEXER --> Performs three main functions: Initialization, Regex Construction, and Token Extraction & Classification.
    # Initialization
    tokens = []
    errors = []
    
    # Regex Construction
    token_regex = '|'.join(f'(?P<{name}>{pattern})' for name, pattern in token_patterns)

    # Token Extraction --> loop till match is found
    for match in re.finditer(token_regex, source_code):
        found = False
        # Token Classification --> loop till which specific token type it is
        for name, _ in token_patterns:
            if match.group(name):
                tokens.append((match.group(name), name))
                found = True
                break
        if not found:
            errors.append(f"Lexical Error at position {match.start()}: '{match.group(0)}'")

    return tokens, errors