# Japanese Learning App — ambiente de desenvolvimento

**Ambiente de referência:** Pop!_OS 24.04 LTS, Bash, Linux x86_64.  
**Última revisão:** 17/12/2026.

Este guia registra a configuração de um ambiente de desenvolvimento a partir de um clone do repositório, incluindo Node.js, Python, backend, frontend e processamento de textos. A infraestrutura PostgreSQL está documentada separadamente em `PostgreSQL-Setup.md`.

## 1. Estrutura e ferramentas

```text
Japanese_Learning_App/
├── mise.toml
├── backend/
│   ├── package.json
│   ├── package-lock.json
│   ├── prisma7.config.ts
│   ├── prisma/
│   └── .env                 # privado
├── frontendWeb/
│   ├── package.json
│   ├── package-lock.json
│   └── .env.local           # privado
├── textProcessing/
│   ├── pyproject.toml
│   ├── uv.lock
│   ├── .venv/               # gerado localmente
│   └── tests/
└── docs/
```

| Ferramenta | Versão de referência | Responsabilidade |
|---|---|---|
| mise | 2026.12.9 (usada na migração) | Runtimes e tarefas |
| Node.js | 24.22.0 | Backend e frontend |
| npm | 11.19.1 | Dependências JavaScript |
| Python | 3.14.4 | Processamento de textos |
| uv | Fixar a versão instalada e testada | Dependências Python e ambiente virtual |
| Prisma | 7.10.1 | ORM e migrations |
| PostgreSQL | 17.x | Banco de dados |
| Fugashi | 1.5.2 | Análise morfológica |
| UniDic | pacote 1.1.0; dicionário 3.1.0+2021-08-31 | Dicionário japonês |

O número exato do uv foi fixado no ambiente local, mas não foi informado no registro da conversa. Consulte o `mise.toml` efetivo ou execute `uv --version` no ambiente instalado.

## 2. Preparar o sistema operacional

No Pop!_OS, instale Git, curl e as dependências de compilação do Python. O mise pode baixar versões pré-compiladas quando disponíveis.

```bash
sudo apt update
sudo apt install -y \
  git curl ca-certificates build-essential pkg-config \
  libssl-dev zlib1g-dev libbz2-dev libreadline-dev \
  libsqlite3-dev libncurses-dev xz-utils tk-dev \
  libffi-dev liblzma-dev libgdbm-dev libnss3-dev \
  libexpat1-dev uuid-dev
```

Na migração original, a compilação do Python falhou inicialmente por falta de OpenSSL, ncurses e readline. A instalação das bibliotecas de desenvolvimento resolveu o problema.

## 3. Instalar e configurar o mise

```bash
curl -fsSL https://mise.run | sh
~/.local/bin/mise --version
```

Revise os scripts de instalação remota conforme sua política de segurança. Abra o arquivo `~/.bashrc` (faça uma cópia antes de editar), e inclua a linha abaixo uma única vez:

```bash
eval "$(~/.local/bin/mise activate bash)"
```

Abra um novo terminal e verifique:

```bash
mise --version
mise doctor
```

### 3.1. Migração opcional de asdf para mise

Se já utiliza mise ou está começando do zero, ignore esta seção.

```bash
asdf plugin list
asdf list
cat ~/.tool-versions
grep -n 'asdf' ~/.bashrc ~/.profile ~/.bash_profile 2>/dev/null
cp ~/.bashrc ~/.bashrc.backup
```

Comente as linhas de inicialização do asdf (e eventuais ajustes de PATH relacionados), por exemplo:

```bash
# . $HOME/.asdf/asdf.sh
# . $HOME/.asdf/completions/asdf.bash
```

Ative mise conforme a seção anterior e abra um novo terminal. Mise pode ler .tool-versions existentes. Para preservar as versões globais do ambiente da migração:

```bash
cd ~
mise use -g node@20.13.0 python@3.11.2
```

Essas versões são antigas e foram preservadas por compatibilidade com outros projetos; elas não são a configuração desta aplicação nem uma recomendação para novos projetos.

Se o arquivo ~/.tool-versions ainda existir e não for necessário, guarde-o com outro nome, sem sobrescrever backups existentes. Valide:

```bash
mise ls
which node
which python
type -a asdf
echo "$PATH" | tr ':' '\n' | grep asdf
mise doctor
```

