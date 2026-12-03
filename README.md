# Projeto Flask com Docker e Docker Compose

**Instituto Federal de Educação, Ciência e Tecnologia de São Paulo – IFSP**  
**Campus Campos do Jordão**  
**Curso:** Técnico em Informática Integrado ao Ensino Médio  
**Disciplina:** Redes e Administração de Sistemas (RASI)  
**Professor:** Cesar Augusto de Moraes Costa  

**Alunos:** Pedro Luis Gonçalves da Silva e Guilherme  
**Data:** Novembro de 2026

---

## 1. Sobre o Projeto

Este projeto foi desenvolvido como parte do trabalho do 4º bimestre da disciplina de Redes e Administração de Sistemas (RASI).

O objetivo é demonstrar a utilização do Docker e Docker Compose para criar um ambiente de execução isolado, organizado e reproduzível para uma aplicação web desenvolvida em Python utilizando Flask.

O projeto utiliza uma arquitetura composta por três serviços principais:

- **Flask:** responsável pela aplicação web e pelo processamento das requisições.
- **MySQL:** responsável pelo armazenamento e gerenciamento dos dados.
- **Apache:** servidor web responsável por receber as requisições HTTP e encaminhá-las para a aplicação Flask.

A aplicação utiliza a imagem base obrigatória `python:3.14-slim`.

**Repositório de referência:**  
https://github.com/CesarAugusto88/RAS-Docker

**Repositório deste projeto:**  
https://github.com/pedrogsilvaifsp/projeto-flask.git

---

## 2. Tecnologias Utilizadas

| Tecnologia | Finalidade |
|---|---|
| Python 3.14 | Linguagem de programação |
| Flask 3.1.2 | Framework web |
| Docker | Containerização da aplicação |
| Docker Compose | Orquestração dos containers |
| MySQL 8.0 | Banco de dados |
| Apache HTTP Server 2.4 | Servidor web e proxy reverso |
| HTML | Estrutura das páginas |
| Ubuntu | Sistema operacional da máquina virtual |
| VirtualBox | Virtualização do ambiente |

---

## 3. Estrutura do Projeto

A organização dos arquivos está apresentada abaixo:

```text
projeto-flask/
│
├── app.py
├── Dockerfile
├── compose.yaml
├── requirements.txt
├── .env
├── httpd.conf
├── init.sql
│
└── templates/
    ├── index.html
    ├── sobre.html
    ├── contato.html
    └── alunos.html
```

### Descrição dos arquivos

- `app.py`: contém as rotas e a lógica da aplicação Flask, incluindo a conexão com o MySQL.
- `Dockerfile`: define as instruções necessárias para construir a imagem da aplicação.
- `compose.yaml`: configura os três serviços e a comunicação entre os containers.
- `requirements.txt`: lista as dependências Python.
- `.env`: armazena as variáveis de ambiente e credenciais.
- `httpd.conf`: configura o Apache como proxy reverso.
- `init.sql`: cria a tabela de alunos e insere registros iniciais.
- `templates/`: contém as páginas HTML da aplicação.

---

## 4. Configuração da Aplicação Flask

A aplicação foi desenvolvida utilizando o framework Flask.

Foram implementadas quatro rotas:

| Rota | Funcionalidade |
|---|---|
| `/` | Página inicial |
| `/sobre` | Apresentação da aplicação |
| `/contato` | Informações de contato |
| `/alunos` | Consulta dos alunos armazenados no MySQL |

A rota `/alunos` realiza uma consulta SQL utilizando o conector `mysql-connector-python` e apresenta os resultados dinamicamente na página HTML.

As credenciais do banco de dados são obtidas por meio de variáveis de ambiente, evitando deixar informações sensíveis diretamente no código-fonte.

---

## 5. Containerização com Docker

O Dockerfile utiliza a imagem `python:3.14-slim` como base.

Suas principais instruções são:

- `FROM`: define a imagem base.
- `WORKDIR`: estabelece o diretório de trabalho.
- `COPY`: copia os arquivos necessários para o container.
- `RUN`: instala as dependências do projeto.
- `EXPOSE`: documenta a porta utilizada pela aplicação.
- `CMD`: define o comando de inicialização.

Para construir a imagem individual da aplicação, utiliza-se:

```bash
docker build -t flask-app .
```

Para executar um container individual:

```bash
docker run -d -p 5000:5000 --name meu-flask flask-app
```

Para verificar os containers em execução:

```bash
docker ps
```

Para consultar os registros de execução:

```bash
docker logs meu-flask
```

---

## 6. Orquestração com Docker Compose

Na segunda etapa, o projeto foi ampliado para utilizar três containers integrados.

### 6.1 Serviço MySQL

Utiliza a imagem `mysql:8.0`.

É responsável pelo armazenamento dos dados dos alunos. O projeto utiliza um volume chamado `mysql_data`, permitindo preservar os dados mesmo quando os containers são recriados.

