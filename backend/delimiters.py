# backend/delimiters.py
import string

class Delimiters:
    def _get_delimiters():
        # --- Base Definitions ---
        # Note: Using sets for fast 'in' checks
        LOWLET = set(string.ascii_lowercase)
        UPLET = set("ABCDEHLMNPS")
        DIGIT = set("0123456789")
        ALPHANUMERIC = LOWLET | DIGIT
        ASCII = set(string.printable)

        WHITESPACE = set(string.whitespace) # Includes '\n', '\t', ' '

        # --- Operator Sets ---
        ARITH_OP = set("+-*/%^")

        GEN_OP = ARITH_OP | set("<>=!&|")

        # --- Delimiter Definitions  ---

        ID_DELIM = WHITESPACE | GEN_OP | set("(){],")
        DIGIT_DELIM = WHITESPACE | GEN_OP | set(")}]:,")

        GEN_OP_DELIM = WHITESPACE | ALPHANUMERIC | set("-(")
        LOG_OP_DELIM = WHITESPACE | ALPHANUMERIC | set('AN"(')
        ASSIGN_DELIM = LOG_OP_DELIM | set("[")
        NOT_DELIM = LOWLET | set("AN(")

        BACK_DELIM = WHITESPACE | set("(!")
        AYE_NAY_DELIM = WHITESPACE | set("&|!)")
        SCR_DELIM = WHITESPACE | set("!)&,")

        OPENCB_DELIM = WHITESPACE | ALPHANUMERIC | set("}")
        CLOSECB_DELIM = WHITESPACE | set("!=")

        OPENP_DELIM = WHITESPACE | ALPHANUMERIC | set('CDPS()"')
        CLOSEP_DELIM = WHITESPACE | GEN_OP | set(")[!")

        OPENSB_DELIM = WHITESPACE | ALPHANUMERIC | UPLET | set('"[')
        CLOSESB_DELIM = WHITESPACE | UPLET | set("]!,")

        # Delimiter for ':
        COLON_DELIM = WHITESPACE | set("\n") | UPLET

        # Delimiter for '@'
        AT_DELIM = LOWLET

    # Return everything
        return {
            "LOWLET": LOWLET,
            "UPLET": UPLET,
            "DIGIT": DIGIT,
            "ALPHANUMERIC": ALPHANUMERIC,
            "ASCII": ASCII,
            "WHITESPACE": WHITESPACE,
            "ARITH_OP": ARITH_OP,
            "GEN_OP": GEN_OP,
            "UNARY_PREV_SET": UNARY_PREV_SET,
            "ID_DELIM": ID_DELIM,
            "DIGIT_DELIM": DIGIT_DELIM,
            "GEN_OP_DELIM": GEN_OP_DELIM,
            "LOG_OP_DELIM": LOG_OP_DELIM,
            "ASSIGN_DELIM": ASSIGN_DELIM,
            "NOT_DELIM": NOT_DELIM,
            "BACK_DELIM": BACK_DELIM,
            "AYE_NAY_DELIM": AYE_NAY_DELIM,
            "SCR_DELIM": SCR_DELIM,
            "OPENCB_DELIM": OPENCB_DELIM,
            "CLOSECB_DELIM": CLOSECB_DELIM,
            "OPENP_DELIM": OPENP_DELIM,
            "CLOSEP_DELIM": CLOSEP_DELIM,
            "OPENSB_DELIM": OPENSB_DELIM,
            "CLOSESB_DELIM": CLOSESB_DELIM,
            "COLON_DELIM": COLON_DELIM,
            "AT_DELIM": AT_DELIM,
        }