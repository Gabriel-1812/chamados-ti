USE chamados_ti;

DROP TABLE IF EXISTS historico_chamados;
DROP TABLE IF EXISTS chamados;
DROP TABLE IF EXISTS usuarios;

-- Cria tabela de usuários, duas opções de perfil (atendente e solicitante).
CREATE TABLE usuarios (
id INT PRIMARY KEY AUTO_INCREMENT,
nome VARCHAR(80) NOT NULL,
email VARCHAR(150) NOT NULL UNIQUE,
senha_hash VARCHAR(255) NOT NULL,
perfil ENUM('ATENDENTE', 'SOLICITANTE') NOT NULL,
status ENUM('ATIVO', 'INATIVO') NOT NULL DEFAULT 'ATIVO',
criado_em DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP
)ENGINE=InnoDB;

-- Cria tabela de chamados, relaciona um usuário solicitante e um usuário atendente (null até que seja definido o usuário atendente). Prioridades e status do chamado definidos.
CREATE TABLE chamados (
id INT PRIMARY KEY AUTO_INCREMENT,
id_solicitante INT NOT NULL,
id_atendente INT,
status ENUM('ABERTO', 'EM_ANDAMENTO', 'RESOLVIDO', 'FECHADO', 'CANCELADO') NOT NULL DEFAULT 'ABERTO',
prioridade ENUM('BAIXA', 'MEDIA', 'ALTA') NOT NULL,
titulo VARCHAR(150) NOT NULL CHECK (TRIM(titulo) <> ''),
descricao TEXT NOT NULL,
aberto_em DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
atualizado_em DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
FOREIGN KEY (id_solicitante) REFERENCES usuarios(id) ON DELETE RESTRICT,
FOREIGN KEY (id_atendente) REFERENCES usuarios(id) ON DELETE RESTRICT
)ENGINE=InnoDB;

-- Cria a tabela de histórico dos chamados, registra sempre que o status do chamado é modificado.
CREATE TABLE historico_chamados (
id INT PRIMARY KEY AUTO_INCREMENT,
id_chamado INT NOT NULL,
id_usuario_alteracao INT NOT NULL,
status_anterior ENUM('ABERTO', 'EM_ANDAMENTO', 'RESOLVIDO', 'FECHADO', 'CANCELADO'),
status_novo ENUM('ABERTO', 'EM_ANDAMENTO', 'RESOLVIDO', 'FECHADO', 'CANCELADO') NOT NULL,
alterado_em DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
FOREIGN KEY (id_chamado) REFERENCES chamados(id) ON DELETE RESTRICT,
FOREIGN KEY (id_usuario_alteracao) REFERENCES usuarios(id) ON DELETE RESTRICT,
CHECK(status_anterior <> status_novo)
)ENGINE=InnoDB;


