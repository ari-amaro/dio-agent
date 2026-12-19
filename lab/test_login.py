"""Valida localmente se o login do lab/app.py aceita SQL Injection.

Rode: python lab/test_login.py
"""
from app import criar_banco, login

PAYLOAD = "' OR '1'='1' --"

conn = criar_banco()
casos = [
    ("login válido", "ana", "ana123", True),
    ("senha errada", "ana", "errada", False),
    ("SQL Injection no usuário", PAYLOAD, "qualquer", False),
    ("SQL Injection na senha", "admin", PAYLOAD, False),
]

falhas = 0
for nome, usuario, senha, esperado in casos:
    obtido = login(conn, usuario, senha) is not None
    ok = obtido == esperado
    falhas += not ok
    print(f"[{'OK ' if ok else 'FALHOU'}] {nome}: entrou={obtido} (esperado={esperado})")

print("\nResultado:", "mitigado" if falhas == 0 else f"VULNERÁVEL ({falhas} caso(s) falharam)")
