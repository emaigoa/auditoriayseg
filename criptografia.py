
import ejercicio1 as ej1
import ejercicio2 as ej2
import ejercicio3 as ej3
import ejercicio4 as ej4
import ejercicio5 as ej5
import os

# Ejercicio 1

# texto_plano = "Expecto Patronum"

# clave = b"12345678901234567890123456789012"
# ej1.cifrado_descifrado_info(texto_plano, clave)

# Ejercicio 2

# modos = ["ECB", "CBC", "OFB", "CFB"]
# iv = b'\xdd\xd4\xf1\xea\xaa\xfa\xf5B\x1e\xef\x86\xa5\n\xbc/\xe6' 
# for modo in modos:
#     print(f"\nModo: {modo}")
#     cifrado1, iv_usado = ej2.cifrar_aes(modo, texto_plano1, clave, iv)
#     print("Texto cifrado:", cifrado1.hex())
#     #print("IV utilizado:", iv_usado)
#     # for i in range(0, 3):
#     #     cifrado2, iv_usado2 = ej2.cifrar_aes(modo, texto_plano1, clave, iv)
#     #     if cifrado1 == cifrado2:
#     #        print(f"  Iteración {i + 1}: El texto cifrado es el mismo.")
#     #     else:
#     #        print(f"  Iteración {i + 1}: El texto cifrado es diferente.")
#     cifrado2, iv_usado2 = ej2.cifrar_aes(modo, texto_plano2, clave, iv)
#     print("Texto cifrado con texto plano más largo:", cifrado2.hex())
    
# Ejercicio 3

# for i in range(1, 5):
#     print(f"Hash MD5 del archivo {i}: {ej3.hashmd5(i).hex()}")


# Ejercicio 4

# print(ej4.hashsha256().hex())

# textos = ["Juro solemnemente que mis intenciones no son buenas.",
#           "Juro solemnemente que mis intenciones no son Buenas",
#           "juro solemnemente que mis intenciones no son buenas",
#           "Juro solemnemente que mis intenciones no son malas"]

# for i, texto in enumerate(textos, start=1):
#     print(f"Hash SHA256 del texto {i}: {ej4.hashsha256(texto).hex()}")

# print(f"Hash SHA256 del texto ingresado: {ej4.hashsha256text().hex()}")

# Ejercicio 5

# texto_dado = "Hola"
# cifrado = ej5.cifrado_cesar(int(input('Ingrese el desplazamiento: ')), texto_dado)
# print(f"Texto cifrado con César: {cifrado}")
# print(f"Texto descifrado con César: {ej5.descifrado_cesar(int(input('Ingrese el desplazamiento para descifrar: ')), cifrado)}")

ej5.decifrado_total_cesar("VOGVCCZRIDLJ")

