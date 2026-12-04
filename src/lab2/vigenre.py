"""Модуль для реализации шифра Виженера."""


def encrypt_vigenere(plaintext: str, keyword: str) -> str:
    """
    Encrypts plaintext using a Vigenere cipher.

    >>> encrypt_vigenere("PYTHON", "A")
    'PYTHON'
    >>> encrypt_vigenere("python", "a")
    'python'
    >>> encrypt_vigenere("ATTACKATDAWN", "LEMON")
    'LXFOPVEFRNHR'
    """
    ciphertext = ""
    keyword = keyword.upper()
    key_index = 0
    
    for char in plaintext:
        if char.isalpha():
            key_char = keyword[key_index % len(keyword)]
            shift = ord(key_char) - ord("A")
            
            base = ord("A") if char.isupper() else ord("a")
            new_code = (ord(char) - base + shift) % 26 + base
            ciphertext += chr(new_code)
            key_index += 1
        else:
            ciphertext += char
            
    return ciphertext


def decrypt_vigenere(ciphertext: str, keyword: str) -> str:
    """
    Decrypts a ciphertext using a Vigenere cipher.

    >>> decrypt_vigenere("PYTHON", "A")
    'PYTHON'
    >>> decrypt_vigenere("python", "a")
    'python'
    >>> decrypt_vigenere("LXFOPVEFRNHR", "LEMON")
    'ATTACKATDAWN'
    """
    plaintext = ""
    keyword = keyword.upper()
    key_index = 0
    
    for char in ciphertext:
        if char.isalpha():
            key_char = keyword[key_index % len(keyword)]
            shift = ord(key_char) - ord("A")
            
            base = ord("A") if char.isupper() else ord("a")
            new_code = (ord(char) - base - shift) % 26 + base
            plaintext += chr(new_code)
            key_index += 1
        else:
            plaintext += char
            
    return plaintext