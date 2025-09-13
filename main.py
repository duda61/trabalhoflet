import flet as ft 

def main(page: ft.Page):
    page.title = "Formulário de Contato" 
    page.vertical_alignment = ft.MainAxisAlignment.START
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER

    nome_input = ft.TextField(label="Nome", width=400)
    email_input = ft.TextField(label="Email", width=400)
    mensagem_input = ft.TextField(label="Mensagem", width=400, multiline=True, min_lines=3)

    confirmacao = ft.Text("", color="green")

    def enviar_formulario(e):
        if nome_input.value and nome_input.value.strip() and email_input.value and email_input.value.strip() and mensagem_input.value and mensagem_input.value.strip():
            confirmacao.value = f"✅ Obrigado, {nome_input.value}! Seu formulário foi enviado com sucesso."
            confirmacao.color = "green"
        else:
            confirmacao.value = "⚠️ Por favor, preencha todos os campos antes de enviar."
            confirmacao.color = "red"
        page.update()

    botao_enviar = ft.ElevatedButton("Enviar", on_click=enviar_formulario)
    
    page.add(
        ft.Column([
            ft.Text("Formulário de Contato", size=30, weight="bold"),
            nome_input,
            email_input,
            mensagem_input,
            botao_enviar,
            confirmacao
        ], horizontal_alignment=ft.CrossAxisAlignment.CENTER, spacing=15)
    )

ft.app(target=main)