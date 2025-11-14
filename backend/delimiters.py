# backend/delimiters.py
import string

# --- Base Definitions ---
# Note: Using sets for fast 'in' checks
LOWLET = set(string.ascii_lowercase)
UPLET = set("ABCDEHLMNPS") # From 'uplet' definition [cite: 8]
DIGIT = set("0123456789")   # From 'digit' definition [cite: 8]
ALPHANUMERIC = LOWLET | DIGIT # From 'alphanumeric' definition [cite: 8]
ASCII = set(string.printable) # From 'ascii' definition [cite: 8]

WHITESPACE = set(string.whitespace) # Includes '\n', '\t', ' '

# --- Operator Sets ---
ARITH_OP = set("+-*/%^") # [cite: 8]

# 'gen_op' in the PDF uses '8' and '1' for '&' and '|' [cite: 8]
# We'll assume this is a typo and use the actual characters.
GEN_OP = ARITH_OP | set("<>=!&|")

# --- Delimiter Definitions  ---
# These are the "follower" sets used in your transition diagrams.

# Note: The PDF has some typos (like extra commas or missing brackets).
# These definitions are corrected to be functional.
ID_DELIM = WHITESPACE | GEN_OP | set("(){}[],:")
DIGIT_DELIM = WHITESPACE | GEN_OP | set(")}]:,")

GEN_OP_DELIM = WHITESPACE | ALPHANUMERIC | set("-(")
LOG_OP_DELIM = WHITESPACE | ALPHANUMERIC | set('AN"(')
ASSIGN_DELIM = LOG_OP_DELIM | set("[")
NOT_DELIM = LOWLET | set("AN(")

BACK_DELIM = WHITESPACE | set("(!")
AYE_NAY_DELIM = WHITESPACE | set("&|!)") # [cite: 8]
SCR_DELIM = WHITESPACE | set("!)&,")

OPENCB_DELIM = WHITESPACE | ALPHANUMERIC | set("}")
CLOSECB_DELIM = WHITESPACE | set("!=")

OPENP_DELIM = WHITESPACE | ALPHANUMERIC | set('CDPS()"')
CLOSEP_DELIM = WHITESPACE | GEN_OP | set(")[!")

OPENSB_DELIM = WHITESPACE | ALPHANUMERIC | UPLET | set('"[')
CLOSESB_DELIM = WHITESPACE | UPLET | set("]!,")

# Delimiter for ':' [cite: 331]
COLON_DELIM = WHITESPACE | set("\n") | UPLET

# Delimiter for '@' [cite: 327]
AT_DELIM = LOWLET