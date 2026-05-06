import secrets
import random
from typing import Dict, Set, Optional, List
from faker import Faker
from utils.config import config

fake = Faker('ru_RU')

class FakePersonGenerator:
    def __init__(self):
        self.existing_inns: Set[str] = set()
    
    def generate_unique_inn(self) -> str:
        while True:
            inn = str(fake.random_number(digits=12, fix_len=True))
            if inn not in self.existing_inns:
                self.existing_inns.add(inn)
                return inn
    
    def generate_passport_series(self) -> str:
        return "2222" if secrets.randbelow(10) == 0 else "2223"
    
    def generate_car_number(self) -> str:
        l1 = secrets.choice(config.CAR_LETTERS)
        d1 = str(secrets.randbelow(900) + 100)
        l2 = secrets.choice(config.CAR_LETTERS)
        l3 = secrets.choice(config.CAR_LETTERS)
        d2 = str(secrets.randbelow(90) + 10)
        return f"{l1}{d1}{l2}{l3}{d2}"
    
    def generate_card_number(self) -> str:
        card_type = secrets.choice(['2', '4', '5'])
        return card_type + ''.join(str(secrets.randbelow(10)) for _ in range(15))
    
    def generate_phone(self) -> str:
        return f"+79{secrets.randbelow(90000000) + 10000000}"
    
    def generate_address(self) -> str:
        return fake.address().replace("\n", ", ") + ", " + secrets.choice(config.CITIES)
    
    def create(self, gender: Optional[str] = None) -> Dict[str, str]:
        sex = gender or secrets.choice(['male', 'female'])
        
        if sex == 'male':
            first_name = fake.first_name_male()
            middle_name = fake.middle_name_male()
            last_name = fake.last_name_male()
        else:
            first_name = fake.first_name_female()
            middle_name = fake.middle_name_female()
            last_name = fake.last_name_female()
        
        birth_year = random.randint(1985, 2010)
        birth_month = secrets.randbelow(12) + 1
        birth_day = secrets.randbelow(28) + 1
        
        children_count = secrets.randbelow(4)
        children_map = {0: "нет", 1: "1 ребенок", 2: "2 детей", 3: "3 детей"}
        
        return {
            'Фамилия': last_name,
            'Имя': first_name,
            'Отчество': middle_name,
            'Пол': 'Мужской' if sex == 'male' else 'Женский',
            'Дата рождения': f"{birth_day:02d}.{birth_month:02d}.{birth_year}",
            'Возраст': str(2026 - birth_year),
            'Номер телефона': self.generate_phone(),
            'Email': f"{fake.user_name()}@{secrets.choice(config.EMAIL_DOMAINS)}",
            'ИНН': self.generate_unique_inn(),
            'СНИЛС': f"{secrets.randbelow(900)+100}-{secrets.randbelow(900)+100}-{secrets.randbelow(900)+100} {secrets.randbelow(90)+10}",
            'Паспорт': f"{self.generate_passport_series()} {secrets.randbelow(900000)+100000}",
            'Номер карты': self.generate_card_number(),
            'Адрес': self.generate_address(),
            'Профессия': secrets.choice(config.PROFESSIONS),
            'Дети': children_map[children_count],
            'Семейное положение': secrets.choice(["женат/замужем", "холост/не замужем", "разведен/разведена"]),
            'Группа крови': f"{secrets.choice(['I','II','III','IV'])}{secrets.choice(['+','-'])}",
            'Номер авто': self.generate_car_number(),
        }

class PasswordGenerator:
    def __init__(self):
        self.lowercase = "abcdefghijklmnopqrstuvwxyz"
        self.uppercase = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
        self.digits = "0123456789"
        self.special = "!@#$%^&*()_+-=[]{}|;:,.<>?"
    
    def generate(self, length: int = 16, upper: bool = True, 
                 digits: bool = True, special: bool = True) -> str:
        chars = self.lowercase
        if upper:
            chars += self.uppercase
        if digits:
            chars += self.digits
        if special:
            chars += self.special
        
        return ''.join(secrets.choice(chars) for _ in range(length))