-- Consultas de exemplo da Central de Chamados.
-- Rode depois do 01 e do 02.

USE chamados_ti;

-- Consulta 1: histórico completo de um chamado, em ordem cronológica, com o nome de quem fez cada mudança.
-- Chamado 8 de exemplo

SELECT u.nome AS alterado_por, h.status_anterior, h.status_novo, h.alterado_em
FROM historico_chamados h
INNER JOIN usuarios u ON u.id = h.id_usuario_alteracao
WHERE h.id_chamado = 8
ORDER BY h.alterado_em, h.id;

-- Consulta 2: chamados com o nome do solicitante e do atendente.
-- Solicitante é obrigatório (INNER JOIN); atendente pode ser NULL (LEFT JOIN).
SELECT c.id, c.titulo, c.status, c.prioridade, sol.nome AS solicitante, COALESCE(aten.nome, '(sem atendente)') AS atendente
FROM chamados c
INNER JOIN usuarios sol ON sol.id = c.id_solicitante
LEFT JOIN usuarios aten ON aten.id = c.id_atendente
ORDER BY c.id;

-- Consulta 3: quantidade de chamados por status.
-- ORDER BY em ENUM segue a ordem da definição (a ordem do fluxo).
SELECT status, COUNT(*) AS qtde_chamados
FROM chamados
GROUP BY status
ORDER BY status;
