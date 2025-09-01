from strands import tool

@tool
def contar_palavras(texto: str) -> int:
    """Conta o número de palavras em um texto."""
    return len(texto.split())

@tool
def contar_letras(palavra: str) -> int:
    """Conta o número de letras em um palavra."""
    return len(palavra)