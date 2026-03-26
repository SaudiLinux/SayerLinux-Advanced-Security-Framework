from colorama import Fore, Style, init

init(autoreset=True)

LOGO = f"""
{Fore.CYAN}    ███████╗ █████╗ ██╗   ██╗███████╗██████╗ 
{Fore.CYAN}    ██╔════╝██╔══██╗╚██╗ ██╔╝██╔════╝██╔══██╗
{Fore.BLUE}    ███████╗███████║ ╚████╔╝ █████╗  ██████╔╝
{Fore.BLUE}    ╚════██║██╔══██║  ╚██╔╝  ██╔══╝  ██╔══██╗
{Fore.WHITE}    ███████║██║  ██║   ██║   ███████╗██║  ██║
{Fore.WHITE}    ╚══════╝╚═╝  ╚═╝   ╚═╝   ╚══════╝╚═╝  ╚═╝
{Fore.YELLOW}    >>> SAYERLINUX ADVANCED SECURITY FRAMEWORK <<<
{Fore.GREEN}    [Mbr: SayerLinux] | [Mail: mailto:SayerLinux1@gmail.com]
"""

def print_status(msg, type="info"):
    colors = {"info": Fore.BLUE, "success": Fore.GREEN, "warn": Fore.YELLOW, "crit": Fore.RED}
    symbol = {"info": "[*]", "success": "[+]", "warn": "[!]", "crit": "[X]"}
    print(f"{colors.get(type, Fore.WHITE)}{symbol.get(type, '')} {msg}")