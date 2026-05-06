import platform
import os
import secrets
import subprocess
import zipfile
import time
from typing import Dict, List

class SystemInfo:
    @staticmethod
    def get() -> Dict[str, str]:
        return {
            'ОС': platform.system(),
            'Версия ОС': platform.version(),
            'Архитектура': platform.architecture()[0],
            'Процессор': platform.processor(),
            'Имя узла': platform.node(),
            'Python': platform.python_version()
        }
    
    @staticmethod
    def generate_mac(count: int = 5) -> List[str]:
        return [':'.join(f'{secrets.randbelow(256):02x}' for _ in range(6)).upper() 
                for _ in range(count)]
    
    @staticmethod
    def clear_screen():
        os.system('cls' if os.name == 'nt' else 'clear')

class WiFiTool:
    @staticmethod
    def extract_passwords() -> dict:
        if os.name != 'nt':
            return {'success': False, 'error': 'Только Windows'}
        
        try:
            result = subprocess.run(
                ['netsh', 'wlan', 'show', 'profiles'],
                capture_output=True, text=True, encoding='cp866'
            )
            
            profiles = [
                l.split(':')[1].strip() 
                for l in result.stdout.split('\n') 
                if 'Все профили пользователей' in l
            ]
            
            networks = []
            for profile in profiles:
                r = subprocess.run(
                    ['netsh', 'wlan', 'show', 'profile', profile, 'key=clear'],
                    capture_output=True, text=True, encoding='cp866'
                )
                for line in r.stdout.split('\n'):
                    if 'Содержимое ключа' in line:
                        networks.append((profile, line.split(':')[1].strip()))
                        break
            
            return {'success': True, 'networks': networks, 'count': len(profiles)}
        except Exception as e:
            return {'success': False, 'error': str(e)}

class ZipCracker:
    @staticmethod
    def crack(zip_path: str, wordlist_path: str) -> dict:
        if not os.path.exists(zip_path):
            return {'found': False, 'error': 'ZIP не найден'}
        if not os.path.exists(wordlist_path):
            return {'found': False, 'error': 'Словарь не найден'}
        
        try:
            with open(wordlist_path, 'r', encoding='utf-8', errors='ignore') as f:
                passwords = [l.strip() for l in f if l.strip()]
            
            start_time = time.time()
            
            with zipfile.ZipFile(zip_path, 'r') as zf:
                for i, pwd in enumerate(passwords):
                    try:
                        zf.extractall(pwd=pwd.encode())
                        extracted_dir = os.path.splitext(zip_path)[0]
                        os.makedirs(extracted_dir, exist_ok=True)
                        zf.extractall(extracted_dir, pwd=pwd.encode())
                        
                        return {
                            'found': True,
                            'password': pwd,
                            'attempts': i + 1,
                            'time': time.time() - start_time,
                            'extracted': extracted_dir
                        }
                    except (RuntimeError, zipfile.BadZipFile):
                        pass
                    except Exception:
                        pass
            
            return {
                'found': False,
                'attempts': len(passwords),
                'time': time.time() - start_time
            }
        except Exception as e:
            return {'found': False, 'error': str(e)}