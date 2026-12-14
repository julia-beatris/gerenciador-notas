import flet as ft
from src.model.professores_model import Professores


class ProfessoresLoginView(ft.View):
    def __init__(self, pagina: ft.Page):
        super().__init__()

        self.pagina = pagina
        self.route = "/login"

        # Configurações visuais e alinhamento da tela
        self.bgcolor = "#090d16"
        self.horizontal_alignment = ft.CrossAxisAlignment.CENTER
        self.vertical_alignment = ft.MainAxisAlignment.CENTER
        self.padding = 24
        self.scroll = ft.ScrollMode.AUTO

        # Logo e textos de cabeçalho
        logo = ft.Image("documents/logo_projeto_notas.png", width=220, height=110)

        titulo = ft.Text(
            value="Login do Professor",
            color="#f8fafc",
            font_family="Arial",
            weight=ft.FontWeight.BOLD,
            size=24,
        )

        subtitulo = ft.Text(
            value="Entre com seu e-mail institucional e senha",
            color="#94a3b8",
            font_family="Arial",
            size=13,
            text_align=ft.TextAlign.CENTER,
        )

        subtitulo_cad = ft.Text(
            value="Não possui cadastro docente?",
            color="#94a3b8",
            font_family="Arial",
            size=13,
        )

        # Campos de entrada (e-mail e senha)
        self.campo_email = ft.TextField(
            label="E-mail do Professor",
            hint_text="professor@escola.edu.br",
            prefix_icon=ft.Icons.EMAIL_OUTLINED,
            bgcolor="#131c2e",
            border_color="#2a364f",
            focused_border_color="#3b82f6",
            color="#f8fafc",
            label_style=ft.TextStyle(color="#94a3b8"),
            hint_style=ft.TextStyle(color="#64748b", size=13),
            border_radius=10,
            width=400,
        )

        self.campo_senha = ft.TextField(
            label="Senha",
            hint_text="Digite sua senha",
            prefix_icon=ft.Icons.LOCK_OUTLINE,
            password=True,
            can_reveal_password=True,
            bgcolor="#131c2e",
            border_color="#2a364f",
            focused_border_color="#3b82f6",
            color="#f8fafc",
            label_style=ft.TextStyle(color="#94a3b8"),
            hint_style=ft.TextStyle(color="#64748b", size=13),
            border_radius=10,
            width=400,
        )

        # Botão principal de login e link para a tela de cadastro
        self.botao_logar = ft.Button(
            content="Entrar como professor",
            icon=ft.Icons.LOGIN,
            bgcolor="#3b82f6",
            color="#ffffff",
            height=45,
            width=400,
            style=ft.ButtonStyle(
                shape=ft.RoundedRectangleBorder(radius=10),
            ),
            on_click=self.logar,
        )

        self.botao_cadastro = ft.TextButton(
            on_click=self.ir_para_cadastro_profesor,
            content=ft.Text(
                "Cadastrar o Professor",
                color="#60a5fa",
                size=13,
                weight=ft.FontWeight.W_500,
                style=ft.TextStyle(
                    decoration=ft.TextDecoration.UNDERLINE,
                    decoration_color="#60a5fa",
                ),
            ),
        )

        # Card central que agrupa todo o formulário
        card_login = ft.Container(
            bgcolor="#111827",
            border=ft.Border.all(1, "#1e293b"),
            border_radius=16,
            padding=32,
            width=464,
            content=ft.Column(
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                spacing=14,
                controls=[
                    logo,
                    titulo,
                    subtitulo,
                    ft.Divider(color="#1e293b", height=10),
                    self.campo_email,
                    self.campo_senha,
                    ft.Container(height=4),
                    self.botao_logar,
                    ft.Row(
                        alignment=ft.MainAxisAlignment.CENTER,
                        spacing=4,
                        controls=[subtitulo_cad, self.botao_cadastro],
                    ),
                ],
            ),
        )

        self.controls = [card_login]

    # Valida os campos e verifica o login no banco de dados
    async def logar(self, e=None):
        email = self.campo_email.value
        senha = self.campo_senha.value

        # Avisa se algum campo ficou vazio
        if email == "" or senha == "":
            self.pagina.show_dialog(
                ft.SnackBar(content=ft.Text("Preencha todos os campos!!", color="#000000"), bgcolor="#edfabe")
            )
            return

        resultado = Professores().verificar(email, senha)

        if resultado:
            self.pagina.show_dialog(
                ft.SnackBar(content=ft.Text("Login efetuado com sucesso!!", color="#000000"), bgcolor="#befacb")
            )
            # Salva os dados do professor na sessão para usar nas próximas telas
            self.pagina.session.store.set("usuario_logado", resultado)
            await self.ir_para_login_aluno()
        else:
            self.pagina.show_dialog(
                ft.SnackBar(
                    content=ft.Text("Erro ao fazer o login. Entre em contato com o administrador!!", color="#000000"),
                    bgcolor="#ffb2b2",
                )
            )

    # Funções de navegação entre rotas
    async def ir_para_login_aluno(self, e=None):
        await self.pagina.push_route("/loginaluno")

    async def ir_para_cadastro_profesor(self, e=None):
        await self.pagina.push_route("/cadastro")