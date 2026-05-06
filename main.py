#!/usr/bin/env python3
from colorama import Fore, init
from pystyle import Colors, Colorate, Center

from modules.generators import FakePersonGenerator, PasswordGenerator
from modules.crypto import HashTool, CryptoTool
from modules.network import NetworkScanner, WebTester
from modules.system import SystemInfo, WiFiTool, ZipCracker
from handlers.menu import MenuHandler

init(autoreset=True)

BANNER = Colorate.Horizontal(Colors.red_to_purple, Center.XCenter("""
██╗  ██╗ █████╗  ██████╗██╗  ██╗    ████████╗ ██████╗  ██████╗ ██╗
██║  ██║██╔══██╗██╔════╝██║ ██╔╝    ╚══██╔══╝██╔═══██╗██╔═══██╗██║
███████║███████║██║     █████╔╝        ██║   ██║   ██║██║   ██║██║
██╔══██║██╔══██║██║     ██╔═██╗        ██║   ██║   ██║██║   ██║██║
██║  ██║██║  ██║╚██████╗██║  ██╗       ██║   ╚██████╔╝╚██████╔╝███████╗
╚═╝  ╚═╝╚═╝  ╚═╝ ╚═════╝╚═╝  ╚═╝       ╚═╝    ╚═════╝  ╚═════╝ ╚══════╝
"""))

class HackToolApp:
    def __init__(self):
        self.person_gen = FakePersonGenerator()
        self.password_gen = PasswordGenerator()
        self.menu = MenuHandler()
    
    def run(self):
        import sys
        import time
        
        while True:
            SystemInfo.clear_screen()
            print(BANNER)
            self.menu.display()
            
            choice = input(Fore.MAGENTA + "\n> Выберите пункт: ").strip()
            
            if choice == '0':
                SystemInfo.clear_screen()
                print(Fore.RED + "[!] Выход...")
                sys.exit(0)
            
            handler = self.menu.get_handler(choice)
            if handler:
                handler()
            else:
                print(Fore.RED + "[!] Неверный выбор")
                time.sleep(1)

if __name__ == "__main__":
    app = HackToolApp()
    try:
        app.run()
    except KeyboardInterrupt:
        SystemInfo.clear_screen()
        print(Fore.RED + "\n[!] Прервано пользователем")
        sys.exit(0)