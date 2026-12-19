# 00-teste-local-sql-injection

Saída de `python lab/test_login.py`, que tenta o payload `' OR '1'='1' --` nos campos de usuário e senha.

## Antes da correção (app_vulneravel.py)

```
[OK ] login válido: entrou=True (esperado=True)
[OK ] senha errada: entrou=False (esperado=False)
[FALHOU] SQL Injection no usuário: entrou=True (esperado=False)
[FALHOU] SQL Injection na senha: entrou=True (esperado=False)

Resultado: VULNERÁVEL (2 caso(s) falharam)
```

## Depois da correção (app.py)

```
[OK ] login válido: entrou=True (esperado=True)
[OK ] senha errada: entrou=False (esperado=False)
[OK ] SQL Injection no usuário: entrou=False (esperado=False)
[OK ] SQL Injection na senha: entrou=False (esperado=False)

Resultado: mitigado
```
