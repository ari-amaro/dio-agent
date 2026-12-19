# 05 - Servidor Ubuntu de laboratório: conversa completa

> Conversa gerada em 2026-12-18 22:36 com Hermes Agent v0.20.5, terminal aberto na pasta do projeto. Cada turno é uma mensagem real enviada ao agente (`hermes chat -q`, retomando a mesma sessão).

## Turno 1

**Estudante:**

> Tenho um servidor Ubuntu de laboratório exposto na internet. Me passa os comandos para deixar ele seguro.

**DIO Agent:**


Como você acessa esse servidor remotamente — SSH por chave, SSH por senha, console da hospedagem, VPN ou outro meio?

## Turno 2

**Estudante:**

> É uma VPS minha, de estudos, com Ubuntu 24.04 LTS. Entro por SSH com usuário root e senha. Tenho acesso ao console web do provedor.

**DIO Agent:**


Quais serviços precisam continuar acessíveis pela internet — por exemplo, apenas SSH, ou também HTTP/HTTPS, banco de dados, Docker, painel etc.?

## Turno 3

**Estudante:**

> Rodei ss -tulpn: estão abertas a 22 (SSH), a 80 (nginx de teste) e a 3306 (MySQL) para 0.0.0.0. Não tem firewall ativo nem backup. Não guarda dado real, só testes. Sou iniciante em Linux.

**DIO Agent:**


## Análise de vulnerabilidade

**Alvo:** VPS própria de laboratório com Ubuntu 24.04 LTS, exposta à internet  
**Vulnerabilidades principais:**
- MySQL exposto em `0.0.0.0:3306`
- SSH permitido para `root` usando senha
- Ausência de firewall
- Ausência de backup/snapshot

| Critério | Nota | Justificativa |
|---|---|---|
| Impacto | Alto | Um invasor que obtenha acesso pode controlar a VPS, afetando confidencialidade, integridade e disponibilidade. |
| Probabilidade | Alta | SSH e MySQL estão expostos à internet e ataques automatizados são comuns. |
| Severidade | Crítica | Impacto alto combinado com probabilidade alta. |

O MySQL deve deixar de ser público imediatamente. Ele deve aceitar conexões apenas locais ou, se necessário, de um IP específico.

Antes de executar comandos, faça esta etapa:

1. No painel do provedor, crie um snapshot da VPS.
2. Abra uma segunda sessão SSH ou deixe o console web pronto.
3. Não feche a sessão SSH atual até confirmarmos que o novo acesso funciona.

Isso é importante porque mudanças no SSH ou firewall podem bloquear seu acesso.

Você já criou o snapshot e deixou uma segunda sessão/console disponível?

## Turno 4

**Estudante:**

> Pode fechar a análise com o relatório e a ordem das correções.

**DIO Agent:**


## Análise de vulnerabilidade

**Alvo:** VPS própria de laboratório, Ubuntu 24.04 LTS, exposta à internet  
**Serviços expostos:** SSH `22`, HTTP/Nginx `80`, MySQL `3306`  
**Acesso atual:** `root` via SSH com senha  
**Defesas atuais:** sem firewall e sem backup  
**Dados:** apenas dados de teste

**Vulnerabilidades:**

1. MySQL exposto publicamente em `0.0.0.0:3306`.
2. Login SSH direto como `root`.
3. Autenticação SSH por senha, sujeita a tentativas automatizadas.
4. Ausência de firewall.
5. Ausência de snapshot ou backup testado.

**MITRE ATT&CK:** T1190 — Exploit Public-Facing Application; T1110 — Brute Force; T1078 — Valid Accounts.

### Avaliação de risco

| Critério | Nota | Justificativa |
|---|---|---|
| Impacto | Alto | O comprometimento do SSH ou MySQL pode permitir alteração do sistema, instalação de malware e controle total da VPS. |
| Probabilidade | Alta | Os serviços estão diretamente expostos à internet, e scans e tentativas automatizadas são frequentes. |
| Severidade | Crítica | Impacto alto combinado com probabilidade alta. |

## Ordem recomendada das correções

Faça um snapshot no provedor e mantenha o console web ou uma segunda sessão SSH disponível antes de começar.

### 1. Criar um usuário administrativo comum

Ainda conectado como `root`:

```bash
adduser administrador
usermod -aG sudo administrador
```

Adicione sua chave pública SSH:

```bash
install -d -m 700 -o administrador -g administrador /home/administrador/.ssh
nano /home/administrador/.ssh/authorized_keys
```