Os executáveis devem apontar para as instalações do mise. Somente depois de validar os demais projetos, mova ~/.asdf para um backup e decida se deseja remover esse backup. A pasta antiga pode conter runtimes e pacotes globais não recuperados.

### 3.2. Configuração global do mise

A configuração global fica em `~/.config/mise/config.toml`. Ela funciona como padrão fora de projetos e não precisa ser modificada para usar as versões específicas da aplicação.

## 4. Obter o projeto e instalar runtimes

Clone o repositório pelo seu endereço real (ou navegue até o clone existente):

```bash
cd ~/Documents/Developer/Japanese_Learning_App
```

O `mise.toml` na raiz deve conter as ferramentas abaixo, junto das tarefas:

```toml
[tools]
node = "24.22.0"
python = "3.14.4"
uv = "latest"
```

O valor latest é aceitável apenas para inicializar uma configuração sem versão definida. Em um repositório que já possui uma versão fixa e testada, conserve-a. Revise o arquivo e instale:

```bash
mise trust
mise install
mise ls
node --version
npm --version
python --version
uv --version
```

A saída esperada inclui Node v24.22.0 e Python 3.14.4. Se necessário e se estiver usando o Node do mise, alinhe o npm à versão original:

```bash
npm install -g npm@11.19.1
```

Não é necessário instalar NestJS CLI globalmente para executar os scripts do backend quando a CLI já está nas dependências locais. No ambiente anterior estavam instalados NestJS CLI 12.0.8 e Corepack 0.36.0; só restaure ferramentas globais caso sejam efetivamente necessárias.

Fixe a versão testada do uv na configuração, substituindo latest pela versão indicada por uv --version. Em seguida, confira `mise ls`. As versões globais de outros projetos não são alteradas por essa configuração.

## 5. Dependências e ambiente do backend

Na raiz:

```bash
cd backend
npm ci
```

O npm ci utiliza package-lock.json e não é destinado a atualizar dependências. Se falhar porque o manifesto e o lockfile divergem, revise o motivo em vez de atualizar o lockfile indiscriminadamente.

Restaure `backend/.env` com a configuração original. Para o banco, siga o guia PostgreSQL-Setup.md. Não versione senhas.

Depois que o banco tiver sido preparado ou restaurado:

```bash
npx prisma validate
npx prisma migrate status
npx prisma generate
npm run build
```

Em instalação nova, use as instruções de migrations do guia de PostgreSQL; em restauração, não aplique migrations antes do dump. Inicie o NestJS com:

```bash
npm run start:dev
```

## 6. Dependências e ambiente do frontend

Em outro terminal, a partir da raiz:

```bash
cd frontendWeb
npm ci
```

Restaure `frontendWeb/.env.local` com as variáveis que o código espera. Não presuma nomes de variáveis: confira os usos de import.meta.env nos arquivos do frontend.

```bash
grep -REn 'import\.meta\.env' src --include='*.ts' --include='*.tsx'
npm run dev
```

Abra a URL de desenvolvimento indicada por Vite. Se algum asset local não tiver sido versionado, recupere-o e confira se é realmente utilizado.

## 7. Processamento dos textos japoneses

### 7.1. Manifesto Python

O projeto usa Fugashi e UniDic para análise morfológica, requests para comunicação HTTP no script sendProcessedText.py e pytest para testes. O manifesto `textProcessing/pyproject.toml` deve manter as dependências diretas.

```toml
[project]
name = "text-processing"
version = "0.1.0"
description = "Japanese text processing and morphological analysis"
requires-python = ">=3.14.4,<3.15"
dependencies = [
    "fugashi==1.5.2",
    "unidic==1.1.0",
    "requests==2.34.2",
]

[dependency-groups]
dev = [
    "pytest==9.2.0",
]
```

Caso o arquivo já exista, não o recrie. Se precisar inicializar um projeto que ainda não tem manifesto:

```bash
cd textProcessing
uv init --bare --name text-processing --python 3.14.4
```

Ajuste o conteúdo conforme o manifesto acima. O comando uv add pode ser usado para novas dependências.

### 7.2. Instalar dependências

Dentro de textProcessing, com o runtime selecionado pelo mise:

```bash
# Primeira resolução (se uv.lock ainda não existir):
uv sync

# Instalações posteriores, com uv.lock versionado:
uv sync --locked

uv run python --version
```

