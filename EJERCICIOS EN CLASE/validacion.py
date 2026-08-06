
#crear una funcion para validar campos numericos
def validar_campo_numerico(valor):
    if isinstance(valor, (int, float)):
        return True
    return False    

#validar campos q no permita numeros solo caracteres
def validar_campo_texto(valor):
    if isinstance(valor, str):
        return True
    return False
