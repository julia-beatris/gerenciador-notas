import flet as ft
from src.model.professores_model import Professores

class CadastroProfessorView(ft.View):
    def __init__(self,pagina:ft.Page):
        super().__init__()

        self.pagina= pagina
        self.route= "/cadastro"

     
        self.bgcolor = "#0f172a"
        #self.window.width = 680
        #self.window.height = 680
        self.horizontal_alignment = ft.CrossAxisAlignment.CENTER
        self.vertical_alignment = ft.MainAxisAlignment.CENTER   
        self.padding = 30


        logo=ft.Image("documents/logo_projeto_notas.png",width=600,height=300)

        titulo = ft.Text(value="Novo Cadastro Docente",
                          color="#ffffff",
                          font_family= "Arial",
                          weight=ft.FontWeight.BOLD,
                          size= 25)


        subtitulo = ft.Text(value="Preencha seus dados institucionais para acessar o sistema.",
                                  color="#cccbcb",
                                  font_family= "Arial",
                                  size= 13)


        subtitulo_login = ft.Text(value="Já tem uma conta cadastrada?",
                                    color="#cccbcb",
                                    font_family= "Arial",
                                    size= 13)





        
        # Campos de entrada
        self.campo_nome = ft.TextField(
        hint_text="Ex: Prof. Carlos Eduardo Mendes",
        bgcolor="#0f172a",
        border_color="#334155",
        focused_border_color="#3b82f6",
        color="#f8fafc",
        label_style=ft.TextStyle(color="#94a3b8"),
        border_radius=10,
        width=500
        )

        self.campo_email = ft.TextField(
        hint_text="professor@escola.edu.br",
        bgcolor="#0f172a",
        border_color="#334155",
        focused_border_color="#3b82f6",
        color="#f8fafc",
        label_style=ft.TextStyle(color="#94a3b8"),
        border_radius=10,
        )

        self.campo_senha = ft.TextField(
        hint_text="Mínimo 4 caracteres",
        password=True,
        can_reveal_password=True,
        bgcolor="#0f172a",
        border_color="#334155",
        focused_border_color="#3b82f6",
        color="#f8fafc",
        label_style=ft.TextStyle(color="#94a3b8"),
        border_radius=10,
     )

        self.campo_senha_novamente = ft.TextField(
            hint_text="Repita a senha",
            password=True,
            can_reveal_password=True,
            bgcolor="#0f172a",
            border_color="#334155",
            focused_border_color="#3b82f6",
            color="#f8fafc",
            label_style=ft.TextStyle(color="#94a3b8"),
            border_radius=10,
             )


        self.campo_disciplina = ft.TextField(
            hint_text="Ex: Banco de dados e Python",
            #password=True,
            #can_reveal_password=True,
            bgcolor="#0f172a",
            border_color="#334155",
            focused_border_color="#3b82f6",
            color="#f8fafc",
            label_style=ft.TextStyle(color="#94a3b8"),
            border_radius=10,
             )

        self.botao_cadastrar= ft.Button(content="Cadastrar Professor",
                                        icon=ft.Icons.PERSON_ADD,
                                        bgcolor="#54A4FF",
                                        color="#ffffff",
                                        height=40,
                                        on_click=self.cadastrar)


        self.botao_login = ft.TextButton(
                on_click=self.ir_para_login,
                content=ft.Text(
                "Ir para Login do Professor",
                color="#94a3b8",
                size=13,
                style=ft.TextStyle(
                    decoration=ft.TextDecoration.UNDERLINE,
                    decoration_color="#94a3b8",
                ),))

       




        cor_legal = "#bebcbc"
        coluna_botoes = ft.Column(horizontal_alignment='center',
                                 controls=[ft.Text(value="Nome Completo do Professor*", color=cor_legal),
                                            (self.campo_nome),
                                            ft.Row( alignment='center',controls=[ft.Column(controls=[ft.Text(value="Disciplina / Departamento *", color=cor_legal),
                                                             self.campo_disciplina]),
                                                             ft.Column(controls=[ft.Text(value="E-mail Institucional*", color=cor_legal),
                                                            self.campo_email])]),
                                            ft.Row( alignment='center',controls=[ft.Column(controls=[ft.Text(value="Senha*", color=cor_legal),
                                                            self.campo_senha]),
                                                            ft.Column(controls=[ft.Text(value="Confirmar Senha *", color=cor_legal),
                                                            self.campo_senha_novamente])])
                                            ]
                                            )


        self.controls=[logo,titulo,subtitulo,coluna_botoes,self.botao_cadastrar, subtitulo_login,self.botao_login]

    def cadastrar(self):
        nome = self.campo_nome.value
        email = self.campo_email.value
        senha = self.campo_senha.value
        senha_novamente= self.campo_senha_novamente.value
        disciplina = self.campo_disciplina.value

        resultado= Professores().cadastrar(nome,email,senha, senha_novamente,disciplina)

        if nome == "" or email== "" or senha=="" or senha_novamente=="" or disciplina=="":
            self.pagina.show_dialog(ft.SnackBar(content=ft.Text("Preencha todos os campos!!",color="#000000"),bgcolor="#edfabe"))
            return
            

        if resultado == True:
            self.pagina.show_dialog(ft.SnackBar(content=ft.Text("Cadastro efetuado com sucesso!!",color="#000000"),bgcolor="#befacb"))

        else:
            self.pagina.show_dialog(ft.SnackBar(content=ft.Text("Erro ao cadastrar.Entre em contato com o adiministrador!!",color="#000000"),bgcolor="#ffb2b2"))

    async def ir_para_login(self):
        await self.pagina.push_route("/login")
        

