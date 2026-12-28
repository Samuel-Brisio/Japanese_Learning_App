# PostgreSQL — instalação, configuração e recuperação

**Projeto:** Japanese Learning App  
**Ambiente de referência:** Pop!_OS 24.04 LTS (Ubuntu Noble), Linux x86_64.  
**Última revisão:** 17/12/2026.

Este guia descreve a instalação do PostgreSQL nativo, a preparação do banco da aplicação e os procedimentos de backup, restauração e validação com Prisma. Os comandos foram adaptados da migração realizada do WSL para o Pop!_OS.

## 1. Configuração de referência

| Item | Valor |
|---|---|
| PostgreSQL | 17.x (17.11 no WSL; 17.12 no Pop!_OS) |
| Cluster | 17/main |
| Host | localhost |
| Porta | 5432 |
| Banco | japanese_learning |
| Usuário e proprietário | japanese_app |
| Encoding | UTF8 |
| Locale provider | libc |
| LC_COLLATE / LC_CTYPE | C.UTF-8 |
| Permissão adicional original | CREATEDB |
| ORM | Prisma 7.10.1 |
| Schema | public |

A versão secundária do PostgreSQL não precisa ser idêntica à do ambiente antigo: mantenha a série 17 atualizada. O procedimento pressupõe um ambiente local de desenvolvimento.

## 2. Instalação no Pop!_OS 24.04

Verifique primeiro o sistema e a instalação existente:

```bash
cat /etc/os-release
psql --version
apt-cache policy postgresql postgresql-17
dpkg -l | grep postgresql
```

No Ubuntu 24.04, o repositório padrão fornece PostgreSQL 16. Para instalar a série 17, use o repositório oficial PGDG. Se o repositório já estiver configurado, não o adicione novamente.

```bash
sudo apt update
sudo apt install -y curl ca-certificates
sudo install -d /usr/share/postgresql-common/pgdg
sudo curl --fail --show-error --location \
  -o /usr/share/postgresql-common/pgdg/apt.postgresql.org.asc \
  https://www.postgresql.org/media/keys/ACCC4CF8.asc

echo "deb [signed-by=/usr/share/postgresql-common/pgdg/apt.postgresql.org.asc] https://apt.postgresql.org/pub/repos/apt noble-pgdg main" \
  | sudo tee /etc/apt/sources.list.d/pgdg.list

sudo apt update
apt-cache policy postgresql-17
sudo apt install -y postgresql-17 postgresql-client-17
```

O codinome `noble-pgdg` é específico da base Ubuntu 24.04. Ajuste-o conforme a distribuição em outras instalações.

### 2.1. Validar o serviço

```bash
psql --version
sudo -u postgres psql -c "SHOW server_version;"
pg_lsclusters
systemctl status postgresql --no-pager
```

Resultado esperado: cluster `17/main` com status `online` e porta 5432. O serviço agregador `postgresql.service` pode apresentar `active (exited)`, sem representar falha. Para verificar o serviço específico:

```bash
systemctl status postgresql@17-main --no-pager
```

Se existir um cluster 17/main parado, inicie-o com `sudo pg_ctlcluster 17 main start`. Não recrie clusters que já contenham dados.

## 3. Preparar usuário e banco

Acesse o console:

```bash
sudo -u postgres psql
```

Confira os objetos existentes com `\du` e `\l`. Execute os comandos de criação apenas se o usuário e o banco ainda não existirem.

```sql
CREATE ROLE japanese_app WITH LOGIN CREATEDB;
\password japanese_app
```

Informe a senha interativamente. Use preferencialmente a senha original (se for uma restauração) ou escolha uma nova. A permissão CREATEDB reproduz o ambiente de desenvolvimento original e pode ser útil para o banco shadow do Prisma durante migrations de desenvolvimento. Para um ambiente de produção, utilize permissões mínimas e uma estratégia de migrations apropriada.

