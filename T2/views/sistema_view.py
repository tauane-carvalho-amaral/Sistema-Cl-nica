import FreeSimpleGUI as sg

class SistemaView:

    def __init__(self):
        sg.theme("LightBlue3")

    def mostrar_menu(self) -> int:
        layout = [
            [sg.Text("SISTEMA DE CLÍNICAS",
                     font=("Arial", 16, "bold"))],

            [sg.Button("Clínicas",
                       key="-CLINICAS-", size=(30, 2))],

            [sg.Button("Pessoas",
                       key="-PESSOAS-", size=(30, 2))],

            [sg.Button("Tipos de Atendimento",
                       key="-TIPOS-", size=(30, 2))],

            [sg.Button("Atendimentos",
                       key="-ATENDIMENTOS-", size=(30, 2))],

            [sg.Button("Procedimentos",
                       key="-PROCEDIMENTOS-", size=(30, 2))],

            [sg.Button("Pagamentos",
                       key="-PAGAMENTOS-", size=(30, 2))],

            [sg.Button("Relatórios",
                       key="-RELATORIOS-", size=(30, 2))],

            [sg.Button("Sair",
                       key="-SAIR-", size=(30, 2))]
        ]

        janela = sg.Window(
            "Sistema de Clínicas",
            layout,
            element_justification="center"
        )

        evento, valores = janela.read()
        janela.close()

        opcoes = {
            "-CLINICAS-": 1,
            "-PESSOAS-": 2,
            "-TIPOS-": 3,
            "-ATENDIMENTOS-": 4,
            "-PROCEDIMENTOS-": 5,
            "-PAGAMENTOS-": 6,
            "-RELATORIOS-": 7,
            "-SAIR-": 0,
            sg.WIN_CLOSED: 0
        }

        return opcoes.get(evento, -1)

    def mostrar_mensagem(self, mensagem: str) -> None:
        sg.popup(mensagem, title="Sistema de Clínicas")

    def exibir_erro(self, mensagem: str) -> None:
        sg.popup_error(mensagem, title="Erro")
