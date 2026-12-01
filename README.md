# Sistema de Reserva de Cadeiras para Auditório

## 1. Descrição do projeto

O projeto consiste em um sistema web de reserva de cadeiras para auditórios escolares, com o objetivo de organizar a distribuição dos assentos durante eventos, palestras, apresentações e outras atividades realizadas no ambiente escolar. A aplicação permite que os estudantes e servidores realizem reservas antecipadamente, escolham seus próprios lugares por meio de um mapa interativo e sentem-se próximos de colegas, evitando desorganização, disputas por assentos e superlotação do auditório.

## 2. Objetivos

- Evitar desorganização na entrada do auditório.
- Prevenir a superlotação do ambiente.
- Permitir que os estudantes escolham seus próprios lugares.
- Facilitar que amigos reservem cadeiras próximas.
- Garantir maior controle sobre a quantidade de pessoas presentes.
- Proporcionar mais organização e praticidade na realização de eventos escolares.

## 3. Funcionalidades implementadas

- **Cadastro e login:** autenticação de usuários utilizando nome completo, e-mail e matrícula do SUAP, com validação de dados e proteção de rotas.
- **Gerenciamento de eventos (CRUD):** criação, listagem, edição e exclusão de eventos, cada um gerando automaticamente seu próprio mapa de 30 cadeiras, distribuídas em cinco fileiras (A a E) e seis colunas (1 a 6).
- **Mapa visual de cadeiras:** representação gráfica dos assentos disponíveis e ocupados em cada evento.
- **Identificação por cores:** diferenciação visual entre cadeiras disponíveis, ocupadas por outros usuários e reservadas pelo usuário logado.
- **Reserva de cadeiras:** seleção de assentos disponíveis com confirmação imediata no banco de dados.
- **Cancelamento de reservas:** possibilidade de cancelar a própria reserva para liberar o lugar novamente.

## 4. Tecnologias utilizadas

- **Python 3:** linguagem de programação utilizada no back-end.
- **Django:** framework web utilizado na estruturação de rotas, visualizações, autenticação e ORM.
- **HTML5/CSS3:** utilizados na estruturação e estilização de páginas e templates.
- **SQLite:** banco de dados relacional local para persistência de usuários, eventos e reservas.
- **Git e GitHub:** ferramentas utilizadas para controle de versão e hospedagem do código-fonte.

## 5. Pré-requisitos

Para executar o projeto localmente, é necessário ter instalado na máquina:

- Python 3.10+ (com pip).
- Git.
- Navegador web (Google Chrome, Firefox, Edge, etc.).

## 6. Instalação e execução

Abra o terminal (Prompt de Comando, PowerShell ou terminal do VS Code) e execute os comandos abaixo na sequência:

### Passo 1 - Clonar o repositório

git clone https://github.com/elienais-sudo/Projeto_tasks.git
cd Projeto_tasks

### Passo 2 - Criar e ativar o ambiente virtual (`venv`)

**No Windows (PowerShell ou CMD):**

python -m venv venv
venv\Scripts\activate

**No Linux ou macOS:**

python3 -m venv venv
source venv/bin/activate

### Passo 3 - Instalar as dependências do projeto

pip install -r requirements.txt

### Passo 4 - Aplicar as migrações do banco de dados

python manage.py migrate

### Passo 5 - Criar um superusuário (opcional)

python manage.py createsuperuser

### Passo 6 - Iniciar o servidor local

python manage.py runserver

### Passo 7 - Acessar a aplicação

Abra o navegador e acesse:

- **Sistema principal:** http://127.0.0.1:8000/
- **Painel administrativo (Django Admin):** http://127.0.0.1:8000/admin/

> **Nota para testes:** Ao acessar http://127.0.0.1:8000/, clique em **Cadastrar** para criar uma conta. Depois, faça login para acessar as funcionalidades do sistema.

## 7. Considerações finais

O Sistema de Reserva de Cadeiras para Auditório busca facilitar a organização de eventos escolares por meio da tecnologia, oferecendo uma solução prática e intuitiva para o gerenciamento de assentos.

Com a possibilidade de visualizar e reservar cadeiras antecipadamente, o sistema contribui para uma melhor experiência dos participantes e para uma administração mais eficiente do espaço escolar.in):** `http://127.0.0.1:8000/admin/`

> **Nota para testes:** Ao acessar `http://127.0.0.1:8000/`, clique em **Cadastrar** p
