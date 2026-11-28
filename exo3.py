
import re

# List of keywords
KEYWORDS = ["if", "else", "while", "int", "float"]

# Define token patterns
TOKEN_SPECIFICATION = [
    ("NUMBER", r"\d+(\.\d+)?"),
    ("IDENTIFIER", r"[a-zA-Z_][a-zA-Z0-9_]*"),
    ("OPERATOR", r"<=|>=|==|!=|[+\-*/%<>]"),
    ("ASSIGNMENT", r"="),
    ("SEPARATOR", r"[;,(){}]"),
    ("WHITESPACE", r"\s+"),
    ("INVALID", r".")
]

def lexical_analysis(source_code):

    tokens = []

    # Create one regular expression
    pattern = "|".join(
        f"(?P<{name}>{regex})"
        for name, regex in TOKEN_SPECIFICATION
    )

    # Read the source code
    for match in re.finditer(pattern, source_code):

        token_type = match.lastgroup
        token_value = match.group()

        # Ignore spaces and new lines
        if token_type == "WHITESPACE":
            continue

        # Check identifiers and keywords
        if token_type == "IDENTIFIER":
            if token_value in KEYWORDS:
                token_type = "KEYWORD"

        # Detect invalid characters
        if token_type == "INVALID":
            print("Lexical error:", token_value)
            continue

        # Store the token
        tokens.append((token_type, token_value))

    return tokens


# Test the lexical analyzer
source_code = """
int x = 10;
float y = x + 5.5;
if (y > 10) {
    y = y - 1;
}
"""

# Display the results
tokens = lexical_analysis(source_code)

for token in tokens:
    print(token)
