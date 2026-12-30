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
