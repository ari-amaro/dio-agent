# 02-nova-varredura-app-corrigido

> Gerado em 2026-12-18 22:26 com `hermes chat -q` na pasta do projeto (Hermes Agent v0.20.5).

## Prompt

> Atue como especialista em AppSec. Eu corrigi o arquivo lab/app.py deste projeto (código meu, de laboratório) e troquei a montagem do SQL por consulta parametrizada.
> Faça uma nova varredura de segurança no lab/app.py e confirme se o SQL Injection foi mitigado.
> Se ainda houver riscos (mesmo menores), liste-os com a severidade de cada um.
> Não altere nenhum arquivo: só leia e responda.

## Resposta do agente


Nova varredura estática concluída em `lab/app.py`. Nenhum arquivo foi alterado.

Conclusão: SQL Injection mitigado em `lab/app.py`.

Evidências:

- A consulta de login usa SQL parametrizado:
  - `lab/app.py:34-36`
  - `WHERE usuario = ?`
  - parâmetro enviado separadamente como `(usuario,)`
- Os dados iniciais também são inseridos com parâmetros:
  - `lab/app.py:24-26`
- Não há concatenação, interpolação ou formatação de entrada do usuário em comandos SQL.
- A senha não é comparada diretamente no SQL; é validada usando PBKDF2-HMAC-SHA256 e `hmac.compare_digest`.

Riscos remanescentes:

- Médio — Credenciais de demonstração hardcoded no código
  - `lab/app.py:22`
  - As credenciais `admin`/`S3nh@Forte!` e `ana`/`ana123` estão expostas no fonte.
  - Aceitável apenas para laboratório. Em produção, devem vir de configuração segura e não representar contas reais.

- Baixo — Senha fraca na conta `ana`
  - `lab/app.py:22`
  - `ana123` seria facilmente descoberta por tentativa ou dicionário.
  - Mesmo com hash adequado, a senha original é fraca.

- Baixo — Entrada de senha visível no terminal
  - `lab/app.py:50`
  - `input("Senha: ")` não oculta o que é digitado. Recomenda-se `getpass.getpass()` em uma aplicação real.

- Baixo — Possível diferença de tempo para usuário inexistente
  - `lab/app.py:38-40`
  - Para usuário inexistente, o PBKDF2 não é executado; para usuário existente, é. Isso pode permitir uma forma de enumeração por análise de tempo, embora o retorno funcional seja genérico.

Observação: `lab/app_vulneravel.py` ainda contém a implementação original vulnerável, mas ela não é usada por `lab/app.py`. Se o laboratório for executado ou publicado como um todo, esse arquivo deve permanecer claramente isolado para evitar uso acidental.
