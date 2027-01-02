"""Funciones pequeñas de texto para practicar con Xipe."""


def saludar(nombre: str) -> str:
    """Devuelve un saludo para `nombre`, sin espacios sobrantes."""
    return f"Hola, {nombre.strip()}!"

VOCALES = "aeiouáéíóúüAEIOUÁÉÍÓÚÜ"


def contar_vocales(texto: str) -> int:
    """Devuelve cuántas vocales (sin contar la `y`) tiene `texto`."""
    return sum(1 for letra in texto if letra in VOCALES)


ACENTOS = str.maketrans(
    "áéíóúüÁÉÍÓÚÜ",
    "aeiouuAEIOUU",
)


def quitar_acentos(texto: str) -> str:
    """Devuelve `texto` sin acentos; la `ñ` se queda como está."""
    return texto.translate(ACENTOS)


def titulo(texto: str) -> str:
    """Devuelve `texto` con la primera letra de cada palabra en mayúscula."""
    return " ".join(palabra.capitalize() for palabra in texto.split(" "))
