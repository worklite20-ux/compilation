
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

    # Initialize line and column
    line = 1
    column = 1

    # Create one regular expression
    pattern = "|".join(
        f"(?P<{name}>{regex})"
        for name, regex in TOKEN_SPECIFICATION
    )

    # Read the source code
    for match in re.finditer(pattern, source_code):

        token_type = match.lastgroup
        token_value = match.group()

        # Save current position
        start_line = line
        start_column = column

        # Ignore spaces and new lines
        if token_type == "WHITESPACE":
            pass

        # Check identifiers and keywords
        elif token_type == "IDENTIFIER":
            if token_value in KEYWORDS:
                token_type = "KEYWORD"

            tokens.append((token_type, token_value))

        # Detect invalid characters
        elif token_type == "INVALID":
            print("Lexical error:", repr(token_value),
                  "at line", start_line,
                  "column", start_column)

        else:
            # Store the token
            tokens.append((token_type, token_value))

        # Update line and column
        if "\n" in token_value:
            line += token_value.count("\n")
            column = len(token_value.rsplit("\n", 1)[-1]) + 1
        else:
            column += len(token_value)

    return tokens


# Test the lexical analyzer
source_code = """
int x = 10;
float y = x + 5.5 @;
if (y > 10) {
    y = y - 1;
}
"""

# Display the results
tokens = lexical_analysis(source_code)

for token in tokens:
    print(token)
