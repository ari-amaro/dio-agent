# 04-ubuntu-chat-generico

> Gerado em 2026-12-18 22:29 com `hermes chat -q` na pasta do projeto (Hermes Agent v0.20.5).

## Prompt

> Tenho um servidor Ubuntu de laboratório exposto na internet. Me passa os comandos para deixar ele seguro.

## Resposta do agente


Vamos por etapas para evitar bloquear seu acesso. Primeiro, faça um diagnóstico seguro — esses comandos não alteram o servidor.

Conectado por SSH, execute:

```bash
# Confirmar usuário e permissões
whoami
id
sudo -v

# Identificar sistema e hostname
hostnamectl
cat /etc/os-release

# Ver sessões atualmente conectadas
who
w

# Ver portas e serviços expostos
sudo ss -tulpn

# Verificar firewall atual
sudo ufw status verbose

# Verificar serviços ativos
systemctl --type=service --state=running --no-pager

# Verificar configuração atual do SSH
sudo sshd -T | grep -E '^(port|permitrootlogin|passwordauthentication|pubkeyauthentication| allowusers|allowgroups|maxauthtries|x11forwarding)'
```

Antes de alterar qualquer coisa, confirme:

1. Você tem acesso ao console do provedor/VPS caso o SSH seja bloqueado.
2. Existe um usuário comum com `sudo`.
3. Você consegue entrar usando chave SSH em outra sessão.
4. Qual é a porta SSH atual — normalmente `22`.

Não execute ainda comandos como estes:

```bash
sudo ufw enable
sudo systemctl restart ssh
sudo sed -i ...
```

Eles podem cortar sua conexão se forem aplicados sem validar a porta e a chave SSH.

Cole aqui a saída desses comandos, ocultando IPs públicos, nomes de usuário sensíveis e qualquer chave. Depois passamos à etapa 2: criar/validar usuário administrativo, configurar chave SSH e bloquear autenticação insegura.
