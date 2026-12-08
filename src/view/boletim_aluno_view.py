import flet as ft
from src.model.notas_model import Notas

class CadastronotasView(ft.View):
    def __init__(self, pagina: ft.Page, aluno: tuple = (1, "Aluno Teste", "3 ano B")):
        super().__init__()
        self.pagina = pagina
        self.route = "/cadastronotas"
        self.bgcolor = "#090d16"
        self.horizontal_alignment = ft.CrossAxisAlignment.CENTER
        self.vertical_alignment = ft.MainAxisAlignment.CENTER
        self.padding = 30
        self.scroll = ft.ScrollMode.AUTO

        # Dados do aluno
        self.aluno_id = aluno[0]
        self.nome_aluno = aluno[1]
        self.turma = aluno[2]

        # Cabeçalho do Aluno (Avatar com inicial + Badges de ID e Turma)
        self.avatar = ft.Container(
            content=ft.Text(self.nome_aluno[0].upper(), size=20, weight=ft.FontWeight.BOLD, color="#93c5fd"),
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

        self.badges_aluno = ft.Row(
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

        # Campos do formulário estilizados e alinhados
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

        # Botão Salvar estilizado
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

        # Tabela com cabeçalho destacado e largura total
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
                            spacing=14,
                            controls=[
                                self.avatar,
                                ft.Column(spacing=4, controls=[self.badges_aluno, self.titulo]),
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

        self.carregar_notas()
    def carregar_notas(self):
        self.tabela.rows.clear()
        dados = Notas.recuperar_todos(self.aluno_id) or []
        for item in dados:
            disc, nota1, nota2, nota3, media = item
            status = "Aprovado" if media >= 7 else ("Recuperação" if media >= 5 else "Reprovado")
            cor = "#10b981" if media >= 7 else ("#f59e0b" if media >= 5 else "#ef4444")

            self.tabela.rows.append(
                ft.DataRow(
                    cells=[
                        ft.DataCell(ft.Text(disc, color="#f8fafc", weight=ft.FontWeight.W_500)),
                        ft.DataCell(ft.Text(str(nota1), color="#cbd5e1")),
                        ft.DataCell(ft.Text(str(nota2), color="#cbd5e1")),
                        ft.DataCell(ft.Text(str(nota3), color="#cbd5e1")),
                        ft.DataCell(ft.Text(str(media), color="#ffffff", weight=ft.FontWeight.BOLD)),
                        ft.DataCell(ft.Text(status, color=cor, weight=ft.FontWeight.BOLD)),
                        ft.DataCell(
                            ft.IconButton(
                                ft.Icons.DELETE_OUTLINE,
                                icon_color="#ef4444",
                                tooltip="Excluir nota",
                            )
                        ),
                    ]
                )
            )
        self.pagina.update()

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

        self.disciplina.value = ""
        self.n1.value = ""
        self.n2.value = ""
        self.n3.value = ""
        self.carregar_notas()

    def apagar(self, id_nota):
        Notas.excluir(id_nota)
        self.carregar_notas()