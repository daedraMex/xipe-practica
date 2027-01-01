"""Funciones pequeñas de texto para practicar con Xipe."""


def saludar(nombre: str) -> str:
    """Devuelve un saludo para `nombre`, sin espacios sobrantes."""
    return f"Hola, {nombre.strip()}!"
