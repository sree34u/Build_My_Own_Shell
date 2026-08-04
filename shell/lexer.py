def tokenize(command: str) -> list[str]:
    tokens = []
    current = []

    in_single_quote = False
    in_double_quote = False

    escape_outside = False
    escape_double = False

    for char in command:

        # Previous character was '\' outside quotes
        if escape_outside:
            current.append(char)
            escape_outside = False
            continue

        # Previous character was '\' inside double quotes
        if escape_double:
            if char in ['"', "\\"]:
                current.append(char)
            else:
                # Backslash is preserved for all other characters
                current.append("\\")
                current.append(char)

            escape_double = False
            continue

        # Start escape outside quotes
        if char == "\\" and not in_single_quote and not in_double_quote:
            escape_outside = True
            continue

        # Start escape inside double quotes
        if char == "\\" and in_double_quote:
            escape_double = True
            continue

        # Toggle single quotes
        if char == "'" and not in_double_quote:
            in_single_quote = not in_single_quote
            continue

        # Toggle double quotes
        if char == '"' and not in_single_quote:
            in_double_quote = not in_double_quote
            continue

        # Token separator
        if char.isspace() and not in_single_quote and not in_double_quote:
            if current:
                tokens.append("".join(current))
                current = []
            continue

        # Ordinary character
        current.append(char)

    # Handle dangling backslashes
    if escape_outside:
        current.append("\\")

    if escape_double:
        current.append("\\")

    if current:
        tokens.append("".join(current))

    return tokens