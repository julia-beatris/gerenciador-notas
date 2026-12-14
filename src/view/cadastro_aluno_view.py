import flet as ft
from src.model.alunos_model import Alunos


class CadastroAlunoView(ft.View):
    def __init__(self, pagina: ft.Page):
        super().__init__()

        self.pagina = pagina
        self.route = "/cadastroaluno"

        # Configurações visuais e alinhamento da tela
        self.bgcolor = "#090d16"
        self.horizontal_alignment = ft.CrossAxisAlignment.CENTER
        self.vertical_alignment = ft.MainAxisAlignment.CENTER
        self.padding = 24
        self.scroll = ft.ScrollMode.AUTO

        # Logo e textos do cabeçalho
        logo = ft.Image("documents/logo_projeto_notas.png", width=220, height=110)

        titulo = ft.Text(
            value="Novo Cadastro Aluno",
            color="#f8fafc",
            font_family="Arial",
            weight=ft.FontWeight.BOLD,
            size=24,
        )

        subtitulo = ft.Text(
            value="Preencha os dados do aluno para acessar o sistema.",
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

        # Campos do formulário de cadastro do aluno
        self.campo_nome = ft.TextField(
            hint_text="Ex: Maria Eduarda Nunes",
            prefix_icon=ft.Icons.PERSON_OUTLINE,
            bgcolor="#131c2e",
            border_color="#2a364f",
            focused_border_color="#3b82f6",
            color="#f8fafc",
            hint_style=ft.TextStyle(color="#64748b", size=13),
            border_radius=10,
            width=440,
        )

        self.campo_turma = ft.TextField(
            hint_text="Ex: 2 Ano C",
            prefix_icon=ft.Icons.SCHOOL_OUTLINED,
            bgcolor="#131c2e",
            border_color="#2a364f",
            focused_border_color="#3b82f6",
            color="#f8fafc",
            hint_style=ft.TextStyle(color="#64748b", size=13),
            border_radius=10,
            width=440,
        )

        self.campo_email = ft.TextField(
            hint_text="Ex: maria.eduarda@aluno.edu.br",
            prefix_icon=ft.Icons.EMAIL_OUTLINED,
            bgcolor="#131c2e",
            border_color="#2a364f",
            focused_border_color="#3b82f6",
            color="#f8fafc",
            hint_style=ft.TextStyle(color="#64748b", size=13),
            border_radius=10,
            width=440,
        )

        # Botão para salvar o aluno e link para voltar à tela de busca
        self.botao_cadastrar = ft.Button(
            content="Salvar Aluno",
            on_click=self.cadastrar,
            icon=ft.Icons.PERSON_ADD,
            bgcolor="#3b82f6",
            color="#ffffff",
            height=45,
            width=440,
            style=ft.ButtonStyle(
                shape=ft.RoundedRectangleBorder(radius=10),
            ),
        )

        self.botao_login = ft.TextButton(
            on_click=self.ir_para_login,
            content=ft.Text(
                "Ir para Login do Aluno",
                color="#60a5fa",
                size=13,
                weight=ft.FontWeight.W_500,
                style=ft.TextStyle(
                    decoration=ft.TextDecoration.UNDERLINE,
                    decoration_color="#60a5fa",
                ),
            ),
        )

        # Agrupa os campos com seus respectivos rótulos (labels)
        cor_label = "#cbd5e1"
        campos_coluna = ft.Column(
            spacing=14,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            controls=[
                ft.Column(
                    spacing=6,
                    controls=[
                        ft.Text(value="Nome Completo do Aluno *", color=cor_label, size=13, weight=ft.FontWeight.W_500),
                        self.campo_nome,
                    ],
                ),
                ft.Column(
                    spacing=6,
                    controls=[
                        ft.Text(value="Turma *", color=cor_label, size=13, weight=ft.FontWeight.W_500),
                        self.campo_turma,
                    ],
                ),
                ft.Column(
                    spacing=6,
                    controls=[
                        ft.Text(value="E-mail do Aluno *", color=cor_label, size=13, weight=ft.FontWeight.W_500),
                        self.campo_email,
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
            width=504,
            content=ft.Column(
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                spacing=14,
                controls=[
                    logo,
                    titulo,
                    subtitulo,
                    ft.Divider(color="#1e293b", height=10),
                    campos_coluna,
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

    # Pega os dados digitados e salva o novo aluno no banco
    async def cadastrar(self, e=None):
        nome_aluno = self.campo_nome.value
        turma = self.campo_turma.value
        email = self.campo_email.value

        # Avisa se algum campo ficou vazio
        if nome_aluno == "" or turma == "" or email == "":
            self.pagina.show_dialog(
                ft.SnackBar(content=ft.Text("Preencha todos os campos!!", color="#000000"), bgcolor="#edfabe")
            )
            return

        resultado = Alunos().cadastrar(nome_aluno, turma, email)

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

    # Volta para a tela de busca/login do aluno
    async def ir_para_login(self, e=None):
        await self.pagina.push_route("/loginaluno")