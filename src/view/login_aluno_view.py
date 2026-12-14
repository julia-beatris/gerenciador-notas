import flet as ft
from src.model.professores_model import Professores
from src.view.cadastro_aluno_view import Alunos


class AlunoLoginView(ft.View):
    def __init__(self, pagina: ft.Page):
        super().__init__()

        self.pagina = pagina
        self.route = "/loginaluno"

        # Configurações visuais e alinhamento da tela
        self.bgcolor = "#090d16"
        self.vertical_alignment = ft.MainAxisAlignment.CENTER
        self.horizontal_alignment = ft.CrossAxisAlignment.CENTER
        self.padding = 24
        self.scroll = ft.ScrollMode.AUTO

        logo = ft.Image("documents/logo_projeto_notas.png", width=220, height=110)

        # Pega o e-mail do professor que foi salvo na sessão durante o login
        self.dados_usuario = pagina.session.store.get("usuario_logado")
        nome_usuario = self.dados_usuario.get("email") if self.dados_usuario else "Professor"

        # Textos de boas-vindas e instruções da tela
        titulo = ft.Text(
            value=f"Bem-vindo(a), {nome_usuario}",
            color="#f8fafc",
            font_family="Arial",
            weight=ft.FontWeight.BOLD,
            size=22,
            text_align=ft.TextAlign.CENTER,
        )
        subtitulo01 = ft.Text(
            value="Localize um estudante pelo Nome Completo e E-mail para abrir seu boletim individual",
            color="#94a3b8",
            font_family="Arial",
            size=13,
            text_align=ft.TextAlign.CENTER,
        )
        titulo02 = ft.Text(
            value="Localizar Aluno",
            color="#e2e8f0",
            font_family="Arial",
            weight=ft.FontWeight.W_600,
            size=16,
        )
        subtitulo_cad = ft.Text(
            value="O aluno não possui um cadastro?",
            color="#94a3b8",
            font_family="Arial",
            size=13,
        )

        # Campos de busca do aluno
        self.campo_nome = ft.TextField(
            label="Nome Completo do Aluno *",
            hint_text="Ex: Maria Eduarda Nunes",
            prefix_icon=ft.Icons.PERSON_SEARCH_OUTLINED,
            bgcolor="#131c2e",
            border_color="#2a364f",
            focused_border_color="#3b82f6",
            color="#f8fafc",
            label_style=ft.TextStyle(color="#94a3b8"),
            hint_style=ft.TextStyle(color="#64748b", size=13),
            border_radius=10,
            width=440,
        )

        self.campo_email = ft.TextField(
            label="E-mail do Aluno *",
            hint_text="Ex: maria.eduarda@aluno.edu.br",
            prefix_icon=ft.Icons.EMAIL_OUTLINED,
            bgcolor="#131c2e",
            border_color="#2a364f",
            focused_border_color="#3b82f6",
            color="#f8fafc",
            label_style=ft.TextStyle(color="#94a3b8"),
            hint_style=ft.TextStyle(color="#64748b", size=13),
            border_radius=10,
            width=440,
        )

        # Botão de busca e link para cadastrar um novo aluno
        self.botao_logar = ft.Button(
            content="Buscar Aluno e ver Notas",
            icon=ft.Icons.SEARCH,
            bgcolor="#3b82f6",
            color="#ffffff",
            height=45,
            width=440,
            style=ft.ButtonStyle(
                shape=ft.RoundedRectangleBorder(radius=10),
            ),
            on_click=self.logar,
        )

        self.botao_cadastro = ft.TextButton(
            on_click=self.ir_para_cadastro,
            content=ft.Text(
                "Cadastrar um novo aluno",
                color="#60a5fa",
                size=13,
                weight=ft.FontWeight.W_500,
                style=ft.TextStyle(
                    decoration=ft.TextDecoration.UNDERLINE,
                    decoration_color="#60a5fa",
                ),
            ),
        )

        # Card central com o formulário de pesquisa
        card_busca = ft.Container(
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
                    subtitulo01,
                    ft.Divider(color="#1e293b", height=10),
                    titulo02,
                    self.campo_nome,
                    self.campo_email,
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

        self.controls = [card_busca]

    # Busca o aluno no banco usando o nome e e-mail digitados
    async def logar(self, e):
        email = self.campo_email.value.strip()
        nome_aluno = self.campo_nome.value.strip()

        # Verifica se algum campo ficou em branco
        if email == "" or nome_aluno == "":
            self.pagina.show_dialog(
                ft.SnackBar(content=ft.Text("Preencha todos os campos!!", color="#000000"), bgcolor="#edfabe")
            )
            return

        resultado = Alunos().verificar(email=email, nome_aluno=nome_aluno)

        if resultado:
            # Guarda os dados do aluno encontrado na sessão para abrir o boletim dele
            self.pagina.session.store.set("aluno_selecionado", resultado)
            self.pagina.show_dialog(
                ft.SnackBar(content=ft.Text("Aluno localizado com sucesso!!", color="#000000"), bgcolor="#befacb")
            )
            await self.ir_para_cadastro_notas()
        else:
            self.pagina.show_dialog(
                ft.SnackBar(
                    content=ft.Text("Aluno não encontrado. Verifique os dados ou cadastre o aluno!!", color="#000000"),
                    bgcolor="#ffb2b2",
                )
            )

    # Funções de navegação entre telas
    async def ir_para_cadastro(self, e=None):
        await self.pagina.push_route("/cadastroaluno")

    async def ir_para_cadastro_notas(self, e=None):
        await self.pagina.push_route("/cadastronotas")