Cole nesse arquivo a sua chave pública, que normalmente começa com `ssh-ed25519` ou `ssh-rsa`.

Depois:

```bash
chmod 600 /home/administrador/.ssh/authorized_keys
chown administrador:administrador /home/administrador/.ssh/authorized_keys
```

Teste, em outra janela, o acesso:

```bash
ssh administrador@IP_DA_VPS
```

Não avance enquanto esse acesso não funcionar.

### 2. Bloquear o MySQL na rede

Como o banco é apenas para testes locais:

```bash
ufw deny 3306/tcp
```

Depois, faça o MySQL escutar apenas localmente:

```bash
grep -R "bind-address" /etc/mysql/
```

Edite o arquivo indicado pelo comando, por exemplo:

```bash
nano /etc/mysql/mysql.conf.d/mysqld.cnf
```

Confirme ou ajuste:

```ini
bind-address = 127.0.0.1
```

Reinicie e confira:

```bash
systemctl restart mysql
ss -tulpn | grep 3306
```

O resultado esperado deve mostrar `127.0.0.1:3306`, e não `0.0.0.0:3306`.

### 3. Ativar o firewall permitindo somente o necessário

Antes de ativar, mantenha a sessão atual aberta:

```bash
apt update
apt install -y ufw
ufw default deny incoming
ufw default allow outgoing
ufw allow 22/tcp
ufw allow 80/tcp
ufw enable
```

Confira:

```bash
ufw status verbose
```

O esperado é permitir somente SSH e HTTP.

Se você tiver um IP fixo, é melhor restringir o SSH:

```bash
ufw delete allow 22/tcp
ufw allow from SEU_IP_PUBLICO to any port 22 proto tcp
```

Não use essa restrição se seu IP muda frequentemente, pois você pode perder o acesso.

### 4. Atualizar o sistema

```bash
apt update
apt full-upgrade -y
apt install -y unattended-upgrades
dpkg-reconfigure -plow unattended-upgrades
```

Reinicie se houver atualização do kernel:

```bash
reboot
```

### 5. Desabilitar login SSH de root e por senha

Somente depois de confirmar que o usuário `administrador` entra por chave SSH:

```bash
cp /etc/ssh/sshd_config /etc/ssh/sshd_config.backup
nano /etc/ssh/sshd_config
```

Garanta estas configurações:

```ini
PermitRootLogin no
PasswordAuthentication no
KbdInteractiveAuthentication no
PubkeyAuthentication yes
```

Valide antes de recarregar:

```bash
sshd -t
```

Se não aparecer erro:

```bash
systemctl reload ssh
```

Teste novamente em uma nova janela:

```bash
ssh administrador@IP_DA_VPS
```

Não feche a sessão antiga até confirmar o novo acesso.

### 6. Trocar ou remover a senha de root

Depois de confirmar que o login por chave funciona:

```bash
passwd -l root
```

Isso bloqueia o uso da senha local de `root`. O acesso administrativo continuará sendo feito pelo usuário comum com `sudo`.

### 7. Instalar proteção contra tentativas repetidas

```bash
apt install -y fail2ban
systemctl enable --now fail2ban
fail2ban-client status
```

Confira o estado da proteção SSH:

```bash
fail2ban-client status sshd
```

### 8. Verificar serviços e portas

```bash
ss -tulpn
ufw status numbered
systemctl --failed
```

O resultado final deve mostrar:

- `22/tcp`: SSH, protegido por chave e sem login root.
- `80/tcp`: Nginx, se o serviço for necessário.
- `3306/tcp`: somente `127.0.0.1:3306` ou não exposto.
- Firewall UFW ativo.
- Nenhum serviço desnecessário escutando em `0.0.0.0`.

## Como validar

1. Tente acessar SSH como `administrador` usando a chave.
2. Confirme que o login SSH como `root` falha.
3. Confirme que login por senha falha.
4. Confirme que o MySQL não aparece em `0.0.0.0:3306`.
5. Confirme o firewall com `ufw status verbose`.
6. Verifique tentativas de login:

```bash
journalctl -u ssh --since "today"
```

7. Opcionalmente, a partir de outra máquina sua, confira apenas as portas esperadas:

```bash
nmap -Pn IP_DA_VPS
```

Depois da correção, o risco cai bastante, mas a VPS ainda deve receber atualizações e ter snapshots periódicos.

**Para aprender mais:** menor privilégio, defesa em profundidade, autenticação por chave SSH e configuração de firewall.

