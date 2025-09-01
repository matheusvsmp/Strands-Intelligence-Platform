from strands import tool

@tool
def somar(a: int, b: int) -> int:  
    """Soma dois números inteiros e retorna o resultado.""" 
    return a + b

@tool
def multiplicar(a: int, b: int) -> int:
    """Multiplica dois números inteiros e retorna o resultado."""
    return a * b