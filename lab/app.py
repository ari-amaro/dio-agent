"""Login de laboratório CORRIGIDO: consulta parametrizada e senha com hash.

A versão original, vulnerável a SQL Injection, está em app_vulneravel.py.
Uso exclusivo para estudo, em ambiente local.
"""
import getpass
import hashlib
import hmac
import os
import sqlite3

ITERACOES = 600_000  # PBKDF2-SHA256, recomendação atual da OWASP
SALT_FICTICIO = os.urandom(16)  # usado quando o usuário não existe


def gerar_hash(senha, salt=None):
    salt = salt or os.urandom(16)
    return salt, hashlib.pbkdf2_hmac("sha256", senha.encode(), salt, ITERACOES)


def criar_banco():
    conn = sqlite3.connect(":memory:")
    conn.execute("CREATE TABLE usuarios (id INTEGER PRIMARY KEY, usuario TEXT UNIQUE, salt BLOB, senha_hash BLOB)")
    for usuario, senha in [("admin", "S3nh@Forte!"), ("ana", "ana123")]:
        salt, senha_hash = gerar_hash(senha)
        conn.execute(
            "INSERT INTO usuarios (usuario, salt, senha_hash) VALUES (?, ?, ?)",
            (usuario, salt, senha_hash),
        )
    conn.commit()
    return conn


def login(conn, usuario, senha):
    # O "?" faz o banco tratar o que a pessoa digitou como DADO, nunca como parte do comando SQL
    linha = conn.execute(
        "SELECT id, usuario, salt, senha_hash FROM usuarios WHERE usuario = ?",
        (usuario,),
    ).fetchone()
    if linha is None:
        # Calcula um hash mesmo assim, para o tempo de resposta não revelar se o usuário existe
        gerar_hash(senha, SALT_FICTICIO)
        return None
    _, senha_hash = gerar_hash(senha, linha[2])
    # compare_digest evita vazar informação pelo tempo de comparação
    if hmac.compare_digest(senha_hash, linha[3]):
        return linha[0], linha[1]
    return None


if __name__ == "__main__":
    conn = criar_banco()
    usuario = input("Usuário: ")
    senha = getpass.getpass("Senha: ")  # não mostra a senha na tela
    resultado = login(conn, usuario, senha)
    if resultado:
        print(f"Bem-vindo, {resultado[1]}!")
    else:
        print("Usuário ou senha inválidos.")
