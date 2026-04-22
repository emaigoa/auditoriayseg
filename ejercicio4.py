from cryptography.hazmat.primitives import hashes

#inciso a

# def hashsha256() -> bytes:
#     texto_plano = "Juro solemnemente que mis intenciones no son buenas"
#     digest = hashes.Hash(hashes.SHA256())
#     digest.update(texto_plano.encode("utf-8"))
#     return digest.finalize()

#inciso b

def hashsha256(texto_plano: str) -> bytes:
    digest = hashes.Hash(hashes.SHA256())
    digest.update(texto_plano.encode("utf-8"))
    return digest.finalize()

#inciso e

def hashsha256text() -> bytes:
    texto_plano = input("Ingrese el texto para calcular su hash SHA256: ")
    digest = hashes.Hash(hashes.SHA256())
    digest.update(texto_plano.encode("utf-8"))
    return digest.finalize()