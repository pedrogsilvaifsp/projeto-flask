
CREATE TABLE IF NOT EXISTS alunos (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nome VARCHAR(100) NOT NULL,
    email VARCHAR(100) NOT NULL
);

INSERT INTO alunos (nome, email) VALUES
('Pedro', 'pedro@email.com'),
('Joao', 'joao@email.com'),
('Maria', 'maria@email.com');
