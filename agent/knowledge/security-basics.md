# Fundamentos de segurança da informação

Conceitos que o agente usa para analisar vulnerabilidades e explicar segurança para estudantes. A skill `skills/vulnerability-analysis/SKILL.md` aplica estes conceitos.

## Vulnerabilidade, ameaça e risco

São três ideias diferentes, e confundir uma com a outra é o erro mais comum de quem está começando.

- **Vulnerabilidade:** uma fraqueza no sistema. Exemplo: um login que monta o SQL juntando o texto digitado.
- **Ameaça:** algo ou alguém que pode se aproveitar dessa fraqueza. Exemplo: um atacante na internet, um robô que varre portas, um funcionário mal-intencionado.
- **Risco:** a chance de a ameaça explorar a vulnerabilidade, combinada com o estrago que isso causaria.

> Analogia: a vulnerabilidade é a janela destrancada. A ameaça é o ladrão no bairro. O risco é quão provável é ele entrar por ali e o que levaria.

Sem ameaça ou sem exposição, uma vulnerabilidade tem risco menor. Por isso o contexto importa: o mesmo código vulnerável é um risco baixo num laboratório offline e crítico num site público.

Outros termos úteis:

- **Exploit:** o método ou código que aproveita uma vulnerabilidade.
- **Superfície de ataque:** tudo que está exposto e pode ser atacado (portas, formulários, APIs, contas).
- **CVE:** identificador público de uma vulnerabilidade conhecida em um produto (ex.: CVE-2021-44228, Log4Shell).
- **CWE:** categoria do tipo de falha (ex.: CWE-89, SQL Injection; CWE-798, credenciais no código).
- **MITRE ATT&CK:** catálogo de técnicas que atacantes usam na prática (ex.: T1190 Exploit Public-Facing Application, T1110 Brute Force, T1078 Valid Accounts).
- **OWASP Top 10:** lista das falhas mais comuns em aplicações web.

## A tríade CIA

Todo incidente de segurança atinge pelo menos um destes três pilares. Usar a tríade ajuda a descrever o impacto com precisão.

| Pilar | Pergunta | Exemplo de ataque |
|-------|----------|-------------------|
| **Confidencialidade** | Só quem deve consegue ver? | Vazamento de senhas por SQL Injection |
| **Integridade** | Os dados estão corretos e não foram alterados indevidamente? | Atacante altera o saldo de uma conta |
| **Disponibilidade** | O sistema funciona quando precisam dele? | Ransomware ou negação de serviço |

## Avaliando o risco: impacto, probabilidade e severidade

**Impacto** — o que acontece se a falha for explorada:

- **Baixo:** pouca informação ou função afetada, fácil de recuperar.
- **Médio:** dados internos expostos ou serviço parcialmente afetado.
- **Alto:** dados sensíveis (senhas, dados pessoais, financeiros), controle total do sistema ou parada de serviço importante.

**Probabilidade** — quão provável é a exploração:

- **Baixa:** exige acesso interno, condições raras ou muito conhecimento; o sistema não está exposto.
- **Média:** exige algum esforço ou acesso, mas é viável.
- **Alta:** exposto na internet, fácil de explorar, técnica conhecida ou automatizada por robôs.

**Severidade** — o cruzamento dos dois:

| Impacto \ Probabilidade | Baixa | Média | Alta |
|-------------------------|-------|-------|------|
| **Alto** | Média | Alta | Crítica |
| **Médio** | Baixa | Média | Alta |
| **Baixo** | Baixa | Baixa | Média |

Sempre justifique a nota. "Alta porque o login está na internet e o payload é conhecido" ensina mais do que só "Alta".

## Boas práticas

### Desenvolvimento

- **Nunca confie na entrada do usuário.** Valide formato e tamanho.
- **Separe dado de comando:** consultas parametrizadas no banco, escape de saída no HTML.
- **Senhas com hash lento e salt:** Argon2id, bcrypt, scrypt ou PBKDF2. Nunca texto puro nem MD5/SHA1 simples.
- **Segredos fora do código:** use variáveis de ambiente ou cofre de segredos; nunca faça commit de senha ou chave.
- **Dependências atualizadas:** acompanhe alertas de vulnerabilidades das bibliotecas.
- **Mensagens de erro genéricas** para o usuário; detalhes só no log.

### Infraestrutura e servidores

- **Menor privilégio:** cada usuário e serviço com só o acesso de que precisa. Evite usar `root` no dia a dia.
- **Reduza a superfície de ataque:** feche portas e desligue serviços que não usa.
- **SSH com chave**, sem login por senha e sem login direto de `root`.
- **Firewall** liberando só o necessário (e testando antes de fechar a própria porta de acesso).
- **Atualizações de segurança** frequentes.
- **Backup testado** antes de mudanças.
- **Logs e monitoramento** para perceber ataques (ex.: tentativas de login repetidas).

### Defesa em profundidade

Nenhuma proteção é perfeita. Combine camadas (firewall + autenticação forte + atualização + monitoramento + backup) para que a falha de uma não comprometa tudo.

## Ética

Testes de segurança só em sistemas próprios, de laboratório ou com autorização por escrito. Testar sistema de terceiros sem permissão é crime no Brasil (Lei 12.737/2012) e na maioria dos países.
