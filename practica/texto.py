"""Funciones pequeñas de texto para practicar con Xipe."""


def saludar(nombre: str) -> str:
    """Devuelve un saludo para `nombre`, sin espacios sobrantes."""
    return f"Hola, {nombre.strip()}!"

VOCALES = "aeiouáéíóúüAEIOUÁÉÍÓÚÜ"


def contar_vocales(texto: str) -> int:
    """Devuelve cuántas vocales (sin contar la `y`) tiene `texto`."""
    return sum(1 for letra in texto if letra in VOCALES)
