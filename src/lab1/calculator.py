"""Модуль калькулятора для выполнения базовых арифметических операций"""


def add(first_number: float, second_number: float) -> float:
    """Возвращение результата"""
    return first_number + second_number


def subtract(first_number: float, second_number: float) -> float:
    """Возвращение результата"""
    return first_number - second_number


def multiply(first_number: float, second_number: float) -> float:
    """Возвращение результата"""
    return first_number * second_number


def divide(first_number: float, second_number: float) -> float:
    """Деление на 0 запрещено"""
    if second_number == 0:
        raise ValueError("На ноль делить нельзя!")
    """Возвращение результата"""
    return first_number / second_number
