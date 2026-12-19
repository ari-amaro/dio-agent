# 06 - Outro cenário: Redis sem senha (configuração insegura)

> Conversa gerada em 2026-12-18 22:36 com Hermes Agent v0.20.5, terminal aberto na pasta do projeto. Cada turno é uma mensagem real enviada ao agente (`hermes chat -q`, retomando a mesma sessão).

## Turno 1

**Estudante:**

> Deixei o Redis rodando sem senha na minha VM de estudos. Isso é um problema?

**DIO Agent:**


A VM está acessível apenas localmente/na sua rede privada, ou possui alguma porta exposta à internet?

## Turno 2

**Estudante:**

> A VM é minha, roda Debian 12 num VirtualBox em modo bridge, então outros aparelhos da rede de casa enxergam ela. O Redis escuta em 0.0.0.0:6379 e uso só para um projeto de estudo com cache de sessões.

**DIO Agent:**


## Análise de vulnerabilidade

**Alvo:** Redis em Debian 12, VM própria no VirtualBox em modo bridge, acessível pela rede doméstica  
**Vulnerabilidade:** Redis sem autenticação — CWE-306, ausência de autenticação em função crítica  
**Onde:** serviço Redis escutando em `0.0.0.0:6379`  
**MITRE ATT&CK:** T1046 — Network Service Scanning, como etapa de descoberta na rede

| Critério | Nota | Justificativa |
|---|---|---|
| Impacto | Alto | Quem acessar o Redis pode ler, alterar ou apagar dados. Como há sessões, tokens podem permitir acesso às contas do projeto. Atinge confidencialidade, integridade e disponibilidade. |
| Probabilidade | Média | A porta está acessível a outros dispositivos da rede. A exploração é simples, mas depende de alguém estar conectado ou de outro dispositivo da rede já estar comprometido. |
| Severidade | Alta | Impacto alto combinado com probabilidade média. |

**Como seria explorada:**  
Um dispositivo da rede poderia descobrir a porta 6379 e conectar-se diretamente, sem precisar de senha. A pessoa poderia consultar chaves de sessão, modificar valores, apagar o cache ou interromper o serviço. Se o Redis estiver configurado para aceitar comandos administrativos, o risco pode ser ainda maior.

O fato de ser “só uma rede de casa” reduz o risco em relação à internet, mas não elimina a exposição: celulares, notebooks, dispositivos IoT, visitantes ou uma rede Wi-Fi comprometida podem alcançar a VM.

**Correção recomendada:**

1. **Contenção imediata:** não deixe o Redis acessível a toda a rede. Se a aplicação roda na mesma VM, faça o Redis escutar apenas em `127.0.0.1`.  
2. Se a aplicação roda em outro dispositivo, permita acesso somente ao IP desse dispositivo, usando o firewall da VM e uma regra de rede restritiva.  
3. Ative autenticação com ACL do Redis ou senha forte. A autenticação deve ser uma camada adicional, não substituta do firewall.  
4. Desabilite ou restrinja comandos administrativos que o projeto não precisa.  
5. Verifique se os dados de sessão realmente precisam ficar no Redis e evite armazenar informações mais sensíveis do que o necessário.  
6. Depois de corrigir, considere todas as sessões potencialmente expostas como comprometidas e gere novas sessões/tokens.

**Observação:** o `protected-mode` pode bloquear conexões remotas em algumas configurações, mas não é seguro presumir que ele está protegendo você quando o Redis foi explicitamente configurado para escutar em `0.0.0.0`. Isso precisa ser confirmado na configuração e em um teste controlado.

**Como validar:**  
Depois da mudança, confirme que somente o cliente autorizado consegue conectar. De outro dispositivo da rede, a conexão ao Redis deve ser recusada; a aplicação autorizada deve continuar funcionando. Também confira se o Redis não está mais aceitando comandos sem autenticação.

Em resumo: **sim, é um problema**, embora provavelmente não seja uma emergência de internet pública. Para um projeto que armazena sessões, eu corrigiria antes de continuar usando.

Para confirmar o aprendizado: por que restringir o endereço de escuta ou o firewall é importante mesmo depois de configurar uma senha?

## Turno 3

**Estudante:**

> Não tem firewall na VM e eu acesso o Redis só de dentro da própria VM. Pode fechar a análise.

**DIO Agent:**


## Análise de vulnerabilidade — encerrada

**Alvo:** Redis em Debian 12, VM própria no VirtualBox em modo bridge  
**Vulnerabilidade:** Redis sem autenticação — CWE-306  
**Onde:** Redis escutando em `0.0.0.0:6379`  
**MITRE ATT&CK:** T1046 — Network Service Scanning

| Critério | Nota | Justificativa |
|---|---|---|
| Impacto | Alto | O Redis contém sessões e permite leitura, alteração ou exclusão dos dados. |
| Probabilidade | Média | A VM está acessível pela rede doméstica e não possui firewall. |
| Severidade | Alta | Serviço sem autenticação, exposto à rede, com dados de sessão. |

**Conclusão:** o risco existe porque `0.0.0.0` expõe o Redis a outros dispositivos da rede, mesmo que você só o utilize dentro da VM.

**Correção recomendada:** como o Redis é acessado exclusivamente dentro da própria VM, faça-o escutar apenas em `127.0.0.1`. Opcionalmente, configure autenticação como defesa adicional. Não é necessário expor a porta à rede.

**Validação:** confirme que a aplicação continua conectando localmente e que dispositivos externos não conseguem acessar o Redis.

Análise concluída.

