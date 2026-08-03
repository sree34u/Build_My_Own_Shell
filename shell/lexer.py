def tokenize(command: str) -> list[str]:
    tokens = []
    current = []
    in_single_quote = False

    for char in command:
        if char == "'":
            # Toggle quote mode, but don't include the quote itself
            in_single_quote = not in_single_quote

        elif char.isspace() and not in_single_quote:
            # End of current token
            if current:
                tokens.append("".join(current))
                current = []

        else:
            # Normal character
            current.append(char)

    # Add the last token if there is one
    if current:
        tokens.append("".join(current))

    return tokens
    