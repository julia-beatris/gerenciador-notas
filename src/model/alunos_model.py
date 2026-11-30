from src.database.conexao import Conexao

class Alunos:
    def __init__(self):
        pass

    @staticmethod
    def cadastrar(nome_aluno:str, turma:str, email:str) -> bool:
        conexao,cursor = Conexao().conectar()

        try:
            if conexao == None:
                print("Erro ao tentar conectar!!")
                return False
            
            cursor.execute("""
                            INSERT INTO tb_alunos(nome_aluno, turma, email)
                            VALUES(%s, %s,%s)
                        """,
                        [nome_aluno, turma, email])

            conexao.commit()
            conexao.close()

            return True 

        except Exception as e:
            print(f"ERRO AO INSERIR: {e}")
            return False

    @staticmethod
    def verificar(nome_aluno:str, turma:str, email:str) -> dict:
        conexao,cursor = Conexao().conectar()

        if conexao == None:
            print("Erro ao tentar conectar!!")
            return None

        cursor.execute("""
                         select nome_aluno, turma, email from tb_alunos
                         where nome_aluno = %s
                         and turma = %s
                         and email = %s
                        """,
                        [nome_aluno, turma, email])

        resultado= cursor.fetchone()

        conexao.close()
        return resultado

        

   