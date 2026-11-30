from src.database.conexao import Conexao

class Notas:
    def __init__(self):
        pass

    @staticmethod
    def incluir(aluno_id:int, disciplina:str, nota01: float, nota02:float, nota03: float, media:float) -> int:
        conexao, cursor = Conexao().conectar()
        if conexao == None:
            print("Erro ao tentar conectar!!")
            return None
        try:
            cursor.execute("""
                INSERT INTO tb_notas
                (aluno_id, disciplina, nota01, nota02, nota03, media)
                VALUES(%s,%s,%s,%s,%s,%s);
                """,
                [aluno_id, disciplina, nota01, nota02, nota03, media ])
            
            id_notas = cursor.lastrowid
            conexao.commit()
            conexao.close()

            return id_notas
        
        except Exception as e:
            print(f"ERRO AO INCLUIR{e}")
            return False


    @staticmethod
    def recuperar_todos(aluno_id:int, disciplina:str, nota01: float, nota02:float, nota03: float, media:float, id_aluno:int)->list:
        conexao, cursor = Conexao().conectar()
        if conexao == None:
            print("Erro ao tentar conectar!!")
            return False
        try:
            cursor.execute("""
                SELECT aluno_id, disciplina, nota01, nota02, nota03, media, id_aluno
                FROM tb_notas
                WHERE id_aluno =%s;
                """,
                [aluno_id, disciplina, nota01, nota02, nota03, media, id_aluno])
            
            notas = cursor.fetchall()
            conexao.close()
            return notas 
        except Exception as e:
            print(f"ERRO AO RECUPERAR {e}")
            return False



    @staticmethod
    def excluir (id_despesa:str) -> bool:
        conexao,cursor =Conexao().conectar()
        if conexao == None:
                    print("Erro ao tentar conectar!!")
                    return False
    
        try:
            cursor.execute("""  DELETE FROM tb_despesa
                                WHERE id_despesa =%s;
                            """,
                            [id_despesa])
                
            conexao.commit()
            conexao.close()
            return True
        except Exception as e :
                print(f"ERRO AO EXCLUIR{e}")        
                return False

