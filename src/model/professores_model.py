from src.database.conexao import Conexao

class Professores:
    def __init__(self):
        pass

    @staticmethod
    def cadastrar(nome_professor:str, email:str, senha:int) -> bool:
        conexao,cursor = Conexao().conectar()

        try:
            if conexao == None:
                print("Erro ao tentar conectar!!")
                return False
            
            cursor.execute("""
                            INSERT INTO tb_professores (nome_professor, email, senha)
                            VALUES(%s, %s,%s)
                        """,
                        [nome_professor, email, senha])

            conexao.commit()
            conexao.close()

            return True 

        except Exception as e:
            print(f"ERRO AO INSERIR: {e}")
            return False

    @staticmethod
    def verificar(nome_professor:str, email:str, senha:str) -> dict:
        conexao,cursor = Conexao().conectar()

        if conexao == None:
            print("Erro ao tentar conectar!!")
            return None

        cursor.execute("""
                         select nome_professor, email, senha from tb_professores
                         where nome_professor = %s
                         and email = %s
                         and senha = %s
                        """,
                        [nome_professor, email, senha])

        resultado= cursor.fetchone()

        conexao.close()
        return resultado

        

   