# Sistema de Rede de Cinemas

Projeto desenvolvido para a disciplina de Engenharia de Software.

## Descrição

Sistema de gerenciamento de uma rede de cinemas, com funcionalidades para cadastrar cinemas, filmes, sessões e registrar o público de cada sessão.

## Tecnologias utilizadas

- Python 3
- SQLite3 (banco de dados)
- Arquitetura MVC + Service + Repository

## Como executar

```bash
python main.py
```

O banco de dados `cinemas.db` é criado automaticamente na primeira execução.

## Estrutura do projeto

```
rede_cinemas/
├── main.py                     # Ponto de entrada
├── model/                      # Entidades do domínio
│   ├── cinema.py
│   ├── filme.py
│   ├── sessao.py
│   └── registro_publico.py
├── db/
│   └── database.py             # Conexão e criação das tabelas
├── repository/                 # Acesso ao banco de dados
│   ├── cinema_repository.py
│   ├── filme_repository.py
│   ├── sessao_repository.py
│   └── registro_repository.py
├── service/                    # Regras de negócio
│   ├── cinema_service.py
│   ├── filme_service.py
│   ├── sessao_service.py
│   └── registro_service.py
├── controller/                 # Ponte entre view e service
│   ├── cinema_controller.py
│   ├── filme_controller.py
│   ├── sessao_controller.py
│   └── registro_controller.py
├── view/
│   └── menu_view.py            # Interface de linha de comando
└── docs/
    ├── requisitos.md
    └── diagramas.md
```

## Funcionalidades

- Cadastrar e listar cinemas
- Cadastrar e listar filmes
- Criar e listar sessões (associando cinema e filme)
- Registrar público por sessão
- Consultar total de público por sessão, cinema ou filme
