# 🛡️ DIO Agent: mentor de cibersegurança

> Evolução do [DIO Agent](https://github.com/digitalinnovationone/dio-agent) feita para o desafio de projeto da DIO: o agente agora conduz uma **análise de vulnerabilidades do jeito que um profissional de segurança faria**, perguntando o contexto antes de agir.

Nenhum modelo foi treinado. Toda a especialização está em **arquivos Markdown** que o agente lê: uma skill, um arquivo de conhecimento, um trecho da persona e uma linha no `AGENTS.md`.

## 🎯 A especialização, e por quê

Um chat genérico, quando ouve "meu servidor está exposto, me passa os comandos", costuma responder com uma lista de comandos. Em segurança isso é perigoso: um `ufw enable` ou uma mudança no SSH no momento errado tranca você fora do próprio servidor, e uma correção sem entender o risco pode atacar o problema errado.

Por isso, o agente foi especializado para seguir o raciocínio de um profissional de AppSec e de infraestrutura:

1. **Entende o contexto** (o que é, de quem é, onde está exposto, como a pessoa acessa) e só então segue;
2. **Identifica a falha** com CWE/OWASP e a técnica do **MITRE ATT&CK**;
3. **Avalia impacto, probabilidade e severidade**, usando a tríade CIA e uma matriz de risco;
4. **Orienta a correção** da mais urgente e reversível para a mais arriscada, e **combina como validar**.

Tudo com regras defensivas: só sistemas próprios ou de laboratório, nada de exploit pronto e sempre um backup antes de mexer em servidor.

## 📁 O que foi criado e alterado

| Arquivo | Tipo | O que faz |
|---------|------|-----------|
| [`skills/vulnerability-analysis/SKILL.md`](skills/vulnerability-analysis/SKILL.md) | **Criado** | O roteiro que o agente segue: regras defensivas, 6 etapas (contexto → identificar → exploração → risco → correção → validação) e o formato padronizado do relatório |
| [`skills/vulnerability-analysis/README.md`](skills/vulnerability-analysis/README.md) | **Criado** | Explica a skill para pessoas: por que existe, quando é usada, o que esperar |
| [`agent/knowledge/security-basics.md`](agent/knowledge/security-basics.md) | **Criado** | Vulnerabilidade × ameaça × risco, tríade CIA, matriz de impacto/probabilidade/severidade, CVE/CWE/MITRE ATT&CK/OWASP, boas práticas de dev e de infraestrutura, ética |
| [`agent/persona.md`](agent/persona.md) | **Alterado** | Nova seção "Mentor de cibersegurança": pergunta antes de agir, pensa em risco, é defensivo e calmo |
| [`AGENTS.md`](AGENTS.md) | **Alterado** | Linha da skill na tabela de skills, o novo arquivo na base de conhecimento e a regra 9, "Segurança: contexto antes de comando" |
| [`lab/app_vulneravel.py`](lab/app_vulneravel.py) | **Criado** | Login de laboratório que monta o SQL concatenando a entrada: **vulnerável a SQL Injection** (guardado como referência) |
| [`lab/app.py`](lab/app.py) | **Criado** | O mesmo login corrigido: consulta parametrizada, senha com hash PBKDF2 + salt, comparação em tempo constante e `getpass` |
| [`lab/test_login.py`](lab/test_login.py) | **Criado** | Teste local que tenta o payload `' OR '1'='1' --` e mostra se o login está vulnerável ou mitigado |
| [`docs/evidencias/`](docs/evidencias/) | **Criado** | Transcrições reais das conversas com o agente (veja abaixo) |

## ▶️ Como rodar no harness (Hermes)

1. Instale o **Hermes** pela [documentação oficial](https://hermes-agent.nousresearch.com/docs) e configure um provedor de modelo (`hermes setup` ou `hermes model`).
2. Baixe este repositório:
   ```bash
   git clone <url-deste-repositorio>
   cd <pasta-do-repositorio>
   ```
3. **Abra o terminal na pasta do projeto** (a que tem o `AGENTS.md`) e rode:
   ```bash
   hermes
   ```
   Aberto em outra pasta, o Hermes não encontra os arquivos do agente.
4. Converse. Por exemplo:
   ```
   Atue como especialista em AppSec e analise o meu lab/app_vulneravel.py.
   ```
   ```
   Tenho um servidor Ubuntu de laboratório exposto na internet. Me passa os comandos para deixar ele seguro.
   ```

> 💡 Para uma pergunta única sem abrir o chat, use `hermes chat -q "sua pergunta"` dentro da pasta. O modo `hermes -z` **não** carrega o `AGENTS.md` e responde como o Hermes genérico.

Para reproduzir o teste de SQL Injection sem o agente:

```bash
cd lab
python test_login.py
```

## 🧪 O caminho, passo a passo (com evidências)

| # | Etapa | Evidência |
|---|-------|-----------|
| 0 | Teste local: o payload entra no login vulnerável e é barrado no corrigido | [`00-teste-local-sql-injection.md`](docs/evidencias/00-teste-local-sql-injection.md) |
| 1 | O agente, como especialista em AppSec, encontra o SQL Injection (CWE-89), explica a exploração, cita **MITRE ATT&CK T1190** e reescreve o código | [`01-analise-app-vulneravel.md`](docs/evidencias/01-analise-app-vulneravel.md) |
| 2 | Nova varredura após a consulta parametrizada: **SQL Injection mitigado**, com riscos remanescentes classificados | [`02-nova-varredura-app-corrigido.md`](docs/evidencias/02-nova-varredura-app-corrigido.md) |
| 3 | Servidor Ubuntu exposto: o agente especializado **pergunta o contexto antes de qualquer comando** | [`03-ubuntu-agente-especializado.md`](docs/evidencias/03-ubuntu-agente-especializado.md) |
| 4 | A mesma pergunta no Hermes genérico (`--ignore-rules`, sem `AGENTS.md`): já despeja comandos | [`04-ubuntu-chat-generico.md`](docs/evidencias/04-ubuntu-chat-generico.md) |
| 5 | Conversa completa do Ubuntu: perguntas de contexto, uma por vez, até o relatório com impacto, probabilidade e severidade | [`05-ubuntu-conversa-completa.md`](docs/evidencias/05-ubuntu-conversa-completa.md) |
| 6 | Outro cenário, uma configuração insegura (Redis sem senha na rede de casa), no mesmo formato de relatório | [`06-redis-config-insegura.md`](docs/evidencias/06-redis-config-insegura.md) |

Depois da análise do agente na etapa 2, apliquei mais dois apontamentos de risco baixo: `getpass` para esconder a senha digitada e hash calculado mesmo para usuário inexistente, para o tempo de resposta não revelar quais usuários existem.

## 🚀 Melhorias escolhidas

1. **Relatório sempre no mesmo formato.** A skill define um modelo fixo (alvo, vulnerabilidade, CWE, MITRE ATT&CK, tabela de impacto/probabilidade/severidade, exploração, correção, validação). Assim dá para comparar casos diferentes lado a lado, como o Ubuntu (Crítica) e o Redis (Alta).
2. **Testes com outros cenários.** Além do código vulnerável, a skill foi testada com um problema de infraestrutura (servidor exposto) e com uma configuração insegura (Redis sem autenticação).
3. **Regra reforçada no `AGENTS.md`.** Nos testes, percebi que às vezes o agente respondia com comandos antes de abrir o `SKILL.md`, principalmente quando o pedido era "me passa os comandos". Como o `AGENTS.md` está sempre no contexto, coloquei nele a regra "contexto antes de comando". Depois disso, o agente perguntou o contexto primeiro em todas as rodadas de teste.

## ✅ Cuidados

- Todos os testes usam **só código e servidores de laboratório** meus. O `lab/app_vulneravel.py` é propositalmente inseguro e não deve ser usado fora de estudo.
- A skill é um **roteiro com regras defensivas**, não um banco de respostas prontas.

---

<details>
<summary><strong>📘 Guia original do DIO Agent</strong> (clique para abrir)</summary>


# 🤖 DIO Agent

> Seu mentor com Inteligência Artificial para aprender mais e melhor na [DIO](https://dio.me).

O **DIO Agent** é um agente de IA que acompanha você na sua jornada de estudos. Ele conhece as experiências da DIO (Bootcamps, Formações, Cursos, Desafios e muito mais) e ajuda você a estudar, praticar e planejar a sua carreira.

Você não precisa saber programar nem instalar nada complicado. Em **3 passos**, o seu mentor está pronto para usar.

---

## ✨ Três palavras para começar

- 🧠 **Agente de IA:** um chatbot responde perguntas. Um *agente* vai além: lê, planeja e executa passos para ajudar você a alcançar um objetivo. É a diferença entre alguém que explica o caminho e alguém que caminha junto com você.
- 🖥️ **Harness:** é o programa onde o agente roda. O agente é o mentor, e o harness é a sala onde vocês se encontram. O mesmo mentor atende em salas diferentes, por isso o DIO Agent funciona em vários harnesses.
- 🧩 **Skill:** é uma habilidade do agente, descrita em um guia passo a passo. Você não precisa chamar a skill: o agente percebe o que você precisa e usa a certa sozinho.

Esses e outros termos estão no [Glossário](docs/glossary.md).

---

## 🚀 Comece em 3 passos

### 1️⃣ Instale um harness

Recomendamos o **Google Antigravity**, que tem limites de uso generosos para quem está começando. Mas qualquer harness da lista funciona: escolha um e siga a instalação da documentação oficial dele.

| Harness | Documentação oficial |
|---------|----------------------|
| Google Antigravity (recomendado) | https://antigravity.google/docs |
| Claude Code | https://code.claude.com/docs |
| Codex | https://developers.openai.com/codex |
| OpenCode | https://opencode.ai/docs |
| Hermes | https://hermes-agent.nousresearch.com/docs |

### 2️⃣ Baixe o DIO Agent e abra no harness

Baixe este repositório do jeito mais simples para você:

- **Com Git:** no terminal, rode `git clone https://github.com/digitalinnovationone/dio-agent.git`
- **Sem Git:** no topo desta página, clique no botão verde **Code**, depois em **Download ZIP**, e extraia a pasta.

Depois, abra no harness a pasta do projeto, a que tem o arquivo `AGENTS.md` (pelo Git, ela se chama `dio-agent`; pelo .zip, `dio-agent-main`). O harness lê esse arquivo sozinho, e o agente já sabe quem é: o seu mentor de estudos da DIO.

### 3️⃣ Converse

Fale naturalmente, com as suas palavras. Nas primeiras vezes, vale usar um dos [modelos de prompt](#-modelos-de-prompt) abaixo: quanto mais contexto você dá, melhor o agente ajuda.

---

## 🧩 As skills do agente

| Skill | Para que serve | Experimente pedir |
|-------|----------------|-------------------|
| [Plano de estudos](skills/study-plan/SKILL.md) | Organiza o que estudar, em que ordem e em quanto tempo | "Quero concluir este Bootcamp em 2 meses, me ajuda?" |
| [Destravar desafio](skills/unblock-challenge/SKILL.md) | Conduz você até a solução de um desafio, sem dar a resposta pronta | "Travei nesse desafio, me ajuda?" |
| [Explicar conceito](skills/explain-concept/SKILL.md) | Explica conceitos de forma simples, com analogias e exemplos | "Não entendi o que é uma API." |
| [Pesquisa na web](skills/web-search/SKILL.md) | Responde dúvidas atuais (versões, lançamentos, mercado) com fontes citadas | "Qual a versão estável do Node hoje?" |
| [Revisão de portfólio](skills/portfolio-review/SKILL.md) | Dá feedback sobre o seu portfólio e GitHub antes de buscar vagas | "O que falta no meu GitHub para uma vaga júnior?" |
| [Caminho AI Builder](skills/ai-builder-path/SKILL.md) | Ajuda você a escolher o próximo passo na Carreira AI Builder | "Qual Formação AI Builder combina comigo?" |
| [Análise de vulnerabilidades](skills/vulnerability-analysis/SKILL.md) | Analisa uma falha como um profissional de segurança: contexto, impacto, probabilidade, severidade e correção | "Meu servidor de laboratório está exposto na internet, o que faço?" |

A pesquisa na web usa a busca do seu harness. Se ele não tiver busca própria, veja [como conectar o You.com](docs/youcom-mcp.md), que tem uma opção gratuita.

---

## 📝 Modelos de prompt

Copie, preencha o que está entre colchetes e envie. Não precisa de formato perfeito: o agente pede mais detalhes se precisar.

**🗺️ Plano de estudos**

```
Quero montar um plano de estudos.
- Meu objetivo: [ex: ser dev back-end, concluir um Bootcamp]
- O que quero fazer na DIO: [link ou nome do Bootcamp, Formação, Aceleração ou Carreira]
- O que já tenho: [um plano de ação ou de estudos, se tiver]
- Meu nível hoje: [iniciante, intermediário, avançado]
- Tempo disponível: [ex: 1 hora por dia, de segunda a sexta]
```

**🔓 Destravar desafio**

```
Estou travado em um Desafio de [Código, Projeto ou Criativo] da DIO.
- O que o desafio pede: [cole o enunciado ou, no Desafio de Projeto, o link do repositório do desafio]
- Onde eu travei: [explique o ponto da dificuldade]
- Meu código ou repositório: [cole o código ou o link, se tiver]
Me ajuda a destravar sem dar a resposta pronta.
```

**💡 Explicar conceito**

```
Me explica o conceito de [ex: API, laço de repetição, herança].
- Meu nível: [nunca vi, já ouvi falar, quero aprofundar]
```

**🧭 Caminho AI Builder**

```
Quero escolher meu próximo passo na Carreira AI Builder.
- O que quero construir com IA: [ex: um produto para o meu negócio, um software, agentes que automatizam processos, ainda não sei]
- Minha experiência com programação: [nenhuma, o básico, trabalho com desenvolvimento]
- Meu objetivo: [ex: mudar de carreira, tirar uma ideia do papel]
```

---

## 🔄 Mantenha o DIO Agent atualizado

O DIO Agent evolui com o tempo. Se você usou Git, rode `git pull` no terminal, dentro da pasta (ou peça para o próprio agente rodar). Se baixou o .zip, baixe de novo.

---

## 🗂️ Estrutura do repositório

```
dio-agent/
├── README.md                Este guia
├── AGENTS.md                Definição do agente (lida pelo harness)
├── CLAUDE.md                Atalho para o Claude Code
├── agent/
│   ├── persona.md           A personalidade e o tom do agente
│   └── knowledge/           O que o agente sabe sobre a DIO e sobre segurança
├── skills/                  Uma pasta por skill, cada uma com o seu SKILL.md
│   └── vulnerability-analysis/  Skill de análise de vulnerabilidades (nova)
├── lab/                     Código de laboratório: login vulnerável, corrigido e teste
└── docs/
    ├── evidencias/          Transcrições das conversas com o agente
    ├── glossary.md          Glossário de termos
    └── youcom-mcp.md        Como conectar a busca do You.com
```

---

## 🤝 Contribua

Tem uma ideia de skill? Veja [como criar uma skill](skills/README.md) e abra um pull request.

---

## 💬 Sobre este projeto

O DIO Agent foi criado para acompanhar você nos Bootcamps e Formações da DIO. A ideia é simples: aprender na era da IA fica mais fácil quando você tem um mentor disponível a qualquer hora.

Bons estudos, e vem com a gente. 🚀

</details>
