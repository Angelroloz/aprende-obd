# ANSI color constants
CYAN   = "\033[36m"
RED    = "\033[31m"
GREEN  = "\033[32m"
YELLOW = "\033[33m"
BLUE   = "\033[34m"

# Reset color
RESET  = "\033[0m"

def printc(color:str, text:str):
    print(f"{color}{text}{RESET}")