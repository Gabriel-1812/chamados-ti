-- Testes das constraints: TODOS os comandos abaixo DEVEM FALHAR.
-- Rode depois do 01 e do 02 (os testes usam os ids dos dados de exemplo).
--
-- Se algum comando PASSAR, a constraint correspondente não está funcionando:
-- rode o 01 e o 02 de novo antes de continuar (o comando que passou sujou os dados).
--
-- Os erros de ENUM (testes 10 e 11) dependem do modo estrito do MySQL
-- (STRICT_TRANS_TABLES, padrão no MySQL 8). Confira com: SELECT @@sql_mode;

USE chamados_ti;

-- ===========================================================================
-- usuarios
-- ===========================================================================

-- 1. E-mail repetido (UNIQUE).
-- Esperado: ERRO 1062 Duplicate entry 'ana.lima@exemplo.com' for key 'usuarios.email'
INSERT INTO usuarios (nome, email, senha_hash, perfil)
VALUES ('Ana Clone', 'ana.lima@exemplo.com', 'hash_fake', 'ATENDENTE');

-- 2. Perfil fora do ENUM.
-- Esperado: ERRO 1265 Data truncated for column 'perfil'
INSERT INTO usuarios (nome, email, senha_hash, perfil)
VALUES ('Eva Admin', 'eva@exemplo.com', 'hash_fake', 'ADMIN');

-- 3. Usuário sem senha (NOT NULL).
-- Esperado: ERRO 1048 Column 'senha_hash' cannot be null
INSERT INTO usuarios (nome, email, senha_hash, perfil)
VALUES ('Fabio Sem Senha', 'fabio@exemplo.com', NULL, 'SOLICITANTE');

-- ===========================================================================
-- chamados
-- ===========================================================================

-- 4. Chamado sem solicitante (NOT NULL).
-- Esperado: ERRO 1048 Column 'id_solicitante' cannot be null
INSERT INTO chamados (id_solicitante, prioridade, titulo, descricao)
VALUES (NULL, 'BAIXA', 'Sem dono', 'Chamado sem solicitante');

-- 5. Solicitante que não existe (FK).
-- Esperado: ERRO 1452 Cannot add or update a child row: a foreign key constraint fails
INSERT INTO chamados (id_solicitante, prioridade, titulo, descricao)
VALUES (999, 'BAIXA', 'Fantasma', 'Solicitante inexistente');

-- 6. Atendente que não existe (FK).
-- Esperado: ERRO 1452 Cannot add or update a child row: a foreign key constraint fails
INSERT INTO chamados (id_solicitante, id_atendente, prioridade, titulo, descricao)
VALUES (2, 999, 'BAIXA', 'Atendente fantasma', 'Atendente inexistente');

-- 7. Título vazio (CHECK).
-- Esperado: ERRO 3819 Check constraint 'chamados_chk_1' is violated
INSERT INTO chamados (id_solicitante, prioridade, titulo, descricao)
VALUES (2, 'BAIXA', '', 'Título vazio');

-- 8. Título só com espaços (CHECK com TRIM).
-- Esperado: ERRO 3819 Check constraint 'chamados_chk_1' is violated
INSERT INTO chamados (id_solicitante, prioridade, titulo, descricao)
VALUES (2, 'BAIXA', '     ', 'Título só com espaços');

-- 9. Chamado sem descrição (NOT NULL).
-- Esperado: ERRO 1048 Column 'descricao' cannot be null
INSERT INTO chamados (id_solicitante, prioridade, titulo, descricao)
VALUES (2, 'BAIXA', 'Sem descrição', NULL);

-- 10. Status fora do ENUM.
-- Esperado: ERRO 1265 Data truncated for column 'status'
UPDATE chamados SET status = 'PENDENTE' WHERE id = 1;

-- 11. Prioridade fora do ENUM.
-- Esperado: ERRO 1265 Data truncated for column 'prioridade'
INSERT INTO chamados (id_solicitante, prioridade, titulo, descricao)
VALUES (2, 'URGENTE', 'Prioridade inválida', 'Prioridade fora da lista');

-- ===========================================================================
-- historico_chamados
-- ===========================================================================

-- 12. Histórico de chamado que não existe (FK).
-- Esperado: ERRO 1452 Cannot add or update a child row: a foreign key constraint fails
INSERT INTO historico_chamados (id_chamado, id_usuario_alteracao, status_anterior, status_novo)
VALUES (999, 1, 'ABERTO', 'EM_ANDAMENTO');

-- 13. Histórico com usuário que não existe (FK).
-- Esperado: ERRO 1452 Cannot add or update a child row: a foreign key constraint fails
INSERT INTO historico_chamados (id_chamado, id_usuario_alteracao, status_anterior, status_novo)
VALUES (1, 999, 'ABERTO', 'EM_ANDAMENTO');

-- 14. Histórico sem status novo (NOT NULL).
-- Esperado: ERRO 1048 Column 'status_novo' cannot be null
INSERT INTO historico_chamados (id_chamado, id_usuario_alteracao, status_anterior, status_novo)
VALUES (1, 1, 'ABERTO', NULL);

-- 15. "Mudança" que não muda nada (CHECK status_anterior <> status_novo).
-- Esperado: ERRO 3819 Check constraint 'historico_chamados_chk_1' is violated
INSERT INTO historico_chamados (id_chamado, id_usuario_alteracao, status_anterior, status_novo)
VALUES (1, 1, 'ABERTO', 'ABERTO');

-- ===========================================================================
-- ON DELETE RESTRICT: ninguém some do banco
-- ===========================================================================

-- 16. Apagar usuário que é solicitante de chamados.
-- Esperado: ERRO 1451 Cannot delete or update a parent row: a foreign key constraint fails
DELETE FROM usuarios WHERE id = 2;

-- 17. Apagar usuário inativo que ainda tem chamado e histórico (é por isso que ele é desativado).
-- Esperado: ERRO 1451 Cannot delete or update a parent row: a foreign key constraint fails
DELETE FROM usuarios WHERE id = 4;

-- 18. Apagar usuário que só aparece como atendente e no histórico.
-- Esperado: ERRO 1451 Cannot delete or update a parent row: a foreign key constraint fails
DELETE FROM usuarios WHERE id = 1;

-- 19. Apagar chamado que tem histórico (chamado não se apaga, se cancela).
-- Esperado: ERRO 1451 Cannot delete or update a parent row: a foreign key constraint fails
DELETE FROM chamados WHERE id = 7;

-- 20. Trocar o id de um usuário referenciado (ON UPDATE padrão também é RESTRICT).
-- Esperado: ERRO 1451 Cannot delete or update a parent row: a foreign key constraint fails
UPDATE usuarios SET id = 50 WHERE id = 3;
