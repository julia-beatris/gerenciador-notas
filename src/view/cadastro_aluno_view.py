import flet as ft
from src.model.alunos_model import Alunos


class CadastroAlunoView(ft.View):
    def __init__(self,pagina:ft.Page):
        super().__init__()

        self.pagina= pagina
        self.route= "/cadastroaluno"

     
        self.bgcolor = "#0f172a"
        #self.window.width = 680
        #self.window.height = 680
        self.horizontal_alignment = ft.CrossAxisAlignment.CENTER
        self.vertical_alignment = ft.MainAxisAlignment.CENTER   
        self.padding = 30


        logo=ft.Image("documents/logo_projeto_notas.png",width=600,height=300)

        titulo = ft.Text(value="Novo Cadastro Aluno",
                          color="#ffffff",
                          font_family= "Arial",
                          weight=ft.FontWeight.BOLD,
                          size= 25)


        subtitulo = ft.Text(value="Preencha os dados do aluno para acessar o sistema.",
                                  color="#cccbcb",
                                  font_family= "Arial",
                                  size= 13)


        subtitulo_login = ft.Text(value="Já tem uma conta cadastrada?",
                                    color="#cccbcb",
                                    font_family= "Arial",
                                    size= 13)





        
        # Campos de entrada
        self.campo_nome = ft.TextField(
        hint_text="Ex: Maria Eduarda Nunes",
        bgcolor="#0f172a",
        border_color="#334155",
        focused_border_color="#3b82f6",
        color="#f8fafc",
        label_style=ft.TextStyle(color="#94a3b8"),
        border_radius=10,
        width=500
        )

        self.campo_turma = ft.TextField(
        hint_text="Ex: 2 Ano C",
        bgcolor="#0f172a",
        border_color="#334155",
        focused_border_color="#3b82f6",
        color="#f8fafc",
        label_style=ft.TextStyle(color="#94a3b8"),
        border_radius=10,)

        self.campo_email = ft.TextField(
        hint_text="Ex: maria.eduarda@aluno.edu.br",
        bgcolor="#0f172a",
        border_color="#334155",
        focused_border_color="#3b82f6",
        color="#f8fafc",
        label_style=ft.TextStyle(color="#94a3b8"),
        border_radius=10,)



        self.botao_login = ft.TextButton(on_click=self.ir_para_login,
                        content=ft.Text(
                        "Ir para Login do Aluno",
                        color="#94a3b8",
                        size=13,
                        style=ft.TextStyle(
                            decoration=ft.TextDecoration.UNDERLINE,
                            decoration_color="#94a3b8",
                        ),))



        self.botao_cadastrar= ft.Button(content="Salvar",
                                        on_click=self.cadastrar,
                                        icon=ft.Icons.PERSON_ADD,
                                        bgcolor="#54A4FF",
                                        color="#ffffff",
                                        height=40,
                                        )


    
        self.controls=[logo,titulo,subtitulo,self.campo_nome,self.campo_turma,self.campo_email,self.botao_cadastrar,subtitulo_login,self.botao_login]



    async def cadastrar(self):
        nome_aluno = self.campo_nome.value
        turma = self.campo_turma.value
        email = self.campo_email.value
        

        resultado= Alunos().cadastrar(nome_aluno,turma,email)

        if nome_aluno == "" or turma== "" or email=="" :
            self.pagina.show_dialog(ft.SnackBar(content=ft.Text("Preencha todos os campos!!",color="#000000"),bgcolor="#edfabe"))
            return
            

        if resultado == True:
            self.pagina.show_dialog(ft.SnackBar(content=ft.Text("Cadastro efetuado com sucesso!!",color="#000000"),bgcolor="#befacb"))

        else:
            self.pagina.show_dialog(ft.SnackBar(content=ft.Text("Erro ao cadastrar.Entre em contato com o adiministrador!!",color="#000000"),bgcolor="#ffb2b2"))

    async def ir_para_login(self):
        await self.pagina.push_route("/loginaluno")
