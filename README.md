REPOSITÓRIO PARA DESENVOLVIMENTO DO PROJETO DE CHAMADOS DE TI

## Como rodar
1. `python -m venv .venv` e ative: `.venv\Scripts\activate`
2. `pip install -r requirements.txt`
3. Rode `sql/00_criar_banco.sql` no MySQL
4. Copie `.env.example` para `.env` e preencha
5. `python -m scripts.teste_conexao`