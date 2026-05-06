from typing import Dict, Callable, Optional
from colorama import Fore
import time
import os
import csv
import math

from modules.generators import FakePersonGenerator, PasswordGenerator
from modules.crypto import HashTool, CryptoTool
from modules.network import NetworkScanner, WebTester
from modules.system import SystemInfo, WiFiTool, ZipCracker
from utils.config import config

class MenuHandler:
    def __init__(self):
        self.person_gen = FakePersonGenerator()
        self.password_gen = PasswordGenerator()
        self.menu_items = self._build_menu()
    
    def _build_menu(self) -> Dict[str, tuple]:
        return {
            '1':  ("Создать фейкового человека", self.handle_fake_person),
            '2':  ("Создать фейковую базу данных", self.handle_fake_database),
            '3':  ("Генератор паролей", self.handle_password),
            '4':  ("Генератор хешей", self.handle_hash),
            '5':  ("Brute Force Hash Cracker", self.handle_hash_crack),
            '6':  ("XOR Encrypt/Decrypt", self.handle_xor),
            '7':  ("Base64 Encoder/Decoder", self.handle_base64),
            '8':  ("IP Lookup", self.handle_ip),
            '9':  ("Сканер портов", self.handle_port_scan),
            '10': ("DNS Lookup", self.handle_dns),
            '11': ("Subdomain Scanner", self.handle_subdomain),
            '12': ("Directory Bruteforce", self.handle_dir_bf),
            '13': ("HTML Source Extractor", self.handle_html),
            '14': ("SQL Injection Tester", self.handle_sqli),
            '15': ("Информация о системе", self.handle_sysinfo),
            '16': ("Генератор MAC-адресов", self.handle_mac),
            '17': ("WiFi Password Extractor", self.handle_wifi),
            '18': ("ZIP Password Cracker", self.handle_zip),
        }
    
    def display(self):
        print(Fore.RED + "\n" + "═" * 50)
        print(Fore.YELLOW + "  HACK TOOL v5.0 - PROFESSIONAL EDITION")
        print(Fore.RED + "═" * 50)
        
        categories = {
            "Генерация данных": ['1', '2'],
            "Криптография и пароли": ['3', '4', '5', '6', '7'],
            "Сетевая разведка": ['8', '9', '10', '11', '12', '13'],
            "Веб-атаки": ['14'],
            "Система": ['15', '16', '17', '18']
        }
        
        for category, keys in categories.items():
            print(Fore.WHITE + f"\n  {category}:")
            for k in keys:
                print(f"  [{k}] {self.menu_items[k][0]}")
        
        print(Fore.WHITE + "\n  [0]  Выход")
        print(Fore.RED + "═" * 50)
    
    def get_handler(self, choice: str) -> Optional[Callable]:
        if choice in self.menu_items:
            return self.menu_items[choice][1]
        return None
    
    def _press_enter(self):
        input(Fore.YELLOW + "\n[!] Нажмите Enter для возврата в меню...")
    
    def handle_fake_person(self):
        SystemInfo.clear_screen()
        print(Fore.CYAN + "[*] Генерация фейковой личности\n")
        print(Fore.MAGENTA + "Выберите пол (1 - Мужской, 2 - Женский): ")
        choice = input().strip()
        gender = 'male' if choice == '1' else 'female' if choice == '2' else None
        
        person = self.person_gen.create(gender)
        
        print(Fore.GREEN + "\n=== Сгенерированная личность ===\n")
        for key, value in person.items():
            time.sleep(0.03)
            print(Fore.YELLOW + f"{key}: {Fore.WHITE}{value}")
        self._press_enter()
    
    def handle_fake_database(self):
        SystemInfo.clear_screen()
        print(Fore.CYAN + "[*] Генерация фейковой базы данных\n")
        
        try:
            size_mb = float(input(Fore.MAGENTA + "Размер в МБ: ") or "10")
        except ValueError:
            size_mb = 10
        
        count = math.ceil(size_mb * 2000)
        filename = input(Fore.MAGENTA + "Имя файла: ").strip() or "fake_db"
        filename += ".csv"
        
        fieldnames = [
            'Фамилия', 'Имя', 'Отчество', 'Пол', 'Дата рождения', 'Возраст',
            'Номер телефона', 'Email', 'ИНН', 'СНИЛС', 'Паспорт', 'Номер карты',
            'Адрес', 'Профессия', 'Дети', 'Семейное положение',
            'Группа крови', 'Номер авто'
        ]
        
        start_time = time.time()
        
        with open(filename, 'w', newline='', encoding='utf-8') as f:
            writer = csv.DictWriter(f, fieldnames=fieldnames)
            writer.writeheader()
            
            for i in range(count):
                gen = FakePersonGenerator()
                person = gen.create()
                writer.writerow({k: v for k, v in person.items() if k in fieldnames})
                
                if (i+1) % max(1, count//10) == 0:
                    pct = (i+1)/count*100
                    bar = '█' * int(pct//2) + '░' * (50 - int(pct//2))
                    elapsed = time.time() - start_time
                    speed = (i+1)/elapsed if elapsed > 0 else 0
                    eta = (count-i-1)/speed if speed > 0 else 0
                    print(Fore.GREEN + f"\r[{bar}] {pct:.0f}% | {i+1}/{count} | ETA: {eta:.0f}с", end='')
        
        elapsed = time.time() - start_time
        file_size = os.path.getsize(filename) / (1024*1024)
        
        print(Fore.CYAN + f"\n\n[✓] Файл: {filename} | Размер: {file_size:.2f} МБ | Время: {elapsed:.0f}с")
        self._press_enter()
    
    def handle_password(self):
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
        
        password = self.password_gen.generate(length, use_upper, use_digits, use_special)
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
        self._press_enter()
    
    def handle_hash(self):
        SystemInfo.clear_screen()
        print(Fore.CYAN + "[*] Генератор хешей\n")
        text = input(Fore.MAGENTA + "Введите текст: ")
        if not text:
            return
        hashes = HashTool.generate(text)
        for algo in ['md5', 'sha1', 'sha256', 'sha512']:
            print(Fore.GREEN + f"[✓] {algo.upper()}: {Fore.WHITE}{hashes[algo]}")
        self._press_enter()
    
    def handle_hash_crack(self):
        SystemInfo.clear_screen()
        print(Fore.CYAN + "[*] Brute Force Hash Cracker\n")
        hash_val = input(Fore.MAGENTA + "Введите хеш: ").strip().lower()
        hash_type = input(Fore.MAGENTA + "Тип хеша (md5/sha1/sha256): ").strip().lower()
        
        wordlist_path = input(Fore.MAGENTA + "Путь к словарю (Enter для встроенного): ").strip()
        
        if wordlist_path:
            try:
                with open(wordlist_path, 'r', encoding='utf-8', errors='ignore') as f:
                    wordlist = [l.strip() for l in f if l.strip()]
            except FileNotFoundError:
                print(Fore.RED + "[!] Файл не найден")
                self._press_enter()
                return
        else:
            wordlist = config.COMMON_PASSWORDS
        
        result = HashTool.crack(hash_val, hash_type, wordlist)
        
        if result['found']:
            print(Fore.GREEN + f"\n[✓] ПАРОЛЬ НАЙДЕН: {result['password']}")
            print(Fore.GREEN + f"[✓] Времени: {result['time']:.2f} сек")
            print(Fore.GREEN + f"[✓] Проверено: {result['attempts']}")
        else:
            print(Fore.RED + f"\n[!] Не найден (проверено {result.get('attempts', 0)} за {result.get('time', 0):.1f}с)")
        self._press_enter()
    
    def handle_xor(self):
        SystemInfo.clear_screen()
        print(Fore.CYAN + "[*] XOR Encrypt/Decrypt\n")
        print(Fore.WHITE + "[1] Зашифровать\n[2] Расшифровать")
        choice = input(Fore.MAGENTA + "\n> ").strip()
        text = input(Fore.MAGENTA + "Текст: ")
        key = input(Fore.MAGENTA + "Ключ: ")
        
        result = CryptoTool.xor(text, key)
        if choice == '1':
            encoded = CryptoTool.base64_encode(result)
            print(Fore.GREEN + f"\n[✓] Зашифровано (Base64): {encoded}")
        else:
            try:
                decoded = CryptoTool.base64_decode(text)
                result = CryptoTool.xor(decoded, key)
            except Exception:
                pass
            print(Fore.GREEN + f"\n[✓] Результат: {result}")
        self._press_enter()
    
    def handle_base64(self):
        SystemInfo.clear_screen()
        print(Fore.CYAN + "[*] Base64 Encoder/Decoder\n")
        print(Fore.WHITE + "[1] Encode\n[2] Decode\n[3] Multi-Encode")
        choice = input(Fore.MAGENTA + "\n> ").strip()
        text = input(Fore.MAGENTA + "Текст: ")
        
        if choice == '1':
            print(Fore.GREEN + f"\n[✓] Encoded: {CryptoTool.base64_encode(text)}")
        elif choice == '2':
            try:
                print(Fore.GREEN + f"\n[✓] Decoded: {CryptoTool.base64_decode(text)}")
            except Exception:
                print(Fore.RED + "[!] Ошибка декодирования")
        elif choice == '3':
            try:
                n = int(input(Fore.MAGENTA + "Сколько раз: ") or "3")
            except ValueError:
                n = 3
            encoded = text
            for i in range(n):
                encoded = CryptoTool.base64_encode(encoded)
                print(Fore.YELLOW + f"[{i+1}] {encoded[:50]}...")
            print(Fore.GREEN + f"\n[✓] Final: {encoded}")
        self._press_enter()
    
    def handle_ip(self):
        SystemInfo.clear_screen()
        ip = input(Fore.MAGENTA + "Введите IP-адрес: ").strip()
        if not ip:
            return
        data = NetworkScanner.ip_lookup(ip)
        if data.get('status') == 'success':
            print(Fore.GREEN + f"\n[✓] IP: {data['query']}")
            print(Fore.GREEN + f"[✓] Страна: {data['country']}")
            print(Fore.GREEN + f"[✓] Город: {data['city']}")
            print(Fore.GREEN + f"[✓] Провайдер: {data['isp']}")
            print(Fore.GREEN + f"[✓] Координаты: {data['lat']}, {data['lon']}")
        else:
            print(Fore.RED + "[!] IP не найден")
        self._press_enter()
    
    def handle_port_scan(self):
        SystemInfo.clear_screen()
        host = input(Fore.MAGENTA + "Введите IP или домен: ").strip()
        if not host:
            return
        
        try:
            start_port = int(input(Fore.MAGENTA + "Начальный порт: ") or "1")
            end_port = int(input(Fore.MAGENTA + "Конечный порт: ") or "1024")
        except ValueError:
            start_port, end_port = 1, 1024
        
        print(Fore.CYAN + f"\n[*] Сканирование {host}...")
        ports = NetworkScanner.port_scan(host, start_port, end_port)
        
        for port, service in ports:
            print(Fore.GREEN + f"[+] Порт {port} открыт ({service})")
        
        if not ports:
            print(Fore.RED + "[!] Открытых портов не найдено")
        else:
            print(Fore.CYAN + f"\n[✓] Найдено: {len(ports)}")
        self._press_enter()
    
    def handle_dns(self):
        SystemInfo.clear_screen()
        domain = input(Fore.MAGENTA + "Введите домен: ").strip()
        if not domain:
            return
        
        result = NetworkScanner.dns_lookup(domain)
        if result['found']:
            print(Fore.YELLOW + "\n[*] A записи:")
            for ip in result['ips']:
                print(Fore.GREEN + f"    {ip}")
        else:
            print(Fore.RED + "[!] Не найден")
        self._press_enter()
    
    def handle_subdomain(self):
        SystemInfo.clear_screen()
        domain = input(Fore.MAGENTA + "Введите домен: ").strip()
        if not domain:
            return
        
        print(Fore.CYAN + "[*] Сканирование поддоменов...")
        found = NetworkScanner.subdomain_scan(domain)
        for sub, ip in found:
            print(Fore.GREEN + f"[+] {sub} -> {ip}")
        
        if found:
            print(Fore.CYAN + f"\n[✓] Найдено: {len(found)}")
        else:
            print(Fore.RED + "\n[!] Не найдено")
        self._press_enter()
    
    def handle_dir_bf(self):
        SystemInfo.clear_screen()
        url = input(Fore.MAGENTA + "Введите базовый URL: ").strip()
        if not url:
            return
        
        print(Fore.CYAN + "\n[*] Сканирование директорий...")
        found = WebTester.directory_bruteforce(url)
        for path, code, size in found:
            color = Fore.GREEN if code == 200 else Fore.YELLOW
            print(color + f"[+] {path} -> {code} ({size} bytes)")
        
        if found:
            print(Fore.CYAN + f"\n[✓] Найдено: {len(found)}")
        else:
            print(Fore.RED + "\n[!] Ничего не найдено")
        self._press_enter()
    
    def handle_html(self):
        SystemInfo.clear_screen()
        url = input(Fore.MAGENTA + "Введите URL: ").strip()
        if not url:
            return
        
        result = WebTester.html_extract(url)
        if result['success']:
            print(Fore.GREEN + f"\n[✓] Status: {result['status']}")
            print(Fore.GREEN + f"[✓] Размер: {result['size']} bytes")
            print(Fore.WHITE + f"\n[*] Первые 500 символов:\n{result['text']}")
        else:
            print(Fore.RED + f"[!] {result.get('error', 'Ошибка')}")
        self._press_enter()
    
    def handle_sqli(self):
        SystemInfo.clear_screen()
        url = input(Fore.MAGENTA + "Введите URL для теста: ").strip()
        param = input(Fore.MAGENTA + "Имя параметра: ").strip()
        if not url or not param:
            return
        
        print(Fore.CYAN + "\n[*] Тестирование SQL-инъекций...")
        results = WebTester.sql_injection_test(url, param)
        for payload, vuln in results:
            if vuln:
                print(Fore.GREEN + f"[!] УЯЗВИМОСТЬ: {payload}")
            else:
                print(Fore.WHITE + f"[ ] {payload}")
        print(Fore.CYAN + "\n[*] Тестирование завершено")
        self._press_enter()
    
    def handle_sysinfo(self):
        SystemInfo.clear_screen()
        print(Fore.CYAN + "[*] Информация о системе\n")
        for k, v in SystemInfo.get().items():
            print(Fore.YELLOW + f"{k}: {Fore.WHITE}{v}")
        self._press_enter()
    
    def handle_mac(self):
        SystemInfo.clear_screen()
        print(Fore.CYAN + "[*] Генератор MAC-адресов\n")
        for mac in SystemInfo.generate_mac(5):
            print(Fore.GREEN + f"[✓] {mac}")
        self._press_enter()
    
    def handle_wifi(self):
        SystemInfo.clear_screen()
        print(Fore.CYAN + "[*] WiFi Password Extractor\n")
        result = WiFiTool.extract_passwords()
        if result['success']:
            print(Fore.GREEN + f"[✓] Найдено профилей: {result['count']}\n")
            for ssid, pwd in result['networks']:
                print(Fore.GREEN + f"[+] {ssid}: {pwd}")
        else:
            print(Fore.RED + f"[!] {result.get('error', 'Только Windows')}")
        self._press_enter()
    
    def handle_zip(self):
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
        self._press_enter()