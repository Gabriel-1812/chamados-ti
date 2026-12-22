-- Dados fictícios para desenvolvimento e testes manuais.
-- Rode DEPOIS do 01_criar_tabelas.sql (o 01 apaga e recria as tabelas, então o 02 sempre parte do zero).
-- IDs explícitos para as FKs ficarem previsíveis. Datas explícitas para o histórico ter ordem clara.
-- Senhas: 'hash_fake' é só um marcador. O hash de verdade entra no Card 05.

USE chamados_ti;

-- ---------------------------------------------------------------------------
-- Usuários: 1 atendente, 2 solicitantes ativos e 1 solicitante INATIVO
-- (o Diego tem chamado antigo, por isso foi desativado em vez de apagado).
-- ---------------------------------------------------------------------------
INSERT INTO usuarios (id, nome, email, senha_hash, perfil, status, criado_em) VALUES
(1, 'Ana Lima',      'ana.lima@exemplo.com',      'hash_fake', 'ATENDENTE',   'ATIVO',   '2026-12-01 08:00:00'),
(2, 'Bruno Souza',   'bruno.souza@exemplo.com',   'hash_fake', 'SOLICITANTE', 'ATIVO',   '2026-12-01 08:10:00'),
(3, 'Carla Mendes',  'carla.mendes@exemplo.com',  'hash_fake', 'SOLICITANTE', 'ATIVO',   '2026-12-01 08:20:00'),
(4, 'Diego Ferraz',  'diego.ferraz@exemplo.com',  'hash_fake', 'SOLICITANTE', 'INATIVO', '2026-12-01 08:30:00');

-- ---------------------------------------------------------------------------
-- Chamados: todos os status e prioridades aparecem; 3 sem atendente.
-- atualizado_em = momento da última mudança registrada no histórico.
-- ---------------------------------------------------------------------------
INSERT INTO chamados (id, id_solicitante, id_atendente, status, prioridade, titulo, descricao, aberto_em, atualizado_em) VALUES
(1, 2, NULL, 'ABERTO',       'ALTA',  'Impressora do financeiro não imprime', 'A impressora da sala do financeiro mostra erro de papel atolado, mas não tem papel preso.', '2026-12-15 09:00:00', '2026-12-15 09:00:00'),
(2, 3, NULL, 'ABERTO',       'BAIXA', 'Trocar mouse com defeito',              'O botão direito do mouse falha de vez em quando.',                                         '2026-12-15 10:30:00', '2026-12-15 10:30:00'),
(3, 2, 1,    'EM_ANDAMENTO', 'MEDIA', 'Instalar o Office no notebook novo',    'Notebook novo chegou sem o pacote Office instalado.',                                      '2026-12-14 14:00:00', '2026-12-14 15:00:00'),
(4, 3, 1,    'EM_ANDAMENTO', 'ALTA',  'Sem acesso à pasta de contratos',       'Ao abrir a pasta compartilhada de contratos aparece acesso negado.',                       '2026-12-10 08:30:00', '2026-12-12 09:00:00'),
(5, 3, 1,    'RESOLVIDO',    'MEDIA', 'E-mail não sincroniza no celular',      'O e-mail corporativo parou de sincronizar no celular desde ontem.',                        '2026-12-11 11:00:00', '2026-12-11 16:00:00'),
(6, 2, 1,    'FECHADO',      'BAIXA', 'Criar atalho do sistema na área de trabalho', 'Preciso de um atalho do sistema interno na área de trabalho.',                        '2026-12-08 09:00:00', '2026-12-09 08:00:00'),
(7, 3, NULL, 'CANCELADO',    'BAIXA', 'Monitor piscando',                      'O monitor começou a piscar depois da atualização do Windows.',                             '2026-12-09 13:00:00', '2026-12-09 13:40:00'),
(8, 4, 1,    'FECHADO',      'MEDIA', 'Configurar VPN para home office',       'Preciso acessar os arquivos do escritório de casa.',                                       '2026-12-02 10:00:00', '2026-12-03 09:00:00');

-- ---------------------------------------------------------------------------
-- Histórico: cada chamado tem o caminho completo, respeitando quem pode
-- fazer cada transição (seção 4 do planejamento):
--   abertura (NULL -> ABERTO)          : solicitante
--   ABERTO -> EM_ANDAMENTO (assumir)   : atendente
--   ABERTO -> CANCELADO                : solicitante dono
--   EM_ANDAMENTO -> RESOLVIDO          : atendente responsável
--   RESOLVIDO -> FECHADO               : solicitante dono
--   RESOLVIDO -> EM_ANDAMENTO (reabrir): solicitante dono
-- O último status_novo de cada chamado é igual ao chamados.status.
-- ---------------------------------------------------------------------------
INSERT INTO historico_chamados (id_chamado, id_usuario_alteracao, status_anterior, status_novo, alterado_em) VALUES
-- Chamado 1: só aberto
(1, 2, NULL,           'ABERTO',       '2026-12-15 09:00:00'),
-- Chamado 2: só aberto
(2, 3, NULL,           'ABERTO',       '2026-12-15 10:30:00'),
-- Chamado 3: aberto e assumido
(3, 2, NULL,           'ABERTO',       '2026-12-14 14:00:00'),
(3, 1, 'ABERTO',       'EM_ANDAMENTO', '2026-12-14 15:00:00'),
-- Chamado 4: resolvido, mas a solicitante reabriu (não ficou resolvido)
(4, 3, NULL,           'ABERTO',       '2026-12-10 08:30:00'),
(4, 1, 'ABERTO',       'EM_ANDAMENTO', '2026-12-10 09:15:00'),
(4, 1, 'EM_ANDAMENTO', 'RESOLVIDO',    '2026-12-11 17:00:00'),
(4, 3, 'RESOLVIDO',    'EM_ANDAMENTO', '2026-12-12 09:00:00'),
-- Chamado 5: resolvido, aguardando a solicitante confirmar
(5, 3, NULL,           'ABERTO',       '2026-12-11 11:00:00'),
(5, 1, 'ABERTO',       'EM_ANDAMENTO', '2026-12-11 11:20:00'),
(5, 1, 'EM_ANDAMENTO', 'RESOLVIDO',    '2026-12-11 16:00:00'),
-- Chamado 6: caminho completo até fechado
(6, 2, NULL,           'ABERTO',       '2026-12-08 09:00:00'),
(6, 1, 'ABERTO',       'EM_ANDAMENTO', '2026-12-08 10:00:00'),
(6, 1, 'EM_ANDAMENTO', 'RESOLVIDO',    '2026-12-08 11:30:00'),
(6, 2, 'RESOLVIDO',    'FECHADO',      '2026-12-09 08:00:00'),
-- Chamado 7: cancelado pela solicitante antes de alguém assumir
(7, 3, NULL,           'ABERTO',       '2026-12-09 13:00:00'),
(7, 3, 'ABERTO',       'CANCELADO',    '2026-12-09 13:40:00'),
-- Chamado 8: do Diego, fechado antes de ele ser desativado
(8, 4, NULL,           'ABERTO',       '2026-12-02 10:00:00'),
(8, 1, 'ABERTO',       'EM_ANDAMENTO', '2026-12-02 10:30:00'),
(8, 1, 'EM_ANDAMENTO', 'RESOLVIDO',    '2026-12-02 15:00:00'),
(8, 4, 'RESOLVIDO',    'FECHADO',      '2026-12-03 09:00:00');
