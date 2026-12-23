REPOSITÓRIO PARA DESENVOLVIMENTO DO PROJETO DE CHAMADOS DE TI

## Como rodar
1. `python -m venv .venv` e ative: `.venv\Scripts\activate`
2. `pip install -r requirements.txt`
3. No MySQL, rode os scripts da pasta `sql/` nesta ordem:
   1. `00_criar_banco.sql`: cria o banco
   2. `01_criar_tabelas.sql`: cria as tabelas (apaga e recria se já existirem)
   3. `02_dados_exemplo.sql`: carrega os dados fictícios (opcional)
4. Copie `.env.example` para `.env` e preencha
5. `python -m scripts.teste_conexao`

## Banco de dados
O modelo (diagrama, tabelas, chaves e decisões) está em [docs/modelo.md](docs/modelo.md).
Para conferir as regras do banco, rode os comandos de `sql/testes_constraints.sql`: todos devem falhar.
