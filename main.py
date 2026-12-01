import flet as ft 
from src.view.cadastro_professor_view import CadastroProfessorView

def main(pagina:ft.Page):

   ALTURA = 900
   LARGURA = 1500

   pagina.title = "Projeto 17 • Cadastro do Professor"
   pagina.bgcolor = "#000000"
   pagina.window.height = ALTURA #alterando a altura da janela
   pagina.window.width= LARGURA #alterando a largura da janela
   pagina.window.left = 1920/2 - LARGURA/2
   pagina.window.top = 1080/2 - ALTURA/2



   def navegacao(componente):
      item_clicado = componente.control.selected_index
      if item_clicado == 0:
         pagina.navigate("/principal")
     
    

   barra_navegacao= ft.NavigationBar(destinations=
                              ft.NavigationBarDestination(icon=ft.Icons.HOME, label="Principal"),
                              #ft.NavigationBarDestination(icon=ft.Icons.CATEGORY_OUTLINED, label="Categoria"),
                              #ft.NavigationBarDestination(icon=ft.Icons.ADD_CIRCLE_OUTLINE, label="Adicionar Despesas"),
                              #ft.NavigationBarDestination(icon=ft.Icons.RECEIPT_LONG_OUTLINED, label="Todas Despesas"),
                              #ft.NavigationBarDestination(icon=ft.Icons.PIE_CHART_OUTLINE, label="Despesas por Categoria"),
                              #ft.NavigationBarDestination(icon=ft.Icons.LOGOUT_OUTLINED, label="Sair"),],
                              on_change=navegacao)
   
 
   def roteamento(e= None):
      pagina.views.clear()

      if pagina.route == "/cadastro":
         tela_cadastro_professor = CadastroProfessorView(pagina)
         pagina.views.append(tela_cadastro_professor)
       
      pagina.update()

   pagina.on_route_change = roteamento
   roteamento()
   pagina.navigate("/cadastro")



ft.run(main)
