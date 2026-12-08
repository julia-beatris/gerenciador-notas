import flet as ft
from src.model.professores_model import Professores

class ProfessoresLoginView(ft.View):
    def __init__(self,pagina:ft.Page):
        super().__init__()

        self.pagina= pagina
        self.route= "/login"

        self.bgcolor = "#0f172a"
        self.vertical_alignment="CENTER"
        logo=ft.Image("documents/logo_projeto_notas.png",width=600,height=300)
        titulo= ft.Text(value="Login do Professor",color="#ffffff",
                                  font_family= "Arial",
                                  weight=ft.FontWeight.BOLD,
                                  size= 25)
        subtitulo= ft.Text(value="Entre com seu e-mail institucional e senha", color="#cccbcb",
                                          font_family= "Arial",
                                          size= 13)
        subtitulo_cad = ft.Text(value="Não possui cadastro docente?", color="#cccbcb",
                                          font_family= "Arial",
                                          size= 13)
                
      
                
        # Centraliza os componentes horizontalmente
        self.horizontal_alignment = ft.CrossAxisAlignment.CENTER
        
            
        
        self.campo_email= ft.TextField(label="E-mail do Professor",
                                        bgcolor="#0f172a",
                                        border_color="#334155",
                                        focused_border_color="#3b82f6",
                                        color="#f8fafc",
                                        label_style=ft.TextStyle(color="#94a3b8"),
                                        border_radius=10,
                                        )
        
        self.campo_senha= ft.TextField(label="Senha",
                                         bgcolor="#0f172a",
                                        border_color="#334155",
                                        focused_border_color="#3b82f6",
                                        color="#f8fafc",
                                        label_style=ft.TextStyle(color="#94a3b8"),
                                        border_radius=10,
                                        can_reveal_password=True,)
        
        self.botao_logar= ft.Button(content="Entrar como professor",
                                               icon=ft.Icons.PERSON_ADD,
                                               bgcolor="#54A4FF",
                                               color="#ffffff",
                                               height=40,
                                               on_click=self.logar
                                               )
                
        self.botao_cadastro = ft.TextButton(
                on_click=self.ir_para_cadastro_profesor,
                
                content=ft.Text(
                    
                "Cadastrar o Professor",
                color="#94a3b8",
                size=13,
                style=ft.TextStyle(
                    decoration=ft.TextDecoration.UNDERLINE,
                    decoration_color="#94a3b8",
                ),))

        
        self.controls=[logo, titulo, subtitulo,self.campo_email, self.campo_senha, self.botao_logar,subtitulo_cad,self.botao_cadastro]

    async def logar(self):
            email= self.campo_email.value
            senha= self.campo_senha.value

            resultado= Professores().verificar(email,senha)

            if email == "" or senha== "":
                self.pagina.show_dialog(ft.SnackBar(content=ft.Text("Preencha todos os campos!!",color="#000000"),bgcolor="#edfabe"))
                return 

            
            if resultado: 
                self.pagina.show_dialog(ft.SnackBar(content=ft.Text("Login efetuado com sucesso!!",color="#000000"),bgcolor="#befacb"))
                self.pagina.session.store.set("usuario_logado",resultado)
                await self.ir_para_login_aluno()
            
            else:
                self.pagina.show_dialog(ft.SnackBar(content=ft.Text("Erro ao fazer o login.Entre em contato com o adiministrador!!",color="#000000"),bgcolor="#ffb2b2"))
            
        
    async def ir_para_login_aluno(self):
        await self.pagina.push_route("/loginaluno")

    async def ir_para_cadastro_profesor(self):
            await self.pagina.push_route("/cadastro")



