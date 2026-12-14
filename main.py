import flet as ft 
from src.view.cadastro_professor_view import CadastroProfessorView
from src.view.login_professor_view import ProfessoresLoginView
from src.view.login_aluno_view import AlunoLoginView
from src.view.cadastro_aluno_view import CadastroAlunoView
from src.view.boletim_aluno_view import CadastronotasView

def main(pagina: ft.Page):

   # Tamanho padrão da janela
   ALTURA = 900
   LARGURA = 1500

   pagina.title = "Projeto 17 • Gerenciador de Notas"
   pagina.bgcolor = "#000000"
   pagina.window.height = ALTURA
   pagina.window.width = LARGURA

   # Conta para deixar a janela centralizada no monitor (1920x1080)
   pagina.window.left = 1920/2 - LARGURA/2
   pagina.window.top = 1080/2 - ALTURA/2

   # Função que controla a troca de telas do sistema
   def roteamento(e=None):
      pagina.views.clear() # limpa a tela anterior antes de abrir a próxima

      if pagina.route == "/cadastro":
         tela_cadastro_professor = CadastroProfessorView(pagina)
         pagina.views.append(tela_cadastro_professor)

      if pagina.route == "/login":
         tela_login_professor = ProfessoresLoginView(pagina)
         pagina.views.append(tela_login_professor)

      if pagina.route == "/loginaluno":
         tela_login_aluno = AlunoLoginView(pagina)
         pagina.views.append(tela_login_aluno)

      if pagina.route == "/cadastroaluno":
         tela_cadastro_aluno = CadastroAlunoView(pagina)
         pagina.views.append(tela_cadastro_aluno)

      if pagina.route == "/cadastronotas":
         tela_cadastro_notas = CadastronotasView(pagina)
         pagina.views.append(tela_cadastro_notas)
                     
      pagina.update()

   # Ativa o monitoramento das rotas e já abre direto no cadastro do professor
   pagina.on_route_change = roteamento
   roteamento()
   pagina.navigate("/cadastro")


# Inicia o app
ft.run(main)