# Build Your Own Shell (Python)

A Unix-like shell built from scratch in Python to explore how command-line interpreters work under the hood. This project implements core shell functionality such as command parsing, built-in commands, process creation, PATH resolution, redirection, and pipelines while following a modular, extensible design.

## Features

- Interactive Read-Eval-Print Loop (REPL)
- Built-in commands
  - `cd`
  - `pwd`
  - `echo`
  - `exit`
  - `type`
- Execution of external programs
- Executable discovery using the `PATH` environment variable
- Input and output redirection
- Pipelines
- Quoted string handling
- Process creation and management
- Cross-platform Python implementation (primarily developed and tested on Linux)

## Project Structure

```text
.
├── shell/
│   ├── __init__.py
│   ├── main.py
│   ├── lexer.py
│   ├── parser.py
│   ├── executor.py
│   ├── builtins.py
│   └── ...
├── tests/
├── pyproject.toml
├── uv.lock
└── README.md
```

## Technologies Used

- Python 3
- uv
- pytest (for testing)

## Getting Started

### Prerequisites

- Python 3.11+
- uv

### Install `uv`

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

### Clone the Repository

```bash
git clone https://github.com/<your-username>/build-your-own-shell.git
cd build-your-own-shell
```

### Install Dependencies

```bash
uv sync
```

### Run the Shell

```bash
uv run -m shell.main
```

## Example

```text
$ pwd
/home/user/projects

$ echo Hello, World!
Hello, World!

$ ls
README.md  shell  tests

$ type echo
echo is a shell builtin

$ exit
```

## Learning Objectives

This project was built to gain a deeper understanding of:

- Shell architecture and command execution
- Process creation and management
- Environment variables
- File descriptors
- Input/output redirection
- Inter-process communication using pipes
- Parsing and tokenization
- Designing modular Python applications

## Future Improvements

Possible enhancements include:

- Command history
- Auto-completion
- Environment variable expansion
- Wildcard (glob) expansion
- Command substitution
- Background jobs and job control
- Signal handling improvements
- Configuration files and shell aliases

## References

- [CodeCrafters – Shell Challenge](https://app.codecrafters.io/courses/shell/overview)
- [Build Your Own X](https://github.com/codecrafters-io/build-your-own-x#build-your-own-shell)
- [POSIX Shell Command Language](https://pubs.opengroup.org/onlinepubs/9699919799/utilities/V3_chap02.html)

## License

This project is licensed under the MIT License. See the `LICENSE` file for details.