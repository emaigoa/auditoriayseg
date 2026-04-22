from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.primitives import padding
import os

#inciso a

def cifrado_aes(texto_plano: str, clave: bytes) -> tuple[bytes, bytes]:
   
    iv = os.urandom(16)
    print("IV generado:", iv)

    datos = texto_plano.encode("utf-8")
    #print("Datos sin cifrar:", datos)

    padder = padding.PKCS7(128).padder()
    padded_data = padder.update(datos)
    padded_data += padder.finalize()
    #print("Datos con padding:", padded_data)

    cipher = Cipher(algorithms.AES(clave), modes.CBC(iv))
    
    encryptor = cipher.encryptor()
    texto_cifrado = encryptor.update(padded_data) + encryptor.finalize()
    #print("Texto cifrado:", texto_cifrado)

    return texto_cifrado, iv

#inciso b

def descifrado_aes(texto_cifrado: bytes, clave: bytes, iv: bytes) -> str:
    
    decipher = Cipher(algorithms.AES(clave), modes.CBC(iv))
    decryptor = decipher.decryptor()

    datos_descifrados = decryptor.update(texto_cifrado) + decryptor.finalize()
    print("Datos descifrados con padding:", datos_descifrados)

    unpadder = padding.PKCS7(128).unpadder()
    data = unpadder.update(datos_descifrados) 
    data += unpadder.finalize()

    texto_descifrado = data.decode("utf-8")
    
    return texto_descifrado

#inciso c

def cifrado_descifrado_info(texto_plano: str, clave: bytes):
    texto_cifrado, iv = cifrado_aes(texto_plano, clave)
    texto_descifrado = descifrado_aes(texto_cifrado, clave, iv)

    print("Texto plano original:", texto_plano)
    print("Clave utilizada:", clave)
    print("IV utilizado:", iv)
    print("Texto cifrado en hexadecimal:", texto_cifrado)
    print("Texto descifrado:", texto_descifrado)
