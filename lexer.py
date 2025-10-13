import re

def tokenize(source_code):

# NOTES: \b is used to  avoid matching unintended substrings
# \d+ --> [0-9]

    token_patterns = [
        ('SCROLL_LITERAL', r'".*?"'),
        ('PARCH_LITERAL', r'`[^``]`'), # except ''
        ('INTEGER_LITERAL', r'\b\d+\b'), #
        ('DATA_TYPE', r'\b(COIN|DIME|SCROLL|BOOL|PARCH|ABYSS)\b'),
        ('IDENTIFIER', r'\b[a-z_]+\b'), #
        ('ASSIGNMENT_OPERATOR', r'='), #
        ('PARENTHESIS', r'[\(\)]'),
        ('SQAURE_BRACKET', r'[\[\]]'),
        ('CURLY_BRACKET', r'[\{\}]'), #
        ('TERMINATOR', r'!!'), #
        ('WHITESPACE', r'\s+'), #
    ]
    
    tokens = []
    errors = []
    token_regex = '|'.join(f'(?P<{name}>{pattern})' for name, pattern in token_patterns)

    for match in re.finditer(token_regex, source_code):
        found = False
        for name, _ in token_patterns:
            if match.group(name):
                tokens.append((match.group(name), name))
                found = True
                break
        if not found:
            errors.append(f"Lexical Error: Unrecognized token '{match.group(0)}'")

    return tokens, errors