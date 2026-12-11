import hashlib
import hmac
import secrets
import sqlite3
from contextlib import closing


_SCRYPT_N = 2**14
_SCRYPT_R = 8
_SCRYPT_P = 1
_HASH_LENGTH = 32
_SALT_LENGTH = 16


def gerar_hash_senha(senha: str) -> str:
    """Gera hash scrypt versionado com salt aleatório para cadastro/alteração."""
    if not isinstance(senha, str):
        raise TypeError("A senha deve ser uma string")

    salt = secrets.token_bytes(_SALT_LENGTH)
    digest = hashlib.scrypt(
        senha.encode("utf-8"),
        salt=salt,
        n=_SCRYPT_N,
        r=_SCRYPT_R,
        p=_SCRYPT_P,
        dklen=_HASH_LENGTH,
    )
    return f"scrypt$v1${salt.hex()}${digest.hex()}"


def verificar_senha(senha: str, hash_armazenado: str) -> bool:
    """Compara uma senha com o hash scrypt armazenado."""
    if not isinstance(senha, str) or not isinstance(hash_armazenado, str):
        return False

    try:
        algoritmo, versao, salt_hex, digest_hex = hash_armazenado.split("$")
        if algoritmo != "scrypt" or versao != "v1":
            return False

        salt = bytes.fromhex(salt_hex)
        digest_esperado = bytes.fromhex(digest_hex)
        if len(salt) != _SALT_LENGTH or len(digest_esperado) != _HASH_LENGTH:
            return False

        digest_calculado = hashlib.scrypt(
            senha.encode("utf-8"),
            salt=salt,
            n=_SCRYPT_N,
            r=_SCRYPT_R,
            p=_SCRYPT_P,
            dklen=_HASH_LENGTH,
        )
        return hmac.compare_digest(digest_calculado, digest_esperado)
    except (ValueError, TypeError):
        return False


def fazer_login(usuario: str, senha: str) -> str:
    """Busca pelo usuário e valida a senha contra o hash armazenado."""
    if not isinstance(usuario, str) or not isinstance(senha, str):
        return "Acesso negado"

    with closing(sqlite3.connect("banco_de_dados.db")) as conexao:
        resultado = conexao.execute(
            "SELECT password FROM usuarios WHERE username = ? LIMIT 1",
            (usuario,),
        ).fetchone()

    if resultado is None or not verificar_senha(senha, resultado[0]):
        return "Acesso negado"
    return "Acesso permitido"

#dsada