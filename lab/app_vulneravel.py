"""Login de laboratório: código propositalmente VULNERÁVEL a SQL Injection.

Versão ORIGINAL guardada como referência (antes da correção). O app.py é a versão corrigida.
Uso exclusivo para estudo, em ambiente local. Não use este código em produção.
"""
import sqlite3


def criar_banco():
    conn = sqlite3.connect(":memory:")
    conn.execute("CREATE TABLE usuarios (id INTEGER PRIMARY KEY, usuario TEXT, senha TEXT)")
    conn.execute("INSERT INTO usuarios (usuario, senha) VALUES ('admin', 'S3nh@Forte!')")
    conn.execute("INSERT INTO usuarios (usuario, senha) VALUES ('ana', 'ana123')")
    conn.commit()
    return conn


def login(conn, usuario, senha):
    # Monta o SQL juntando o que a pessoa digitou
    sql = "SELECT id, usuario FROM usuarios WHERE usuario = '" + usuario + "' AND senha = '" + senha + "'"
    return conn.execute(sql).fetchone()


if __name__ == "__main__":
    conn = criar_banco()
    usuario = input("Usuário: ")
    senha = input("Senha: ")
    resultado = login(conn, usuario, senha)
    if resultado:
        print(f"Bem-vindo, {resultado[1]}!")
    else:
        print("Usuário ou senha inválidos.")
