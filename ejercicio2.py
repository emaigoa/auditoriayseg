from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.primitives import padding
import os

def cifrar_aes(modo_nombre: str, texto_plano: str, clave: bytes, iv: bytes | None = None) -> tuple[bytes, bytes | None]:
    datos = texto_plano.encode("utf-8")
    if modo_nombre != "ECB":
        if iv is None:
            iv = os.urandom(16)
    else:
        iv = None

    if modo_nombre in ["ECB", "CBC"]:
        datos = aplicar_padding(datos)

    if modo_nombre == "ECB":
        cipher = Cipher(algorithms.AES(clave), modes.ECB())
    elif modo_nombre == "CBC":
        cipher = Cipher(algorithms.AES(clave), modes.CBC(iv))
    elif modo_nombre == "OFB":
        cipher = Cipher(algorithms.AES(clave), modes.OFB(iv))
    elif modo_nombre == "CFB":
        cipher = Cipher(algorithms.AES(clave), modes.CFB(iv))
    else:
        raise ValueError("Modo no soportado")

    encryptor = cipher.encryptor()
    return encryptor.update(datos) + encryptor.finalize(), iv if modo_nombre != "ECB" else None


def aplicar_padding(datos: bytes) -> bytes:
    padder = padding.PKCS7(128).padder()
    return padder.update(datos) + padder.finalize()


