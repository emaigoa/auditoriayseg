from cryptography.hazmat.primitives import hashes

def hashmd5(archivo: int) -> bytes:
    if archivo == 1:
         with open("potion_felix1.txt", "r", encoding="utf-8") as f:
            texto_plano = f.read()
    elif archivo == 2:
        with open("potion_felix2.txt", "r", encoding="utf-8") as f:
            texto_plano = f.read()
    elif archivo == 3:
        with open("potion_felix1.txt", "r", encoding="utf-8") as f:
            texto_plano = f.read()
        with open("potion_felix2.txt", "r", encoding="utf-8") as f:
            texto_plano2 = f.read()
    elif archivo == 4:
        with open("potion_felix2.txt", "r", encoding="utf-8") as f:
            texto_plano = f.read()
        with open("potion_felix1.txt", "r", encoding="utf-8") as f:
            texto_plano2 = f.read()
        
    digest = hashes.Hash(hashes.MD5())
    
    digest.update(texto_plano.encode("utf-8"))
    if archivo in [3, 4]:
        digest.update(texto_plano2.encode("utf-8"))
    
    return digest.finalize()

#Creado para probar copiando y pegando
# def hashmd5text() -> bytes:
#     texto_plano = "Poción: Felix Felicis\nIngrediente 1: escaramujo\nIngrediente 2: menta\nIngrediente 3: infusión de ajenjo\nPreparacion: mezclar lentamente durante 7 minutos\nUso: suerte extraordinaria"
    
#     digest = hashes.Hash(hashes.MD5())
#     digest.update(texto_plano.encode("utf-8"))
    
#     return digest.finalize()