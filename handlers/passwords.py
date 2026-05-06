from colorama import Fore
from modules.generators import PasswordGenerator
from modules.crypto import CryptoTool
from modules.system import SystemInfo

class PasswordHandler:
    def __init__(self):
        self.generator = PasswordGenerator()
    
    def handle(self):
        SystemInfo.clear_screen()
        print(Fore.CYAN + "[*] Генератор паролей\n")
        
        try:
            length = int(input(Fore.MAGENTA + "Длина пароля: ") or "16")
            if length < 4:
                length = 16
        except ValueError:
            length = 16
        
        use_upper = input(Fore.MAGENTA + "Заглавные буквы? (y/n): ").lower() == 'y'
        use_digits = input(Fore.MAGENTA + "Цифры? (y/n): ").lower() == 'y'
        use_special = input(Fore.MAGENTA + "Спецсимволы? (y/n): ").lower() == 'y'
        
        password = self.generator.generate(length, use_upper, use_digits, use_special)
        chars_count = 26 + (26 if use_upper else 0) + (10 if use_digits else 0) + (20 if use_special else 0)
        entropy = CryptoTool.calculate_entropy(length, chars_count)
        
        if entropy < 40:
            strength, color = "Слабый", Fore.RED
        elif entropy < 80:
            strength, color = "Средний", Fore.YELLOW
        else:
            strength, color = "Сильный", Fore.GREEN
        
        print(color + f"\n[✓] Пароль: {password}")
        print(color + f"[✓] Надежность: {strength} (энтропия: {entropy:.1f} бит)")