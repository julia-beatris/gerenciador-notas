create database if not exists gerenciador_notas;
use gerenciador_notas;

CREATE TABLE if not exists tb_alunos   (
 id_aluno INT NOT NULL PRIMARY KEY auto_increment,
 nome_aluno VARCHAR(30),
 turma VARCHAR(10),
 email VARCHAR(50)
);

CREATE TABLE if not exists tb_notas (
 id_notas INT NOT NULL PRIMARY KEY auto_increment,
 disciplina VARCHAR(100),
 nota01 FLOAT(10),
 nota02 FLOAT(10),
 nota03 FLOAT(10),
 media FLOAT(10),
 id_aluno INT 
);


CREATE TABLE if not exists tb_professores (
 id_professor INT NOT NULL    PRIMARY KEY    auto_increment,
 nome_professor VARCHAR(30),
 email VARCHAR(25),
 senha INT,
 senha02 INT,
 disciplina VARCHAR(50)
);


ALTER TABLE tb_notas ADD CONSTRAINT FK_tb_notas_0 FOREIGN KEY (id_aluno) REFERENCES tb_alunos (id_aluno);



#Exemplos para inserir dentro da tabela

use gerenciador_notas;

insert into tb_alunos (nome_aluno, turma, email)
values ("julia beatris", "2 ano B", "julia.b.santos10@edu.senai.br");


insert into tb_notas (aluno_id, disciplina, nota01, nota02, media)
values (1, "portugues", 10, 9, 9.5);


insert into tb_professores (nome_professor, email, senha)
values ("alex", "alex.s@senai", "12345");
