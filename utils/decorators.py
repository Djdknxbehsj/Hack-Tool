import functools
import time
from typing import Callable, Any
from utils.logger import logger

def handle_errors(func: Callable) -> Callable:
    @functools.wraps(func)
    def wrapper(*args, **kwargs) -> Any:
        try:
            return func(*args, **kwargs)
        except ValueError as e:
            logger.error(f"Ошибка значения в {func.__name__}: {e}")
            return None
        except FileNotFoundError as e:
            logger.error(f"Файл не найден в {func.__name__}: {e}")
            return None
        except Exception as e:
            logger.error(f"Непредвиденная ошибка в {func.__name__}: {e}")
            return None
    return wrapper

def measure_time(func: Callable) -> Callable:
    @functools.wraps(func)
    def wrapper(*args, **kwargs) -> Any:
        start = time.time()
        result = func(*args, **kwargs)
        elapsed = time.time() - start
        logger.info(f"{func.__name__} выполнен за {elapsed:.2f}с")
        return result
    return wrapper