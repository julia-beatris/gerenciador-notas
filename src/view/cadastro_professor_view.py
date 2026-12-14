import flet as ft
from src.model.professores_model import Professores


class CadastroProfessorView(ft.View):
    def __init__(self, pagina: ft.Page):
        super().__init__()

        self.pagina = pagina
        self.route = "/cadastro"

        # Configurações visuais e centralização da tela
        self.bgcolor = "#090d16"
        self.horizontal_alignment = ft.CrossAxisAlignment.CENTER
        self.vertical_alignment = ft.MainAxisAlignment.CENTER
        self.padding = 24
        self.scroll = ft.ScrollMode.AUTO

        # Logo e textos do cabeçalho
        logo = ft.Image("documents/logo_projeto_notas.png", width=220, height=110)

        titulo = ft.Text(
            value="Novo Cadastro Docente",
            color="#f8fafc",
            font_family="Arial",
            weight=ft.FontWeight.BOLD,
            size=24,
        )

        subtitulo = ft.Text(
            value="Preencha seus dados institucionais para acessar o sistema.",
            color="#94a3b8",
            font_family="Arial",
            size=13,
            text_align=ft.TextAlign.CENTER,
        )

        subtitulo_login = ft.Text(
            value="Já tem uma conta cadastrada?",
            color="#94a3b8",
            font_family="Arial",
            size=13,
        )

        # Campos do formulário de cadastro
        self.campo_nome = ft.TextField(
            hint_text="Ex: Prof. Carlos Eduardo Mendes",
            prefix_icon=ft.Icons.PERSON_OUTLINE,
            bgcolor="#131c2e",
            border_color="#2a364f",
            focused_border_color="#3b82f6",
            color="#f8fafc",
            hint_style=ft.TextStyle(color="#64748b", size=13),
            border_radius=10,
            width=516,
        )

        self.campo_disciplina = ft.TextField(
            hint_text="Ex: Banco de dados e Python",
            prefix_icon=ft.Icons.BOOK_OUTLINED,
            bgcolor="#131c2e",
            border_color="#2a364f",
            focused_border_color="#3b82f6",
            color="#f8fafc",
            hint_style=ft.TextStyle(color="#64748b", size=13),
            border_radius=10,
            width=250,
        )

        self.campo_email = ft.TextField(
            hint_text="professor@escola.edu.br",
            prefix_icon=ft.Icons.EMAIL_OUTLINED,
            bgcolor="#131c2e",
            border_color="#2a364f",
            focused_border_color="#3b82f6",
            color="#f8fafc",
            hint_style=ft.TextStyle(color="#64748b", size=13),
            border_radius=10,
            width=250,
        )

        self.campo_senha = ft.TextField(
            hint_text="Mínimo 4 caracteres",
            prefix_icon=ft.Icons.LOCK_OUTLINE,
            password=True,
            can_reveal_password=True,
            bgcolor="#131c2e",
            border_color="#2a364f",
            focused_border_color="#3b82f6",
            color="#f8fafc",
            hint_style=ft.TextStyle(color="#64748b", size=13),
            border_radius=10,
            width=250,
        )

        self.campo_senha_novamente = ft.TextField(
            hint_text="Repita a senha",
            prefix_icon=ft.Icons.LOCK_RESET_OUTLINED,
            password=True,
            can_reveal_password=True,
            bgcolor="#131c2e",
            border_color="#2a364f",
            focused_border_color="#3b82f6",
            color="#f8fafc",
            hint_style=ft.TextStyle(color="#64748b", size=13),
            border_radius=10,
            width=250,
        )

        # Botão de salvar e link para voltar ao login
        self.botao_cadastrar = ft.Button(
            content="Cadastrar Professor",
            icon=ft.Icons.PERSON_ADD,
            bgcolor="#3b82f6",
            color="#ffffff",
            height=45,
            width=516,
            style=ft.ButtonStyle(
                shape=ft.RoundedRectangleBorder(radius=10),
            ),
            on_click=self.cadastrar,
        )

        self.botao_login = ft.TextButton(
            on_click=self.ir_para_login,
            content=ft.Text(
                "Ir para Login do Professor",
                color="#60a5fa",
                size=13,
                weight=ft.FontWeight.W_500,
                style=ft.TextStyle(
                    decoration=ft.TextDecoration.UNDERLINE,
                    decoration_color="#60a5fa",
                ),
            ),
        )

        # Organiza os campos com seus títulos (labels) lado a lado
        cor_label = "#cbd5e1"
        coluna_botoes = ft.Column(
            spacing=14,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            controls=[
                ft.Column(
                    spacing=6,
                    controls=[
                        ft.Text(value="Nome Completo do Professor *", color=cor_label, size=13, weight=ft.FontWeight.W_500),
                        self.campo_nome,
                    ],
                ),
                ft.Row(
                    alignment=ft.MainAxisAlignment.CENTER,
                    spacing=16,
                    controls=[
                        ft.Column(
                            spacing=6,
                            controls=[
                                ft.Text(value="Disciplina / Departamento *", color=cor_label, size=13, weight=ft.FontWeight.W_500),
                                self.campo_disciplina,
                            ],
                        ),
                        ft.Column(
                            spacing=6,
                            controls=[
                                ft.Text(value="E-mail Institucional *", color=cor_label, size=13, weight=ft.FontWeight.W_500),
                                self.campo_email,
                            ],
                        ),
                    ],
                ),
                ft.Row(
                    alignment=ft.MainAxisAlignment.CENTER,
                    spacing=16,
                    controls=[
                        ft.Column(
                            spacing=6,
                            controls=[
                                ft.Text(value="Senha *", color=cor_label, size=13, weight=ft.FontWeight.W_500),
                                self.campo_senha,
                            ],
                        ),
                        ft.Column(
                            spacing=6,
                            controls=[
                                ft.Text(value="Confirmar Senha *", color=cor_label, size=13, weight=ft.FontWeight.W_500),
                                self.campo_senha_novamente,
                            ],
                        ),
                    ],
                ),
            ],
        )

        # Card principal que junta todos os elementos na tela
        card_cadastro = ft.Container(
            bgcolor="#111827",
            border=ft.Border.all(1, "#1e293b"),
            border_radius=16,
            padding=32,
            width=580,
            content=ft.Column(
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                spacing=14,
                controls=[
                    logo,
                    titulo,
                    subtitulo,
                    ft.Divider(color="#1e293b", height=10),
                    coluna_botoes,
                    ft.Container(height=4),
                    self.botao_cadastrar,
                    ft.Row(
                        alignment=ft.MainAxisAlignment.CENTER,
                        spacing=4,
                        controls=[subtitulo_login, self.botao_login],
                    ),
                ],
            ),
        )

        self.controls = [card_cadastro]

    # Pega os dados digitados e envia para cadastrar no banco
    def cadastrar(self, e=None):
        nome = self.campo_nome.value
        email = self.campo_email.value
        senha = self.campo_senha.value
        senha_novamente = self.campo_senha_novamente.value
        disciplina = self.campo_disciplina.value

        # Checa se algum campo ficou vazio antes de salvar
        if nome == "" or email == "" or senha == "" or senha_novamente == "" or disciplina == "":
            self.pagina.show_dialog(
                ft.SnackBar(content=ft.Text("Preencha todos os campos!!", color="#000000"), bgcolor="#edfabe")
            )
            return

        resultado = Professores().cadastrar(nome, email, senha, senha_novamente, disciplina)

        if resultado == True:
            self.pagina.show_dialog(
                ft.SnackBar(content=ft.Text("Cadastro efetuado com sucesso!!", color="#000000"), bgcolor="#befacb")
            )
        else:
            self.pagina.show_dialog(
                ft.SnackBar(
                    content=ft.Text("Erro ao cadastrar. Entre em contato com o administrador!!", color="#000000"),
                    bgcolor="#ffb2b2",
                )
            )

    # Vai para a tela de login do professor
    async def ir_para_login(self, e=None):
        await self.pagina.push_route("/login")

