
#inciso a

def cifrado_cesar(despl: int, texto_plano: str) -> str:
    texto_cifrado = ""
    texto_plano = texto_plano.upper()
    for char in texto_plano:
        if ord(char) + despl > ord("Z"):
            texto_cifrado += chr(ord(char) + despl - 26)
        else:
            texto_cifrado += chr(ord(char) + despl)
    return texto_cifrado

#inciso b

def descifrado_cesar(despl: int, texto_cifrado: str) -> str:
    texto_descifrado = ""
    for char in texto_cifrado:
        if ord(char) - despl < ord("A"):
            texto_descifrado += chr(ord(char) - despl + 26)
        else:
            texto_descifrado += chr(ord(char) - despl)
    return texto_descifrado

#inciso c

def decifrado_total_cesar(texto_cifrado: str):
    for i in range(1, 26):
        texto_descifrado = ""
        for char in texto_cifrado:
            if ord(char) - i < ord("A"):
                texto_descifrado += chr(ord(char) - i + 26)
            else:
                texto_descifrado += chr(ord(char) - i)
        print(f"Desplazamiento {i}: {texto_descifrado}")