O uv cria .venv e resolve as dependências do projeto. Confira que a versão do Python é 3.14.4. Não é necessário ativar o ambiente virtual manualmente ao utilizar uv run. Em uma nova resolução, dependências transitivas podem diferir do pip freeze original; depois de validar, versione uv.lock para preservar as versões resolvidas.

### 7.3. Instalar o dicionário UniDic

O pacote unidic não contém automaticamente o dicionário completo. Execute:

```bash
uv run python -m unidic download
```

O dicionário pode ocupar cerca de 775 MB descompactado. Valide a versão:

```bash
uv run python -c "import unidic; from pathlib import Path; print((Path(unidic.DICDIR) / 'version').read_text())"
```

Versão confirmada na migração:

```text
unidic-3.1.0+2021-08-31
```

O arquivo uv.lock fixa os pacotes Python, não necessariamente o conteúdo do dicionário baixado. Se precisar de reprodução byte a byte ou utilizar um dicionário personalizado, preserve uma cópia própria e registre seu hash.

### 7.4. Validação

Na pasta textProcessing:

```bash
uv run python -c "from fugashi import Tagger; print(list(Tagger()('日本語を勉強しています。')))"
uv run python -m pytest -v
```

Os testes do textProcessing passaram após a migração para Pop!_OS. Não é necessário iniciar o banco para testes que não dependem da API.

## 8. Automatizar pelo mise.toml

Adote tarefas compartilhadas na raiz do projeto. O exemplo abaixo pressupõe que uv.lock já foi gerado, revisado e versionado. Adicione a seção [tools] da seção 4 com a versão fixa de uv efetivamente usada; preserve quaisquer tarefas existentes adicionais.

```toml
[tasks."install:backend"]
description = "Install backend dependencies"
dir = "backend"
run = "npm ci"

[tasks."install:frontend"]
description = "Install frontend dependencies"
dir = "frontendWeb"
run = "npm ci"

[tasks."install:text"]
description = "Install text processing dependencies"
dir = "textProcessing"
run = "uv sync --locked"

[tasks."install:dictionary"]
description = "Download the Japanese UniDic dictionary"
dir = "textProcessing"
depends = ["install:text"]
run = "uv run python -m unidic download"

[tasks.setup]
description = "Install application dependencies"
depends = ["install:backend", "install:frontend", "install:dictionary"]

[tasks.backend]
description = "Start the backend development server"
dir = "backend"
run = "npm run start:dev"

[tasks.frontend]
description = "Start the frontend development server"
dir = "frontendWeb"
run = "npm run dev"

[tasks.dev]
description = "Start backend and frontend development servers"
depends = ["backend", "frontend"]

[tasks."test:text"]
description = "Run text processing tests"
dir = "textProcessing"
run = "uv run python -m pytest"

[tasks."db:generate"]
description = "Generate Prisma client"
dir = "backend"
run = "npx prisma generate"

[tasks."db:migrate"]
description = "Apply existing database migrations"
dir = "backend"
run = "npx prisma migrate deploy"

[tasks."db:studio"]
description = "Open Prisma Studio"
dir = "backend"
run = "npx prisma studio"
```

A tarefa setup instala dependências e solicita o download do dicionário; não configura o PostgreSQL nem restaura arquivos .env. O download pode ser repetido ao chamar setup. Use install:text separadamente quando não precisar baixar novamente o dicionário.

| Comando (na raiz) | Finalidade |
|---|---|
| mise tasks | Listar tarefas |
| mise install | Instalar as ferramentas configuradas |
| mise run setup | Instalar dependências dos três componentes |
| mise run install:backend | Instalar dependências do backend |
| mise run install:frontend | Instalar dependências do frontend |
| mise run install:text | Sincronizar o ambiente Python |
| mise run install:dictionary | Baixar o dicionário |
| mise run test:text | Testar o processamento |
| mise run db:generate | Gerar Prisma Client |
| mise run db:migrate | Aplicar migrations, quando apropriado |
| mise run db:studio | Abrir Prisma Studio |
| mise run backend | Iniciar backend |
| mise run frontend | Iniciar frontend |
| mise run dev | Iniciar ambos em paralelo |

A configuração proposta é baseada nas tarefas discutidas durante a migração. Confira a versão efetiva do arquivo e execute mise tasks para identificar diferenças.

