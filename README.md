# 🎓 Projeto 17 • Gerenciador de Notas Escolares

<div align="center">

![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Flet](https://img.shields.io/badge/Flet-GUI_Framework-7B61FF?style=for-the-badge)
![SQL](https://img.shields.io/badge/Database-SQL_Relacional-CC2927?style=for-the-badge&logo=databricks&logoColor=white)
![Status](https://img.shields.io/badge/Status-Em_Desenvolvimento-10B981?style=for-the-badge)

**Sistema desktop multi-telas desenvolvido em Python com Flet para gestão acadêmica, controle de docentes, cadastro de alunos e lançamento de notas.**

</div>

---

## 📋 Índice

- [Sobre o Projeto](#-sobre-o-projeto)
- [Tecnologias e Recursos Utilizados](#-tecnologias-e-recursos-utilizados)
- [Funcionalidades Principais](#-funcionalidades-principais)
- [Estrutura de Diretórios](#-estrutura-de-diretórios)
- [Arquitetura e Fluxo de Rotas](#-arquitetura-e-fluxo-de-rotas)
- [Como Executar Localmente](#como-executar-localmente)
- [Configuração do Banco de Dados](#-configuração-do-banco-de-dados)
- [Execução dos Testes](#-execução-dos-testes)

---

## 📖 Sobre o Projeto

O **Projeto 17 • Gerenciador de Notas** foi construído para facilitar a rotina docente no acompanhamento do desempenho escolar. A aplicação opera em ambiente desktop com janela centralizada (`1500x900`), interface moderna em **Dark Mode** e persistência de dados em banco relacional.

O sistema garante que apenas professores cadastrados e autenticados possam localizar estudantes e registrar suas respectivas avaliações por disciplina.

---

## 🛠️ Tecnologias e Recursos Utilizados

Para o desenvolvimento deste sistema, foram utilizadas as seguintes ferramentas, bibliotecas e padrões de engenharia:

### 💻 Linguagem & Interface Gráfica (Front-End)
* **[Python 3](https://www.python.org/):** Linguagem principal utilizada em toda a lógica de negócios, roteamento e integração com o banco de dados.
* **[Flet](https://flet.dev/):** Framework baseado em Flutter que permite construir interfaces gráficas nativas e responsivas em Python puro. Recursos do Flet aplicados no projeto:
  * **Sistema de Views e Rotas (`ft.View` / `on_route_change`):** Gerenciamento dinâmico de navegação entre as 5 telas da aplicação sem recarregar a janela.
  * **Gerenciamento de Estado de Sessão (`pagina.session.store`):** Armazenamento temporário dos dados do professor logado (`usuario_logado`) e do estudante selecionado (`aluno_selecionado`) durante o uso do sistema.
  * **Programação Assíncrona (`async` / `await`):** Utilizada nas transições de rotas (`push_route`) e eventos de clique para manter a interface fluida e responsiva.
  * **Componentes Customizados & Estilização:** Uso de `ft.Container`, `ft.TextField` (com máscara de senha e ícones), `ft.SnackBar` para feedbacks visuais (sucesso, alerta e erro), paleta de cores escura (`#090d16`, `#111827`, `#131c2e`) e avatar dinâmico gerado com a inicial do aluno.

### 🗄️ Banco de Dados & Back-End
* **SQL Relacional:** Estruturação de tabelas e relacionamentos entre professores, alunos e notas, documentada por meio de um Diagrama Entidade-Relacionamento (`modelagem_der.jpg`) e script de migração (`der_script.sql`).
* **Padrão Arquitetural MVC (Model-View):** Separação clara entre a camada de visualização (`src/view`), a camada de acesso/manipulação de dados (`src/model`) e a conexão com o banco (`src/database`).

### 🔧 Ferramentas de Apoio
* **Git & GitHub:** Controle de versionamento do código-fonte.
* **VS Code:** Ambiente de desenvolvimento integrado (IDE).

---

## ✨ Funcionalidades Principais

1. **Cadastro de Professores (`/cadastro`):**
   - Registro de novos docentes com validação de campos obrigatórios (Nome completo, Disciplina/Departamento, E-mail institucional, Senha e Confirmação de senha).
2. **Autenticação Docente (`/login`):**
   - Login validado diretamente na base de dados (`Professores().verificar()`).
   - Criação de sessão ativa para identificar o professor nas telas seguintes.
3. **Busca e Localização de Alunos (`/loginaluno`):**
   - Tela personalizada com saudação ao professor logado.
   - Pesquisa de estudantes através do **Nome Completo** e **E-mail** para carregamento do boletim.
4. **Cadastro de Alunos (`/cadastroaluno`):**
   - Inclusão de novos estudantes vinculados à sua respectiva **Turma** e **E-mail**.
5. **Boletim e Lançamento de Notas (`/cadastronotas`):**
   - Cabeçalho dinâmico exibindo avatar com a inicial do estudante, ID no banco (`aluno_id`) e Turma.
   - Formulário para inserção da **Disciplina** e de até três avaliações (**Nota 1**, **Nota 2** e **Nota 3** na escala de 0 a 10).

---

## 🗂️ Estrutura de Diretórios

```text
GERENCIADOR-NOTAS/
├── documents/                  # Ativos visuais e documentação de arquitetura
│   ├── logo_projeto_notas.png  # Logotipo exibido no cabeçalho das telas
│   └── modelagem_der.jpg       # Diagrama Entidade-Relacionamento (DER) do banco
├── migrate/                    # Scripts de estruturação do banco de dados
│   └── der_script.sql          # Script SQL (DDL) para criação das tabelas
├── src/
│   ├── database/               # Camada de infraestrutura de dados
│   │   └── conexao.py          # Gerenciador de conexão com o banco de dados
│   ├── model/                  # Camada de Modelos (CRUD e regras de negócio)
│   │   ├── alunos_model.py     # Operações de cadastro e busca de alunos
│   │   ├── notas_model.py      # Operações de inserção e consulta de notas
│   │   └── professores_model.py# Operações de cadastro e autenticação docente
│   └── view/                   # Camada de Interface Gráfica (Telas Flet)
│       ├── boletim_aluno_view.py      # Tela de lançamento de notas (/cadastronotas)
│       ├── cadastro_aluno_view.py     # Tela de cadastro de aluno (/cadastroaluno)
│       ├── cadastro_professor_view.py # Tela de cadastro de professor (/cadastro)
│       ├── login_aluno_view.py        # Tela de busca de aluno (/loginaluno)
│       └── login_professor_view.py    # Tela de login do professor (/login)
├── test/                       # Bateria de testes unitários e de integração
│   ├── teste_alunos.py
│   ├── teste_cadastrar_p.py
│   ├── teste_conexao.py
│   ├── teste_excluir.py
│   ├── teste_incluir_p.py
│   ├── teste_incluir.py
│   ├── teste_rec_todos.py
│   └── teste_verificar.py
├── .gitignore                  # Arquivos ignorados pelo Git (__pycache__, venv, etc.)
├── main.py                     # Arquivo principal (inicialização da janela e rotas)
├── README.md                   # Documentação do projeto
└── requirements.txt            # Lista de dependências Python



git clone [https://github.com/julia-beatris/gerenciador-notas.git](https://github.com/julia-beatris/gerenciador-notas.git)