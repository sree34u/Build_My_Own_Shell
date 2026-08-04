import sys
import os
import subprocess
from shell.lexer import tokenize

BUILTINS = {"echo", "exit", "type", "pwd", "cd"}

def find_executable(command):
    path = os.environ.get("PATH", "")
    directories = path.split(os.pathsep)

    for directory in directories:
        if not directory: 
            continue
        full_path = os.path.join(directory, command)
        if os.path.isfile(full_path) and os.access(full_path, os.X_OK):
            return full_path
    return None

def main():
        while True:
            command = input("$ ")

            if not command.strip():
                continue

            parts = tokenize(command)
            cmd = parts[0]
            args = parts[1:] 

            if cmd == "exit":
                break

            elif cmd == "echo":
                print(" ".join(args))
            
            elif cmd == "pwd":
                current_dir = os.getcwd()
                print(current_dir)

            elif cmd == "cd":
                if args:
                    target_dir = args[0]
                    if target_dir == "~" or target_dir.startswith("~/"):
                        home = os.environ.get("HOME", "/")
                        target_dir = target_dir.replace("~", home, 1)
                    try:
                        os.chdir(target_dir)
                    except FileNotFoundError:
                        print(f"cd: {args[0]}: No such file or directory")
                    except PermissionError:
                        print(f"cd: {args[0]}: Permission denied")
                else:
                    home = os.environ.get("HOME", "/")
                    os.chdir(home)

                
            elif cmd == "type":        
                if not args:
                    continue

                target = args[0]

                if target in BUILTINS:
                    print(f"{target} is a shell builtin")
                else:
                    location = find_executable(target)

                    if location:
                        print(f"{target} is {location}")
                    else:
                        print(f"{target}: not found")                
            else: 
                location = find_executable(cmd)

                if location:
                    subprocess.run([location, *args])
                else:
                    print(f"{cmd}: command not found")

                    

if __name__ == "__main__":
    main()
