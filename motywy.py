from colorama import Fore, Style, init
init(autoreset=True)
class Motyw:
    NAGLOWEK = Fore.BLUE + Style.BRIGHT
    WYNIK = Fore.GREEN + Style.BRIGHT
    BLAD = Fore.RED + Style.BRIGHT
    INFO = Fore.YELLOW + Style.BRIGHT
    RESET = Style.RESET_ALL