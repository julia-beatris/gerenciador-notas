import flet as ft
from src.model.professores_model import Professores
from src.view.cadastro_aluno_view import Alunos

class AlunoLoginView(ft.View):
    def __init__(self,pagina:ft.Page):
        super().__init__()

        self.pagina= pagina
        self.route= "/loginaluno"

        self.bgcolor = "#0f172a"
        self.vertical_alignment="CENTER"
        logo=ft.Image("documents/logo_projeto_notas.png",width=600,height=300)

        self.dados_usuario = pagina.session.store.get("usuario_logado")
        nome_usuario = self.dados_usuario.get("email")

        titulo = ft.Text(value=f"""Bem-vindo(a), {nome_usuario}""",color="#ffffff",
                                  font_family= "Arial",
                                  weight=ft.FontWeight.BOLD,
                                  size= 25)
        subtitulo01= ft.Text(value="Localize um estudante pelo Nome Completo e E-mail para abrir seu boletim individual", color="#cccbcb",
                                          font_family= "Arial",
                                          size= 13)
        titulo02= ft.Text(value="Localizar Aluno",color="#ffffff",
                                  font_family= "Arial",
                                  size= 18)
        subtitulo_cad = ft.Text(value="O aluno não possui um cadastro?", color="#cccbcb",
                                          font_family= "Arial",
                                          size= 13)
                
      
                
        # Centraliza os componentes horizontalmente
        self.horizontal_alignment = ft.CrossAxisAlignment.CENTER
        
            
        
        self.campo_nome= ft.TextField(label="Nome Completo do Aluno *",
                                        bgcolor="#0f172a",
                                        border_color="#334155",
                                        focused_border_color="#3b82f6",
                                        color="#f8fafc",
                                        label_style=ft.TextStyle(color="#94a3b8"),
                                        border_radius=10,
                                        )
        
        self.campo_email= ft.TextField(label="E-mail do Aluno *",
                                         bgcolor="#0f172a",
                                        border_color="#334155",
                                        focused_border_color="#3b82f6",
                                        color="#f8fafc",
                                        label_style=ft.TextStyle(color="#94a3b8"),
                                        border_radius=10,
                                        can_reveal_password=True,)
        
        self.botao_logar= ft.Button(content="Buscar Aluno e ver Notas",
                                               icon=ft.Icons.PASTE,
                                               bgcolor="#54A4FF",
                                               color="#ffffff",
                                               height=40,
                                               on_click=self.logar
                                               )
                
        self.botao_cadastro = ft.TextButton(
                on_click= self.ir_para_cadastro,
                
                content=ft.Text(
                "Cadastrar um novo aluno",
                # icon= ft.Icons.ADD_OUTLINED,
                color="#94a3b8",
                size=13,
                style=ft.TextStyle(
                    decoration=ft.TextDecoration.UNDERLINE,
                    decoration_color="#94a3b8",
                )))

        
        self.controls=[logo, titulo, subtitulo01,titulo02,self.campo_nome, self.campo_email, self.botao_logar,subtitulo_cad,self.botao_cadastro]

    async def logar(self):
            email= self.campo_email.value
            nome_aluno= self.campo_nome.value

            resultado= Alunos().verificar(email=email,nome_aluno=nome_aluno)

            if email == "" or nome_aluno== "":
                self.pagina.show_dialog(ft.SnackBar(content=ft.Text("Preencha todos os campos!!",color="#000000"),bgcolor="#edfabe"))
                return 

            
            if resultado: 
                self.pagina.show_dialog(ft.SnackBar(content=ft.Text("Login efetuado com sucesso!!",color="#000000"),bgcolor="#befacb"))
                self.pagina.session.store.set("usuario_logado",resultado)
                await self.ir_para_cadastro()
            
            else:
                self.pagina.show_dialog(ft.SnackBar(content=ft.Text("Erro ao fazer o login.Entre em contato com o adiministrador!!",color="#000000"),bgcolor="#ffb2b2"))
            
        
    async def ir_para_cadastro(self):
        await self.pagina.push_route("/cadastroaluno")

    async def ir_para_cadastro(self):
        await self.pagina.push_route("/cadastronotas")