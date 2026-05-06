from colorama import Fore
from modules.system import SystemInfo, WiFiTool, ZipCracker

class SystemToolsHandler:
    def handle_sysinfo(self):
        SystemInfo.clear_screen()
        print(Fore.CYAN + "[*] Информация о системе\n")
        for k, v in SystemInfo.get().items():
            print(Fore.YELLOW + f"{k}: {Fore.WHITE}{v}")
    
    def handle_mac_generator(self):
        SystemInfo.clear_screen()
        print(Fore.CYAN + "[*] Генератор MAC-адресов\n")
        for mac in SystemInfo.generate_mac(5):
            print(Fore.GREEN + f"[✓] {mac}")
    
    def handle_wifi_extractor(self):
        SystemInfo.clear_screen()
        print(Fore.CYAN + "[*] WiFi Password Extractor\n")
        result = WiFiTool.extract_passwords()
        if result['success']:
            print(Fore.GREEN + f"[✓] Найдено профилей: {result['count']}\n")
            for ssid, pwd in result['networks']:
                print(Fore.GREEN + f"[+] {ssid}: {pwd}")
        else:
            print(Fore.RED + f"[!] {result.get('error', 'Только Windows')}")
    
    def handle_zip_cracker(self):
        SystemInfo.clear_screen()
        print(Fore.CYAN + "[*] ZIP Password Cracker\n")
        zip_path = input(Fore.MAGENTA + "Путь к ZIP: ").strip()
        wordlist = input(Fore.MAGENTA + "Путь к словарю: ").strip()
        
        result = ZipCracker.crack(zip_path, wordlist)
        if result['found']:
            print(Fore.GREEN + f"\n[✓] ПАРОЛЬ: {result['password']}")
            print(Fore.GREEN + f"[✓] Времени: {result['time']:.2f} сек")
            print(Fore.GREEN + f"[✓] Извлечено в: {result['extracted']}")
        else:
            print(Fore.RED + f"\n[!] {result.get('error', 'Не найден')}")