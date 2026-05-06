#!/usr/bin/env python3
import argparse
import sys
from modules.generators import FakePersonGenerator, PasswordGenerator
from modules.crypto import HashTool, CryptoTool
from modules.network import NetworkScanner, WebTester
from modules.system import SystemInfo

def cmd_fake_person(args):
    gen = FakePersonGenerator()
    gender = args.gender if args.gender in ['male', 'female'] else None
    person = gen.create(gender)
    for k, v in person.items():
        print(f"{k}: {v}")

def cmd_password(args):
    gen = PasswordGenerator()
    password = gen.generate(args.length, args.upper, args.digits, args.special)
    entropy = CryptoTool.calculate_entropy(args.length, 
        26 + (26 if args.upper else 0) + (10 if args.digits else 0) + (20 if args.special else 0))
    print(f"Пароль: {password}")
    print(f"Энтропия: {entropy:.1f} бит")

def cmd_hash(args):
    hashes = HashTool.generate(args.text)
    for algo, value in hashes.items():
        print(f"{algo.upper()}: {value}")

def cmd_ip(args):
    import asyncio
    data = asyncio.run(NetworkScanner.ip_lookup(args.ip))
    if data.get('status') == 'success':
        print(f"IP: {data['query']}")
        print(f"Страна: {data['country']}")
        print(f"Город: {data['city']}")
        print(f"Провайдер: {data['isp']}")
    else:
        print("IP не найден")

def main():
    parser = argparse.ArgumentParser(description='Hack Tool CLI')
    subparsers = parser.add_subparsers(dest='command')
    
    person_parser = subparsers.add_parser('person', help='Создать фейковую личность')
    person_parser.add_argument('--gender', choices=['male', 'female'], help='Пол')
    
    pass_parser = subparsers.add_parser('password', help='Сгенерировать пароль')
    pass_parser.add_argument('--length', type=int, default=16, help='Длина')
    pass_parser.add_argument('--upper', action='store_true', default=True, help='Заглавные буквы')
    pass_parser.add_argument('--digits', action='store_true', default=True, help='Цифры')
    pass_parser.add_argument('--special', action='store_true', default=True, help='Спецсимволы')
    
    hash_parser = subparsers.add_parser('hash', help='Сгенерировать хеш')
    hash_parser.add_argument('--text', required=True, help='Текст')
    
    ip_parser = subparsers.add_parser('ip', help='IP Lookup')
    ip_parser.add_argument('--ip', required=True, help='IP адрес')
    
    args = parser.parse_args()
    
    if args.command == 'person':
        cmd_fake_person(args)
    elif args.command == 'password':
        cmd_password(args)
    elif args.command == 'hash':
        cmd_hash(args)
    elif args.command == 'ip':
        cmd_ip(args)
    else:
        parser.print_help()

if __name__ == "__main__":
    main()