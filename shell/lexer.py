def tokenize(command: str) -> list[str]:
    tokens = []
    current = []

    in_single_quote = False
    in_double_quote = False
    escape_next = False
    

    for char in command:
        if escape_next:
            current.append(char)
            escape_next = False

        elif char == "\\" and not in_single_quote and not in_double_quote:
            escape_next = True

        elif char == "'" and not in_double_quote:
            in_single_quote = not in_single_quote

        elif char == '"' and not in_single_quote:
            in_double_quote = not in_double_quote

        elif char.isspace() and not in_single_quote and not in_double_quote:
            if current:
                tokens.append("".join(current))
                current = []

        else:
            current.append(char)

    if current:
        tokens.append("".join(current))

    return tokens
    