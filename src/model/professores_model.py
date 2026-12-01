from src.database.conexao import Conexao

class Professores:
    def __init__(self):
        pass

    @staticmethod
    def cadastrar(nome_professor:str, email:str, senha:int, senha02:int, disciplina:str) -> bool:
        conexao,cursor = Conexao().conectar()

        try:
            if conexao == None:
                print("Erro ao tentar conectar!!")
                return False
            
            cursor.execute("""
                            INSERT INTO tb_professores (nome_professor, email, senha, senha02, disciplina)
                            VALUES(%s, %s,%s,%s,%s)
                        """,
                        [nome_professor, email, senha, senha02,disciplina])

            conexao.commit()
            conexao.close()

            return True 

        except Exception as e:
            print(f"ERRO AO INSERIR: {e}")
            return False

    @staticmethod
    def verificar(nome_professor:str, email:str, senha:str, senha02: str, disciplina: str) -> dict:
        conexao,cursor = Conexao().conectar()

        if conexao == None:
            print("Erro ao tentar conectar!!")
            return None

        cursor.execute("""
                         select nome_professor, email, senha from tb_professores
                         where nome_professor = %s
                         and email = %s
                         and senha = %s
                         and senha02 = %s
                         and disciplina = %s
                        """,
                        [nome_professor, email, senha, senha02, disciplina])

        resultado= cursor.fetchone()

        conexao.close()
        return resultado

        

   