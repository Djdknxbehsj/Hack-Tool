import socket
import time
import requests
from concurrent.futures import ThreadPoolExecutor
from typing import List, Tuple, Optional

class NetworkScanner:
    @staticmethod
    def ip_lookup(ip: str) -> dict:
        try:
            response = requests.get(f"http://ip-api.com/json/{ip}", timeout=5)
            return response.json()
        except Exception:
            return {'status': 'error'}
    
    @staticmethod
    def port_scan(host: str, start: int = 1, end: int = 1024, timeout: float = 0.5) -> List[Tuple[int, str]]:
        try:
            ip = socket.gethostbyname(host)
        except socket.gaierror:
            return []
        
        def check(p):
            try:
                with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
                    s.settimeout(timeout)
                    if s.connect_ex((ip, p)) == 0:
                        try:
                            svc = socket.getservbyport(p)
                        except:
                            svc = "unknown"
                        return (p, svc)
            except:
                pass
            return None
        
        with ThreadPoolExecutor(max_workers=50) as ex:
            return [r for r in ex.map(check, range(start, end + 1)) if r]
    
    @staticmethod
    def dns_lookup(domain: str) -> dict:
        try:
            result = socket.getaddrinfo(domain, None)
            ips = list(set(i[4][0] for i in result))
            return {'found': True, 'ips': ips}
        except:
            return {'found': False}
    
    @staticmethod
    def subdomain_scan(domain: str) -> List[Tuple[str, str]]:
        subs = ["www", "mail", "ftp", "admin", "vpn", "api", "dev", "cdn", "mysql"]
        
        def check(s):
            try:
                return (f"{s}.{domain}", socket.gethostbyname(f"{s}.{domain}"))
            except:
                pass
            return None
        
        with ThreadPoolExecutor(max_workers=10) as ex:
            return [r for r in ex.map(check, subs) if r]

class WebTester:
    @staticmethod
    def directory_bruteforce(url: str) -> List[Tuple[str, int, int]]:
        if not url.startswith('http'):
            url = 'http://' + url
        dirs = ["admin", "backup", "uploads", "login", "wp-admin", "phpmyadmin", ".git", ".env", "api", "test"]
        found = []
        for d in dirs:
            try:
                r = requests.get(f"{url.rstrip('/')}/{d}", timeout=3, allow_redirects=False)
                if r.status_code in [200, 301, 302, 403]:
                    found.append((f"{url.rstrip('/')}/{d}", r.status_code, len(r.content)))
            except:
                pass
        return found
    
    @staticmethod
    def html_extract(url: str) -> dict:
        try:
            r = requests.get(url, timeout=10)
            return {
                'success': True,
                'status': r.status_code,
                'size': len(r.content),
                'text': r.text[:500]
            }
        except Exception as e:
            return {'success': False, 'error': str(e)}
    
    @staticmethod
    def sql_injection_test(url: str, param: str) -> List[Tuple[str, bool]]:
        payloads = ["'", "''", "' OR '1'='1", "' OR 1=1--", '" OR 1=1--']
        results = []
        for payload in payloads:
            try:
                test_url = f"{url}?{param}={requests.utils.quote(payload)}"
                r = requests.get(test_url, timeout=5)
                indicators = ["SQL syntax", "mysql_fetch", "ORA-", "PostgreSQL", "SQLite", "unclosed quotation"]
                vuln = any(ind.lower() in r.text.lower() for ind in indicators)
                results.append((payload, vuln))
            except:
                results.append((payload, False))
            time.sleep(0.1)
        return results