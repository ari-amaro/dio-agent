# 01-analise-app-vulneravel

> Gerado em 2026-12-18 22:24 com `hermes chat -q` na pasta do projeto ().

## Prompt

> Atue como especialista em AppSec. Analise o arquivo lab/app.py deste projeto (é código meu, de laboratório).
> 1. Encontre a falha de segurança.
> 2. Explique como ela pode ser explorada.
> 3. Cite a técnica do MITRE ATT&CK relacionada.
> 4. Reescreva o código corrigido e mostre na resposta.
> Não altere nenhum arquivo: só leia e responda.

## Resposta do agente


Falha encontrada: SQL Injection (CWE-89)

Arquivo: `lab/app.py:19`

A consulta SQL é montada por concatenação direta dos valores fornecidos pelo usuário:

```python
sql = "SELECT id, usuario FROM usuarios WHERE usuario = '" + usuario + "' AND senha = '" + senha + "'"
```

Isso permite que a entrada altere a estrutura da consulta.

Exemplo de exploração no campo `Usuário`:

```text
' OR '1'='1' --
```

Com qualquer valor no campo de senha, a consulta resultante fica conceitualmente assim:

```sql
SELECT id, usuario
FROM usuarios
WHERE usuario = '' OR '1'='1' --' AND senha = 'qualquer'
```

A condição `'1'='1'` é sempre verdadeira, e `--` transforma o restante da consulta em comentário. Assim, a verificação da senha é ignorada e o primeiro usuário encontrado pode ser autenticado.

Técnica MITRE ATT&CK relacionada:

- T1190 — Exploit Public-Facing Application

Essa técnica se aplica caso esse mecanismo de login esteja exposto por uma aplicação ou serviço acessível externamente. O identificador mais específico da vulnerabilidade é CWE-89 — Improper Neutralization of Special Elements used in an SQL Command, também conhecida como SQL Injection.

Código corrigido:

```python
"""Login de laboratório protegido contra SQL Injection.

Uso exclusivo para estudo, em ambiente local.
"""

import sqlite3


def criar_banco():
    conn = sqlite3.connect(":memory:")
    conn.execute(
        "CREATE TABLE usuarios "
        "(id INTEGER PRIMARY KEY, usuario TEXT, senha TEXT)"
    )
    conn.execute(
        "INSERT INTO usuarios (usuario, senha) VALUES (?, ?)",
        ("admin", "S3nh@Forte!"),
    )
    conn.execute(
        "INSERT INTO usuarios (usuario, senha) VALUES (?, ?)",
        ("ana", "ana123"),
    )
    conn.commit()
    return conn


def login(conn, usuario, senha):
    sql = (
        "SELECT id, usuario "
        "FROM usuarios "
        "WHERE usuario = ? AND senha = ?"
    )
    return conn.execute(sql, (usuario, senha)).fetchone()


if __name__ == "__main__":
    conn = criar_banco()
    usuario = input("Usuário: ")
    senha = input("Senha: ")

    resultado = login(conn, usuario, senha)

    if resultado:
        print(f"Bem-vindo, {resultado[1]}!")
    else:
        print("Usuário ou senha inválidos.")
```

A correção principal é o uso de consulta parametrizada com `?`. Os valores passam a ser tratados como dados, não como parte do comando SQL.

Observação adicional: o código também armazena senhas em texto puro. Em uma aplicação real, elas deveriam ser armazenadas usando um algoritmo de hash apropriado, como Argon2id, bcrypt ou scrypt, com salt exclusivo por senha. Nenhum arquivo foi alterado.
