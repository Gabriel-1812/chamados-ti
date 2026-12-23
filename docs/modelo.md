# Modelo de dados

Banco `chamados_ti` (MySQL 8, InnoDB, utf8mb4). Três tabelas: usuários do sistema, os chamados e o histórico de cada mudança de status dos chamados.

## Diagrama

```mermaid
erDiagram
    usuarios ||--o{ chamados : "abre (id_solicitante)"
    usuarios |o--o{ chamados : "atende (id_atendente)"
    usuarios ||--o{ historico_chamados : "altera status (id_usuario_alteracao)"
    chamados ||--o{ historico_chamados : "tem (id_chamado)"

    usuarios {
        INT id PK
        VARCHAR nome "80, NOT NULL"
        VARCHAR email UK "150, NOT NULL"
        VARCHAR senha_hash "255, NOT NULL"
        ENUM perfil "ATENDENTE, SOLICITANTE"
        ENUM status "ATIVO, INATIVO (default ATIVO)"
        DATETIME criado_em "default CURRENT_TIMESTAMP"
    }

    chamados {
        INT id PK
        INT id_solicitante FK "NOT NULL"
        INT id_atendente FK "NULL até alguém assumir"
        ENUM status "ABERTO, EM_ANDAMENTO, RESOLVIDO, FECHADO, CANCELADO"
        ENUM prioridade "BAIXA, MEDIA, ALTA"
        VARCHAR titulo "150, CHECK não vazio"
        TEXT descricao "NOT NULL"
        DATETIME aberto_em "default CURRENT_TIMESTAMP"
        DATETIME atualizado_em "ON UPDATE CURRENT_TIMESTAMP"
    }

    historico_chamados {
        INT id PK
        INT id_chamado FK "NOT NULL"
        INT id_usuario_alteracao FK "NOT NULL"
        ENUM status_anterior "NULL só na abertura"
        ENUM status_novo "NOT NULL"
        DATETIME alterado_em "default CURRENT_TIMESTAMP"
    }
```

## Tabelas

| Tabela | Para que existe |
|---|---|
| `usuarios` | Quem usa o sistema. O perfil define o que cada um pode fazer; o status permite tirar o acesso sem apagar o usuário. |
| `chamados` | Cada pedido feito à TI: o que é, quem pediu, quem está atendendo, prioridade e em que ponto está. |
| `historico_chamados` | Uma linha por mudança de status: de qual para qual, quem mudou e quando. É a trilha de auditoria do chamado. |

## Chaves estrangeiras

Todas usam `ON DELETE RESTRICT`: o banco recusa apagar uma linha que outra tabela referencia. Usuário com chamados é desativado (`status = 'INATIVO'`) e chamado é cancelado (`status = 'CANCELADO'`), nunca apagados.

| FK | Aponta para | Por que `RESTRICT` |
|---|---|---|
| `chamados.id_solicitante` | `usuarios.id` | Um chamado não pode perder quem o abriu. |
| `chamados.id_atendente` | `usuarios.id` | Pode ser NULL (ninguém assumiu ainda), mas quando preenchido precisa apontar para alguém que continua existindo. |
| `historico_chamados.id_chamado` | `chamados.id` | Apagar o chamado apagaria a sua auditoria; por isso chamado não se apaga, se cancela. |
| `historico_chamados.id_usuario_alteracao` | `usuarios.id` | O histórico precisa continuar dizendo quem fez cada mudança, mesmo depois de a pessoa sair. |

## O que o banco não garante (fica para a aplicação)

- Que `id_atendente` aponte para um usuário com perfil `ATENDENTE`.
- Quais transições de status são permitidas e quem pode fazer cada uma (Cards 03 e 06).
- Que o status atual do chamado seja igual ao último `status_novo` do histórico (Card 06 grava os dois na mesma transação).

## Scripts

| Ordem | Arquivo | O que faz |
|---|---|---|
| 1 | `sql/00_criar_banco.sql` | Cria o banco vazio. |
| 2 | `sql/01_criar_tabelas.sql` | Apaga e recria as tabelas (pode rodar quantas vezes quiser). |
| 3 | `sql/02_dados_exemplo.sql` | 4 usuários, 8 chamados e o histórico de cada um. |
| — | `sql/testes_constraints.sql` | Comandos que **devem falhar**, um por regra do banco. |
| — | `sql/consultas.sql` | Consultas de exemplo (histórico de um chamado, lista com nomes, contagem por status). |
