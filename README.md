# UniDIN - Sistema de Gerenciamento Acadêmico

O UniDIN é um sistema de gerenciamento acadêmico desenvolvido
em Python, utilizando o framework Flask e o banco de dados SQLite.

Este projeto foi utilizado para a realização de análises de
vulnerabilidades de segurança e aplicação de técnicas de mitigação,
como parte da disciplina de Segurança da Informação.


## Informações

- **Instituição:** Universidade Estadual de Maringá (UEM)
- **Curso:** Ciência da Computação
- **Disciplina:** Segurança da Informação
- **Professor:** Alisson Renan Svaigen
- **Ano:** 2026

## Autores

| Nome | RA |
|------|----|
| Gabriel Rodrigues Gomes | 139159 |
| Letícia Akemi Nakahati Vieira | 140535 |
| Vinicius Taguchi Okada | 140064 |

## Requisitos

- Python 3.10 ou superior
- pip

### Instalar as dependências

```bash
pip install -r requirements.txt
```

## Execução da aplicação

Execute o seguinte comando:

```bash
python app.py
```

Acesse a aplicação pelo navegador:

http://127.0.0.1:5000

O banco de dados `unidin.db` é criado e populado
automaticamente na primeira execução.

## Segurança da aplicação

Durante o desenvolvimento deste trabalho, foram analisadas
as seguintes vulnerabilidades:

- Injeção de SQL no mecanismo de autenticação
- Injeção de SQL na funcionalidade de busca
- XSS armazenado no mural
- XSS armazenado via upload de arquivos
- CSRF por página externa
- Ausência de limitação de tentativas de autenticação
- Exposição de credenciais na URL
- Armazenamento de senhas com SHA-512 sem salt

As vulnerabilidades identificadas e suas respectivas técnicas
de mitigação estão documentadas nos relatórios do trabalho.
