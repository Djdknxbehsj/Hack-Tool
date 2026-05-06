from colorama import Fore
import asyncio
from modules.network import NetworkScanner, WebTester
from modules.system import SystemInfo

class NetworkToolsHandler:
    def handle_ip_lookup(self):
        SystemInfo.clear_screen()
        ip = input(Fore.MAGENTA + "Введите IP-адрес: ").strip()
        data = asyncio.run(NetworkScanner.ip_lookup(ip))
        if data.get('status') == 'success':
            print(Fore.GREEN + f"\n[✓] IP: {data['query']}")
            print(Fore.GREEN + f"[✓] Страна: {data['country']}")
            print(Fore.GREEN + f"[✓] Город: {data['city']}")
            print(Fore.GREEN + f"[✓] Провайдер: {data['isp']}")
            print(Fore.GREEN + f"[✓] Координаты: {data['lat']}, {data['lon']}")
        else:
            print(Fore.RED + "[!] IP не найден")
    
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
    
    def handle_dir_bruteforce(self):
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
    
    def handle_html_extract(self):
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
    
    def handle_sql_injection(self):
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