## 9. Migrar de outro sistema operacional

Antes de abandonar o ambiente antigo, preserve o que não pode ser reconstruído pelo Git.

### 9.1. Inventário e backup

```bash
node --version
npm --version
python --version
python -m pip freeze
python -m pip list --not-required
npm list -g --depth=0
git status --short
git branch -vv
git stash list
git ls-files --others --ignored --exclude-standard --directory
```

Execute os comandos Python no venv antigo, dentro de textProcessing. Guarde a lista de dependências:

```bash
python -m pip freeze > requirements.txt
```

Esta lista é uma referência histórica, não necessariamente a lista de dependências diretas. Para PostgreSQL, siga o procedimento do guia separado (exportação com pg_dump).

Preserve de forma privada:
- backend/.env e frontendWeb/.env.local;
- dump do banco de dados;
- código, assets, textos, resultados ou dados não versionados que sejam importantes;
- dependências antigas e a versão do dicionário para conferência;
- commits locais, branches ou stashes que ainda não estiverem disponíveis no destino.

Não copie node_modules, ambientes virtuais inteiros nem arquivos de compilação: reinstale-os no sistema de destino.

### 9.2. Restaurar os arquivos privados no destino

Exemplo, a partir da raiz, considerando um backup em ~/japanese_app_migration:

```bash
cp -i ~/japanese_app_migration/backend.env backend/.env
cp -i ~/japanese_app_migration/frontend.env.local frontendWeb/.env.local
chmod 600 backend/.env frontendWeb/.env.local
```

Revise o conteúdo dos arquivos localmente e ajuste o necessário para o ambiente novo. Não publique os backups. Confira o nome exato (.env e .env.local): um arquivo com nome incorreto provocou falha ao carregar DATABASE_URL na migração original.

## 10. Git e reprodutibilidade

Versione os arquivos:
- mise.toml (com versões fixas);
- backend/package.json e backend/package-lock.json;
- frontendWeb/package.json e frontendWeb/package-lock.json;
- textProcessing/pyproject.toml e textProcessing/uv.lock;
- migrations do Prisma e documentação;
- modelos .env.example sem credenciais, contendo apenas variáveis realmente usadas pelo código.

Revise o .gitignore da raiz e de cada componente. Exemplo de entradas comuns:

```gitignore
node_modules/
.venv/
venv/
__pycache__/
*.pyc
dist/
*.tsbuildinfo
.env
.env.*
!.env.example
!.env.*.example
*.dump
```

O .gitignore não remove arquivos que já estão rastreados. Confira git status e git ls-files antes de retirar qualquer arquivo do índice. Não ignore assets ou dados de exemplo necessários ao projeto de forma indiscriminada.

## 11. Validação final da aplicação

1. Confirme PostgreSQL online e Prisma migrate status atualizado.
2. Gere Prisma Client e compile o backend.
3. Execute mise run backend e mise run frontend inicialmente em terminais diferentes.
4. Abra a URL do Vite e inspecione logs e erros de rede do navegador.
5. Valide o fluxo completo da aplicação.

Checklist:
- [ ] Node.js, npm, Python e uv correspondem às versões do projeto.
- [ ] Dependências do backend e frontend restauradas.
- [ ] UniDic correto e testes Python passando.
- [ ] PostgreSQL e autenticação da aplicação funcionando.
- [ ] Prisma Client gerado e backend compilado.
- [ ] Backend inicia sem erros.
- [ ] Frontend inicia sem erros.
- [ ] Comunicação frontend/backend funciona.
- [ ] Catálogo e abertura de textos japoneses funcionam.
- [ ] Furigana e preferências do usuário funcionam.
- [ ] Envio de um novo texto processado ao backend validado.
- [ ] Configuração, lockfiles e documentação revisados no Git.

Durante a migração de referência, os testes de textProcessing passaram e o fluxo de leitura (catálogo, abertura de textos, furigana e preferências) foi indicado como funcional. O envio de um novo texto pelo pipeline ainda não foi confirmado.

## Referências

- [Mise](https://mise.jdx.dev/getting-started.html)
- [uv](https://docs.astral.sh/uv/)
- [npm ci](https://docs.npmjs.com/cli/commands/npm-ci)
- [Fugashi](https://github.com/polm/fugashi)
- [UniDic](https://github.com/polm/unidic-py)
