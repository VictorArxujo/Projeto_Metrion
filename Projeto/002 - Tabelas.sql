-- USE energia;

-- Tabela: tb_uf
CREATE TABLE tb_uf (
    id_uf INT NOT NULL,
    uf VARCHAR(50) NOT NULL,
    PRIMARY KEY (id_uf)
);

-- Tabela: tb_cliente
CREATE TABLE tb_cliente (
    id_cliente int NOT NULL,
    nome_cliente varchar(50) NOT NULL,
    id_uf int NOT NULL,
    CONSTRAINT tb_cliente_pk PRIMARY KEY (id_cliente),
    CONSTRAINT tb_cliente_tb_uf FOREIGN KEY (id_uf) REFERENCES tb_uf (id_uf)
);

-- Tabela: tb_gerador
CREATE TABLE tb_gerador (
    id_gerador int NOT NULL,
    nome_gerador varchar(50) NOT NULL,
    id_cliente int NOT NULL,
    CONSTRAINT tb_gerador_pk PRIMARY KEY (id_gerador),
    CONSTRAINT tb_gerador_tb_cliente FOREIGN KEY (id_cliente) REFERENCES tb_cliente (id_cliente)
);

-- Tabela: tb_registro_geracao
CREATE TABLE tb_registro_geracao (
    id_registro int NOT NULL,
    id_gerador int NOT NULL,
    data_registro date NOT NULL,
    geracao_energia_kWh decimal(10,2) NOT NULL,
    CONSTRAINT tb_registro_geracao_pk PRIMARY KEY (id_registro),
    CONSTRAINT tb_registro_geracao_tb_gerador FOREIGN KEY (id_gerador) REFERENCES tb_gerador (id_gerador)
);