```sql
CREATE DATABASE japanese_learning
    WITH OWNER = japanese_app
    ENCODING = 'UTF8'
    LOCALE_PROVIDER = libc
    LC_COLLATE = 'C.UTF-8'
    LC_CTYPE = 'C.UTF-8'
    TEMPLATE = template0;

\l
\du
\q
```

### 3.1. Testar acesso da aplicação

```bash
psql -h localhost -p 5432 -U japanese_app \
  -d japanese_learning -W \
  -c "SELECT current_user, current_database();"
```

A saída deve identificar o usuário `japanese_app` e o banco `japanese_learning`.

## 4. Configurar o backend

Na raiz do repositório, restaure o arquivo privado do ambiente antigo ou crie `backend/.env` com os valores necessários.

```dotenv
DATABASE_URL="postgresql://japanese_app:SENHA_CODIFICADA@localhost:5432/japanese_learning?schema=public"
```

Substitua o marcador por sua senha, sem publicar credenciais. Caracteres especiais na senha devem ser percent-encoded na URL (por exemplo, `@` → `%40`, `#` → `%23`, `%` → `%25`). A senha digitada no psql é a senha original, não a forma codificada.

```bash
chmod 600 backend/.env
```

O arquivo de configuração do projeto, `backend/prisma7.config.ts`, utiliza a seguinte estrutura:

```typescript
import "dotenv/config";
import { defineConfig } from "prisma/config";

export default defineConfig({
  schema: "prisma/schema.prisma",
  migrations: {
    path: "prisma/migrations",
  },
  datasource: {
    url: process.env["DATABASE_URL"],
  },
});
```

O datasource de `prisma/schema.prisma` define apenas `provider = "postgresql"`. A URL usada por migrations vem da configuração acima.

## 5. Escolher o procedimento de inicialização

### A. Instalação nova, sem dados a preservar

Com o banco vazio, o backend configurado e as dependências JavaScript instaladas:

```bash
cd backend
npx prisma validate
npx prisma migrate deploy
npx prisma generate
npx prisma migrate status
```

Esse fluxo aplica as migrations já existentes no repositório; não recupera os registros do ambiente anterior. Se forem necessários dados iniciais, siga o procedimento de seed do projeto, caso exista.

### B. Migração de ambiente, com dados existentes

**Não execute as migrations antes da restauração de um backup completo.** O dump já contém tabelas, índices, constraints, dados e histórico das migrations.

## 6. Exportar o banco do ambiente antigo

Com o PostgreSQL original online:

```bash
umask 077
sudo -u postgres pg_dump -Fc japanese_learning \
  > "$HOME/japanese_learning.dump"
```

Verifique o arquivo:

```bash
ls -lh "$HOME/japanese_learning.dump"
pg_restore -l "$HOME/japanese_learning.dump" | head -30
```

O catálogo confirma que o arquivo é reconhecido e oferece uma visão do conteúdo; uma restauração de teste é a validação mais completa. Opcionalmente registre um hash para verificar a transferência:

```bash
sha256sum "$HOME/japanese_learning.dump"
```

Transfira o arquivo por um meio privado. O dump contém dados da aplicação e não deve ser commitado no Git. O dump desse banco não recupera a senha ou recria automaticamente a role global `japanese_app`.

## 7. Restaurar no ambiente novo

Pré-requisitos: usuário criado, banco vazio com o proprietário correto e arquivo de backup disponível. O exemplo pressupõe que a pasta de migração esteja em `~/japanese_app_migration`.

```bash
ls -lh ~/japanese_app_migration/japanese_learning.dump

sudo -u postgres pg_restore \
  --dbname=japanese_learning \
  --exit-on-error \
  --single-transaction \
  --verbose \
  < ~/japanese_app_migration/japanese_learning.dump
```

O redirecionamento permite que o shell do usuário leia o backup sem dar acesso ao diretório pessoal ao usuário postgres. A opção de transação única evita uma restauração parcialmente aplicada se ocorrer um erro.

Não restaure por cima de um banco populado usando este procedimento. Se já houver dados, preserve um backup e escolha uma estratégia específica para mesclar ou substituir os dados.

### 7.1. Verificar tabelas e registros

