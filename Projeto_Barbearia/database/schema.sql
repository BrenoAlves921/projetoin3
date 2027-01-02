CREATE DATABASE IF NOT EXISTS barbearia_db
  CHARACTER SET utf8mb4
  COLLATE utf8mb4_unicode_ci;

USE barbearia_db;

CREATE TABLE IF NOT EXISTS servicos (
  id INT AUTO_INCREMENT PRIMARY KEY,
  nome VARCHAR(100) NOT NULL,
  descricao TEXT,
  preco DECIMAL(10,2) NOT NULL,
  duracao_min INT NOT NULL
);

INSERT INTO servicos (nome, descricao, preco, duracao_min) VALUES
  ('Corte Clássico', 'Corte tradicional à tesoura ou máquina.', 15.00, 30),
  ('Barba Completa', 'Aparar e modelar a barba com acabamento à navalha.', 12.00, 30),
  ('Corte + Barba', 'Corte de cabelo combinado com serviço completo de barba.', 24.00, 50),
  ('Corte Infantil', 'Corte de cabelo para crianças.', 12.00, 25);

CREATE TABLE IF NOT EXISTS barbeiros (
  id INT AUTO_INCREMENT PRIMARY KEY,
  nome VARCHAR(100) NOT NULL,
  email VARCHAR(120) UNIQUE NOT NULL,
  senha_hash VARCHAR(255) NOT NULL,
  especialidade VARCHAR(120)
);

-- Credenciais de teste apenas para desenvolvimento:
-- tiago@anavalha.pt / TiagoTeste123!
-- rafael@anavalha.pt / RafaelTeste123!
-- As senhas abaixo foram geradas com werkzeug.security.generate_password_hash.
INSERT INTO barbeiros (nome, email, senha_hash, especialidade)
SELECT
  'Tiago Mendes',
  'tiago@anavalha.pt',
  'scrypt:32768:8:1$EzM9wLEmMDl15lM6$c6ade546f6427d6de2245f9b94fb75b6d3f5c6fbd5b9edf09486bbf50212b4831faa37ee5ac673e397bb82c823aee20447947743ee4877632228a84a0a7bee10',
  'Corte clássico'
FROM DUAL
WHERE NOT EXISTS (
  SELECT 1 FROM barbeiros WHERE email = 'tiago@anavalha.pt'
);

INSERT INTO barbeiros (nome, email, senha_hash, especialidade)
SELECT
  'Rafael Costa',
  'rafael@anavalha.pt',
  'scrypt:32768:8:1$N5FAuMBXKYP8ZeAI$9b444664b428cd2de48c0c25241adee6c0f77b5dfc497f11867c2cae0d402250024d50bedb0a735d902508c0ab8b77a0245e7eeeb6c07240bc94747907f80b37',
  'Barba e acabamento'
FROM DUAL
WHERE NOT EXISTS (
  SELECT 1 FROM barbeiros WHERE email = 'rafael@anavalha.pt'
);

CREATE TABLE IF NOT EXISTS clientes (
  id INT AUTO_INCREMENT PRIMARY KEY,
  nome VARCHAR(100) NOT NULL,
  telefone VARCHAR(20) NOT NULL,
  email VARCHAR(120)
);

CREATE TABLE IF NOT EXISTS marcacoes (
  id INT AUTO_INCREMENT PRIMARY KEY,
  cliente_id INT NOT NULL,
  servico_id INT NOT NULL,
  barbeiro_id INT NULL,
  data_marcacao DATE NOT NULL,
  hora_marcacao TIME NOT NULL,
  estado VARCHAR(20) NOT NULL DEFAULT 'pendente',
  FOREIGN KEY (cliente_id) REFERENCES clientes(id),
  FOREIGN KEY (servico_id) REFERENCES servicos(id),
  CONSTRAINT fk_marcacoes_barbeiros
    FOREIGN KEY (barbeiro_id) REFERENCES barbeiros(id)
);

-- Migração pronta para bases criadas antes da tabela barbeiros.
-- Este bloco também pode ser executado novamente sem duplicar a coluna ou a FK.
USE barbearia_db;

CREATE TABLE IF NOT EXISTS barbeiros (
  id INT AUTO_INCREMENT PRIMARY KEY,
  nome VARCHAR(100) NOT NULL,
  email VARCHAR(120) UNIQUE NOT NULL,
  senha_hash VARCHAR(255) NOT NULL,
  especialidade VARCHAR(120)
);

SET @tem_coluna_barbeiro = (
  SELECT COUNT(*)
  FROM information_schema.COLUMNS
  WHERE TABLE_SCHEMA = DATABASE()
    AND TABLE_NAME = 'marcacoes'
    AND COLUMN_NAME = 'barbeiro_id'
);
SET @sql_migracao = IF(
  @tem_coluna_barbeiro = 0,
  'ALTER TABLE marcacoes ADD COLUMN barbeiro_id INT NULL',
  'SELECT 1'
);
PREPARE migracao FROM @sql_migracao;
EXECUTE migracao;
DEALLOCATE PREPARE migracao;

SET @tem_fk_barbeiro = (
  SELECT COUNT(*)
  FROM information_schema.KEY_COLUMN_USAGE
  WHERE TABLE_SCHEMA = DATABASE()
    AND TABLE_NAME = 'marcacoes'
    AND COLUMN_NAME = 'barbeiro_id'
    AND REFERENCED_TABLE_NAME = 'barbeiros'
    AND REFERENCED_COLUMN_NAME = 'id'
);
SET @sql_migracao = IF(
  @tem_fk_barbeiro = 0,
  'ALTER TABLE marcacoes ADD CONSTRAINT fk_marcacoes_barbeiros FOREIGN KEY (barbeiro_id) REFERENCES barbeiros(id)',
  'SELECT 1'
);
PREPARE migracao FROM @sql_migracao;
EXECUTE migracao;
DEALLOCATE PREPARE migracao;
