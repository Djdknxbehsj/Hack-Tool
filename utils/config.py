from dataclasses import dataclass, field
from typing import List, Dict, Any

@dataclass
class Config:
    CAR_LETTERS: List[str] = field(default_factory=lambda: [
        'А', 'В', 'Е', 'К', 'М', 'Н', 'О', 'Р', 'С', 'Т', 'У', 'Х'
    ])
    
    CITIES: List[str] = field(default_factory=lambda: [
        "Москва", "Санкт-Петербург", "Новосибирск", "Екатеринбург", "Казань",
        "Нижний Новгород", "Челябинск", "Самара", "Омск", "Ростов-на-Дону",
        "Уфа", "Волгоград", "Пермь", "Красноярск", "Воронеж"
    ])
    
    EMAIL_DOMAINS: List[str] = field(default_factory=lambda: [
        'gmail.com', 'mail.ru', 'yandex.ru', 'protonmail.com', 'bk.ru'
    ])
    
    PROFESSIONS: List[str] = field(default_factory=lambda: [
        "инженер", "менеджер", "бухгалтер", "программист", "врач",
        "учитель", "строитель", "водитель", "продавец", "юрист",
        "дизайнер", "маркетолог", "аналитик", "охранник", "предприниматель"
    ])
    
    COMMON_PASSWORDS: List[str] = field(default_factory=lambda: [
        "password", "123456", "12345678", "qwerty", "abc123",
        "monkey", "1234567", "letmein", "trustno", "dragon",
        "baseball", "iloveyou", "master", "sunshine", "ashley",
        "bailey", "shadow", "123123", "654321", "superman",
        "qazwsx", "michael", "football", "admin", "root",
        "toor", "kali", "hacker", "hacked", "exploit"
    ])
    
    CAR_LETTERS_ALL: List[str] = field(default_factory=lambda: [
        'А', 'В', 'Е', 'К', 'М', 'Н', 'О', 'Р', 'С', 'Т', 'У', 'Х'
    ])

config = Config()