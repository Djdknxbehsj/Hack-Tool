from colorama import Fore
import time
from modules.generators import FakePersonGenerator
from modules.system import SystemInfo

class FakePersonHandler:
    def __init__(self):
        self.generator = FakePersonGenerator()
    
    def handle(self):
        SystemInfo.clear_screen()
        print(Fore.CYAN + "[*] Генерация фейковой личности\n")
        print(Fore.MAGENTA + "Выберите пол (1 - Мужской, 2 - Женский): ")
        choice = input().strip()
        gender = 'male' if choice == '1' else 'female' if choice == '2' else None
        
        person = self.generator.create(gender)
        
        print(Fore.GREEN + "\n=== Сгенерированная личность ===\n")
        for key, value in person.items():
            time.sleep(0.03)
            print(Fore.YELLOW + f"{key}: {Fore.WHITE}{value}")