```bash
sudo -u postgres psql -d japanese_learning -c "\dt"

sudo -u postgres psql -d japanese_learning -c '
SELECT
  (SELECT COUNT(*) FROM public."user") AS users,
  (SELECT COUNT(*) FROM public.text) AS texts,
  (SELECT COUNT(*) FROM public._prisma_migrations) AS migrations;
'
```

Na migração de referência, o resultado foi:

| Tabela | Registros |
|---|---:|
| user | 1 |
| text | 7 |
| _prisma_migrations | 4 |

As tabelas estavam no schema public e pertenciam a japanese_app. Esses números são um exemplo histórico, não uma expectativa fixa em futuras restaurações; compare com o banco de origem.

### 7.2. Validar o Prisma após a restauração

Na raiz do projeto, com as dependências do backend instaladas:

```bash
cd backend
npx prisma --version
npx prisma validate
npx prisma migrate status
npx prisma generate
npm run build
```

O resultado esperado de migrate status, quando o código e o dump correspondem, é:

```text
Database schema is up to date!
```

Na migração de referência foram encontradas quatro migrations e o schema estava atualizado. Se houver migrations novas e pendentes, revise-as e preserve um backup antes de aplicar `npx prisma migrate deploy`. Não use `prisma migrate reset` para resolver divergências em um banco que contém dados.

## 8. Diagnóstico de erros comuns

| Sintoma | Diagnóstico e ação |
|---|---|
| psql não encontrado | Instale o cliente PostgreSQL 17. |
| postgresql-17 não encontrado no APT | Configure PGDG para noble e atualize o índice. |
| Conexão recusada | Verifique pg_lsclusters, o serviço específico e a porta. |
| datasource.url property is required | Confira o nome exato de backend/.env, DATABASE_URL e o carregamento dotenv. |
| P1000 Authentication failed | Confira se a senha da URL corresponde à senha definida no PostgreSQL e se está corretamente codificada. Teste com psql -W. |
| Migrations divergentes | Compare o histórico restaurado com os arquivos do repositório; não apague o banco como primeira tentativa. |
| Erro de objetos existentes ao restaurar | Confirme que o banco de destino está vazio; não remova objetos sem backup e decisão explícita. |

Testar carregamento sem imprimir credenciais:

```bash
cd backend
node -r dotenv/config -e 'console.log({defined: Boolean(process.env.DATABASE_URL)})'
```

Se for necessário redefinir a senha, use `sudo -u postgres psql`, depois `\password japanese_app` e atualize o arquivo .env. Não coloque a senha diretamente no comando de shell.

## 9. Operação cotidiana

```bash
pg_lsclusters
sudo systemctl start postgresql@17-main
sudo systemctl stop postgresql@17-main
```

Parar o serviço interrompe as conexões da aplicação. Para inspecionar o banco pelo console, utilize:

```bash
psql -h localhost -U japanese_app -d japanese_learning -W
```

Ou, a partir de backend, execute `npx prisma studio`.

## 10. Checklist

- [ ] PostgreSQL 17 instalado e cluster online.
- [ ] Role e banco criados com a configuração correta.
- [ ] Autenticação TCP testada.
- [ ] Backend/.env configurado e protegido.
- [ ] Banco inicializado via migrations ou restaurado via dump.
- [ ] Tabelas e registros verificados.
- [ ] Prisma validate e migrate status bem-sucedidos.
- [ ] Prisma Client gerado e backend compilado.
- [ ] Backup armazenado privadamente.

## Referências

- [PostgreSQL para Ubuntu](https://www.postgresql.org/download/linux/ubuntu/)
- [PostgreSQL 17 — pg_dump](https://www.postgresql.org/docs/17/app-pgdump.html)
- [PostgreSQL 17 — pg_restore](https://www.postgresql.org/docs/17/app-pgrestore.html)
- [Prisma — configuração](https://www.prisma.io/docs/orm/reference/prisma-config-reference)

Consulte também o guia de ambiente de desenvolvimento para instalação do mise, dos runtimes e das dependências.
