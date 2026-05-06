import hashlib
import base64
import math
import time
from typing import Dict, List, Optional
from utils.logger import logger
from utils.decorators import handle_errors

class HashTool:
    @staticmethod
    def generate(text: str) -> Dict[str, str]:
        return {
            'md5': hashlib.md5(text.encode()).hexdigest(),
            'sha1': hashlib.sha1(text.encode()).hexdigest(),
            'sha256': hashlib.sha256(text.encode()).hexdigest(),
            'sha512': hashlib.sha512(text.encode()).hexdigest()
        }
    
    @staticmethod
    @handle_errors
    def crack(target_hash: str, hash_type: str = 'md5', 
              wordlist: Optional[List[str]] = None) -> Dict:
        if not wordlist:
            from utils.config import config
            wordlist = config.COMMON_PASSWORDS
        
        hash_func = getattr(hashlib, hash_type, None)
        if not hash_func:
            logger.error(f"Неподдерживаемый тип хеша: {hash_type}")
            return {'found': False, 'error': 'Unsupported hash type'}
        
        start_time = time.time()
        for i, password in enumerate(wordlist):
            if hash_func(password.encode()).hexdigest() == target_hash.lower():
                return {
                    'found': True,
                    'password': password,
                    'attempts': i + 1,
                    'time': time.time() - start_time
                }
        
        return {
            'found': False,
            'attempts': len(wordlist),
            'time': time.time() - start_time
        }

class CryptoTool:
    @staticmethod
    def xor(text: str, key: str) -> str:
        return ''.join(chr(ord(c) ^ ord(key[i % len(key)])) for i, c in enumerate(text))
    
    @staticmethod
    def base64_encode(text: str, iterations: int = 1) -> str:
        result = text
        for _ in range(iterations):
            result = base64.b64encode(result.encode()).decode()
        return result
    
    @staticmethod
    def base64_decode(text: str) -> str:
        return base64.b64decode(text).decode()
    
    @staticmethod
    def calculate_entropy(length: int, alphabet_size: int) -> float:
        return length * math.log2(alphabet_size)