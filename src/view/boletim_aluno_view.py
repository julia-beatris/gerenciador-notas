import flet as ft
from src.model.notas_model import Notas


class CadastronotasView(ft.View):
    def __init__(self, pagina: ft.Page):
        super().__init__()

        self.pagina = pagina
        self.route = "/cadastronotas"

        # Configurações visuais e centralização da tela
        self.bgcolor = "#090d16"
        self.horizontal_alignment = ft.CrossAxisAlignment.CENTER
        self.vertical_alignment = ft.MainAxisAlignment.CENTER
        self.padding = 30
        self.scroll = ft.ScrollMode.AUTO

        logo = ft.Image("documents/logo_projeto_notas.png", width=220, height=110)

        # Pega os dados do aluno que foi selecionado na tela anterior (ou usa um de teste se abrir direto)
        aluno = self.pagina.session.store.get("aluno_selecionado") or {
            "id_aluno": 1,
            "nome_aluno": "Aluno Teste",
            "turma": "3 ano B",
        }
        print("DADOS DO ALUNO VINDOS DO BANCO:", aluno)

        # Busca o ID, nome e turma aceitando diferentes nomes de colunas do banco
        self.aluno_id = (
            aluno.get("id_aluno")
            or aluno.get("id_alunos")
            or aluno.get("id")
            or aluno.get("cod_aluno")
        )
        self.nome_aluno = (
            aluno.get("nome_aluno")
            or aluno.get("nome")
            or aluno.get("aluno")
            or "Aluno"
        )
        self.turma = (
            aluno.get("turma")
            or aluno.get("turma_aluno")
            or aluno.get("serie")
            or aluno.get("sala")
            or aluno.get("ano")
            or "Sem turma"
        )

        # Pega a primeira letra do nome do aluno para fazer o avatar
        inicial = self.nome_aluno[0].upper() if self.nome_aluno else "A"

        self.avatar = ft.Container(
            content=ft.Text(inicial, size=20, weight=ft.FontWeight.BOLD, color="#93c5fd"),
            width=48,
            height=48,
            bgcolor="#172554",
            border=ft.Border.all(1, "#1e40af"),
            border_radius=12,
            alignment=ft.Alignment.CENTER,
        )

        self.titulo = ft.Text(
            self.nome_aluno,
            size=20,
            weight=ft.FontWeight.BOLD,
            color="#f8fafc",
        )

        # Etiquetas com o ID e a turma do aluno
        self.info_aluno = ft.Row(
            spacing=8,
            controls=[
                ft.Container(
                    content=ft.Text(f"aluno_id: #{self.aluno_id}", size=11, weight=ft.FontWeight.BOLD, color="#93c5fd"),
                    bgcolor="#172554",
                    border_radius=10,
                    padding=ft.Padding.symmetric(horizontal=10, vertical=3),
                ),
                ft.Container(
                    content=ft.Text(f"Turma: {self.turma}", size=11, color="#cbd5e1"),
                    bgcolor="#1e293b",
                    border_radius=10,
                    padding=ft.Padding.symmetric(horizontal=10, vertical=3),
                ),
            ],
        )

        # Campos para lançar a disciplina e as 3 notas
        self.disciplina = ft.TextField(
            label="Disciplina",
            hint_text="Ex: Programação Orientada a Objetos",
            bgcolor="#131c2e",
            border_color="#2a364f",
            focused_border_color="#3b82f6",
            color="white",
            border_radius=10,
            expand=True,
        )
        self.n1 = ft.TextField(
            label="Nota 1 (0–10)",
            bgcolor="#131c2e",
            border_color="#2a364f",
            focused_border_color="#3b82f6",
            color="white",
            border_radius=10,
            text_align=ft.TextAlign.CENTER,
            expand=True,
        )
        self.n2 = ft.TextField(
            label="Nota 2 (0–10)",
            bgcolor="#131c2e",
            border_color="#2a364f",
            focused_border_color="#3b82f6",
            color="white",
            border_radius=10,
            text_align=ft.TextAlign.CENTER,
            expand=True,
        )
        self.n3 = ft.TextField(
            label="Nota 3 (0–10)",
            bgcolor="#131c2e",
            border_color="#2a364f",
            focused_border_color="#3b82f6",
            color="white",
            border_radius=10,
            text_align=ft.TextAlign.CENTER,
            expand=True,
        )

        # Botão para salvar as notas no banco
        self.botao_salvar = ft.Container(
            content=ft.Row(
                alignment=ft.MainAxisAlignment.CENTER,
                spacing=8,
                controls=[
                    ft.Icon(ft.Icons.SAVE_OUTLINED, color="white", size=18),
                    ft.Text("Salvar Nota", color="white", weight=ft.FontWeight.BOLD, size=14),
                ],
            ),
            bgcolor="#10b981",
            border_radius=10,
            height=45,
            ink=True,
            on_click=self.salvar,
        )

        # Tabela onde aparece o boletim do aluno
        self.tabela = ft.DataTable(
            expand=True,
            heading_row_color="#162033",
            divider_thickness=0.5,
            columns=[
                ft.DataColumn(ft.Text("DISCIPLINA", size=11, weight=ft.FontWeight.BOLD, color="#94a3b8")),
                ft.DataColumn(ft.Text("N1", size=11, weight=ft.FontWeight.BOLD, color="#94a3b8")),
                ft.DataColumn(ft.Text("N2", size=11, weight=ft.FontWeight.BOLD, color="#94a3b8")),
                ft.DataColumn(ft.Text("N3", size=11, weight=ft.FontWeight.BOLD, color="#94a3b8")),
                ft.DataColumn(ft.Text("MÉDIA", size=11, weight=ft.FontWeight.BOLD, color="#93c5fd")),
                ft.DataColumn(ft.Text("STATUS", size=11, weight=ft.FontWeight.BOLD, color="#94a3b8")),
                ft.DataColumn(ft.Text("AÇÃO", size=11, weight=ft.FontWeight.BOLD, color="#94a3b8")),
            ],
            rows=[],
        )

        # Card principal juntando cabeçalho, formulário de notas e a tabela
        self.controls = [
            ft.Container(
                bgcolor="#111827",
                border=ft.Border.all(1, "#1e293b"),
                padding=28,
                border_radius=16,
                width=820,
                content=ft.Column(
                    spacing=16,
                    controls=[
                        ft.Row(
                            alignment=ft.MainAxisAlignment.CENTER,
                            controls=[logo],
                        ),
                        ft.Divider(color="#1e293b"),
                        ft.Row(
                            spacing=14,
                            controls=[
                                self.avatar,
                                ft.Column(spacing=4, controls=[self.info_aluno, self.titulo]),
                            ],
                        ),
                        ft.Divider(color="#1e293b"),
                        ft.Text("Lançar Nova Nota", size=15, weight=ft.FontWeight.BOLD, color="#e2e8f0"),
                        ft.Row(controls=[self.disciplina]),
                        ft.Row(spacing=12, controls=[self.n1, self.n2, self.n3]),
                        self.botao_salvar,
                        ft.Divider(color="#1e293b"),
                        ft.Text("Boletim do Aluno", size=15, weight=ft.FontWeight.BOLD, color="#e2e8f0"),
                        ft.Row(controls=[self.tabela]),
                    ],
                ),
            )
        ]

        # Já carrega as notas do aluno assim que a tela abre
        self.carregar_notas()

    # Busca as notas no banco e monta as linhas da tabela
    def carregar_notas(self):
        self.tabela.rows.clear()
        dados = Notas.recuperar_todos(self.aluno_id) or []
        for item in dados:
            id_nota = item["id_notas"]
            disc = item["disciplina"]
            nota1 = item["nota01"]
            nota2 = item["nota02"]
            nota3 = item["nota03"]
            media_num = float(item["media"] or 0)

            # Define a situação e a cor conforme a média
            status = "Aprovado" if media_num >= 7 else ("Recuperação" if media_num >= 5 else "Reprovado")
            cor = "#10b981" if media_num >= 7 else ("#f59e0b" if media_num >= 5 else "#ef4444")

            # Adiciona uma nova linha na tabela do boletim com as notas, média, situação e botão de apagar
            self.tabela.rows.append(
                ft.DataRow(
                    cells=[
                        ft.DataCell(ft.Text(str(disc), color="#f8fafc", weight=ft.FontWeight.W_500)),
                        ft.DataCell(ft.Text(str(nota1), color="#cbd5e1")),
                        ft.DataCell(ft.Text(str(nota2), color="#cbd5e1")),
                        ft.DataCell(ft.Text(str(nota3), color="#cbd5e1")),
                        ft.DataCell(ft.Text(f"{media_num:.2f}", color="#ffffff", weight=ft.FontWeight.BOLD)),
                        ft.DataCell(ft.Text(status, color=cor, weight=ft.FontWeight.BOLD)),
                        ft.DataCell(
                            # Botão de lixeira para excluir essa nota específica pelo ID
                            ft.IconButton(
                                ft.Icons.DELETE_OUTLINE,
                                icon_color="#ef4444",
                                tooltip="Excluir nota",
                                on_click=(lambda e, id=id_nota: self.apagar(id)) if id_nota else None,
                            )
                        ),
                    ]
                )
            )
        self.pagina.update()

    # Calcula a média, salva a nota no banco e limpa os campos
    def salvar(self, e):
        if not self.disciplina.value:
            return

        n1 = float(self.n1.value or 0)
        n2 = float(self.n2.value or 0)
        n3 = float(self.n3.value or 0)
        media = round((n1 + n2 + n3) / 3, 2)

        Notas.incluir(
            self.aluno_id,
            self.disciplina.value.strip(),
            n1,
            n2,
            n3,
            media,
        )

        # Limpa o formulário e atualiza a tabela
        self.disciplina.value = ""
        self.n1.value = ""
        self.n2.value = ""
        self.n3.value = ""
        self.carregar_notas()

    # Apaga uma linha de nota do banco e recarrega a tabela
    def apagar(self, id_nota):
        Notas.excluir(id_nota)
        self.carregar_notas()