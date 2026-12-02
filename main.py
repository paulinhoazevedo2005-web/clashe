import flet as ft


def main(page: ft.Page):
  # Configurações básicas da janela
  page.title = "Aplicativo CLASHE"
  page.vertical_alignment = ft.MainAxisAlignment.CENTER
  page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
  page.bgcolor = "#1e1e1e"  # Fundo escuro estiloso

  # Elementos da tela
  titulo = ft.Text(
      "seja bem vindo ao CLASHE", size=30, weight="bold", color="blue"
    )
  txt_resultado = ft.Text("", size=16, color="green")

  def ao_clicar(e):
    txt_resultado.value = "Obrigado por usar nosso app, agora vai tomar no cu !"
    page.update()

  # Botão simplificado e à prova de falhas
  botao = ft.Container(
      content=ft.Text(
          "Iniciar", color="white", weight="bold", text_align="center"
      ),
      bgcolor="green",
      padding=15,
      border_radius=8,
      width=200,
      on_click=ao_clicar,
  )

  # Adiciona tudo na tela
  page.add(
      ft.Column(
          [titulo, ft.Divider(height=20, color="transparent"), botao, txt_resultado],
          alignment=ft.MainAxisAlignment.CENTER,
          horizontal_alignment=ft.CrossAxisAlignment.CENTER,
      )
  )


# Inicializa o app
ft.run(main)