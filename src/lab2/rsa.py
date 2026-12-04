"""Модуль для реализации алгоритма шифрования RSA."""

import random
from typing import Tuple


def is_prime(n: int) -> bool:
    """
    Проверяет, является ли число простым.

    >>> is_prime(2)
    True
    >>> is_prime(11)
    True
    >>> is_prime(8)
    False
    """
    if n <= 1:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True


def gcd(a: int, b: int) -> int:
    """
    Находит наибольший общий делитель (НОД) двух чисел.

    >>> gcd(12, 15)
    3
    >>> gcd(3, 7)
    1
    """
    while b != 0:
        a, b = b, a % b
    return a


def multiplicative_inverse(e: int, phi: int) -> int:
    """
    Находит обратное число по модулю (расширенный алгоритм Евклида).

    >>> multiplicative_inverse(7, 40)
    23
    """
    d_old, d_new = 1, 0
    r_old, r_new = e, phi
    
    while r_new != 0:
        quotient = r_old // r_new
        d_old, d_new = d_new, d_old - quotient * d_new
        r_old, r_new = r_new, r_old - quotient * r_new
        
    return d_old % phi


def generate_keypair(p: int, q: int) -> Tuple[Tuple[int, int], Tuple[int, int]]:
    """Генерирует пару ключей (публичный и приватный)."""
    if not (is_prime(p) and is_prime(q)):
        raise ValueError("Both numbers must be prime.")
    elif p == q:
        raise ValueError("p and q cannot be equal")

    # n = pq
    n = p * q

    # phi = (p-1)(q-1)
    phi = (p - 1) * (q - 1)

    # Выбираем e, взаимно простое с phi
    e = random.randrange(1, phi)
    g = gcd(e, phi)
    while g != 1:
        e = random.randrange(1, phi)
        g = gcd(e, phi)

    # Генерируем приватный ключ d
    d = multiplicative_inverse(e, phi)

    # Возвращаем пару ключей
    return ((e, n), (d, n))


def encrypt(pk: Tuple[int, int], plaintext: str) -> list:
    """Шифрует сообщение с помощью публичного ключа."""
    key, n = pk
    cipher = [(ord(char) ** key) % n for char in plaintext]
    return cipher


def decrypt(pk: Tuple[int, int], ciphertext: list) -> str:
    """Расшифровывает сообщение с помощью приватного ключа."""
    key, n = pk
    plain = [chr((char ** key) % n) for char in ciphertext]
    return "".join(plain)