O arquivo `init.sql` é utilizado para criar a tabela `alunos` e inserir registros iniciais na primeira inicialização do banco de dados.

### 6.2 Serviço Flask

É construído utilizando o Dockerfile presente na raiz do projeto.

Recebe as configurações do arquivo `.env` e utiliza o serviço MySQL para realizar consultas.

O serviço depende da verificação de saúde do banco de dados para iniciar sua execução.

### 6.3 Serviço Apache

Utiliza a imagem `httpd:2.4`.

O Apache recebe as requisições pela porta 80 e encaminha essas requisições para a aplicação Flask, utilizando a configuração de proxy reverso presente no arquivo `httpd.conf`.

Dessa maneira, o usuário pode acessar a aplicação diretamente pelo endereço IP da máquina virtual, sem precisar informar a porta 5000.

---

## 7. Variáveis de Ambiente

O arquivo `.env` contém as configurações necessárias para a comunicação entre os serviços.

Exemplo de estrutura:

```env
DB_HOST=db
DB_NAME=meu_banco
DB_USER=flaskuser
DB_PASSWORD=sua_senha_flask
MYSQL_ROOT_PASSWORD=sua_senha_root
MYSQL_PASSWORD=sua_senha_flask
```

**Importante:** o arquivo `.env` contém credenciais e não deve ser publicado no GitHub. Para compartilhar o projeto, utilize um arquivo `.env.example` sem senhas reais.

---

## 8. Inicialização do Ambiente

Para iniciar todos os serviços, primeiro acesse o diretório do projeto:

```bash
cd ~/projeto-flask
```

Em seguida, execute:

```bash
docker compose up -d --build
```

Esse comando constrói a imagem Flask, cria os containers e inicia os serviços definidos no arquivo `compose.yaml`.

Para verificar o funcionamento:

```bash
docker compose ps
```

Para acompanhar os registros dos serviços:

```bash
docker compose logs
```

Para encerrar os serviços:

```bash
docker compose down
```

Para encerrar os serviços e também remover o volume com os dados do banco:

```bash
docker compose down -v
```

**Atenção:** o último comando apaga os dados persistidos no volume do MySQL.

---

## 9. Testes da Aplicação

Após iniciar os containers, a aplicação pode ser acessada pelo navegador utilizando o endereço IP da máquina virtual.

Endereço principal:

```text
http://IP_DA_VM
```

Também é possível testar as rotas individualmente:

```text
http://IP_DA_VM/
http://IP_DA_VM/sobre
http://IP_DA_VM/contato
http://IP_DA_VM/alunos
```

A página de alunos realiza uma consulta ao banco de dados MySQL e apresenta os registros cadastrados.

O projeto possui registros iniciais de exemplo inseridos pelo arquivo `init.sql`.

---

## 10. Arquitetura do Ambiente

O ambiente utiliza a seguinte organização:

```text
             NAVEGADOR
                 |
                 | HTTP - Porta 80
                 |
                 v
          +-------------+
          |    APACHE   |
          |  httpd:2.4  |
          +-------------+
                 |
                 | Proxy reverso
                 |
                 v
          +-------------+
          |    FLASK    |
          | Python 3.14 |
          +-------------+
                 |
                 | Consulta SQL
                 |
                 v
          +-------------+
          |    MYSQL    |
          |   mysql:8.0 |
          +-------------+
                 |
                 v
             mysql_data
```

A comunicação entre os serviços acontece pela rede interna criada automaticamente pelo Docker Compose.

---

## 11. Considerações Finais

O desenvolvimento deste projeto permitiu aplicar conhecimentos relacionados à virtualização, administração de sistemas, configuração de redes, acesso remoto via SSH e utilização de containers.

A utilização do Docker facilitou a criação de um ambiente isolado para executar a aplicação Flask, enquanto o Docker Compose permitiu integrar diferentes serviços em uma única estrutura.

A integração entre Flask, MySQL e Apache demonstrou como diferentes containers podem trabalhar em conjunto para disponibilizar uma aplicação web funcional.

Dessa forma, o projeto atende à proposta de utilizar tecnologias de containerização para criar um ambiente organizado, reproduzível e de fácil gerenciamento.

---

## 12. Referências

DOCKER. **Docker Documentation**. Disponível em: https://docs.docker.com/. Acesso em: nov. 2026.

DOCKER. **Docker Compose Documentation**. Disponível em: https://docs.docker.com/compose/. Acesso em: nov. 2026.

PALLETS PROJECTS. **Flask Documentation**. Disponível em: https://flask.palletsprojects.com/. Acesso em: nov. 2026.

MYSQL. **MySQL 8.0 Reference Manual**. Disponível em: https://dev.mysql.com/doc/refman/8.0/en/. Acesso em: nov. 2026.

APACHE SOFTWARE FOUNDATION. **Apache HTTP Server Documentation**. Disponível em: https://httpd.apache.org/docs/2.4/. Acesso em: nov. 2026.
