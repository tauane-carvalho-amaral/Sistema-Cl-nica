import FreeSimpleGUI as sg

class TipoAtendimentoView:

    def mostrar_menu(self) -> int:
        layout = [
            [sg.Text(
                "TIPOS DE ATENDIMENTO",
                font=("Arial", 16, "bold")
            )],

            [sg.Button(
                "Incluir Tipo de Atendimento",
                key="-INCLUIR-", size=(30, 2)
            )],

            [sg.Button(
                "Alterar Tipo de Atendimento",
                key="-ALTERAR-", size=(30, 2)
            )],

            [sg.Button(
                "Excluir Tipo de Atendimento",
                key="-EXCLUIR-", size=(30, 2)
            )],

            [sg.Button(
                "Listar Tipos de Atendimento",
                key="-LISTAR-", size=(30, 2)
            )],

            [sg.Button(
                "Voltar",
                key="-VOLTAR-", size=(30, 2)
            )]
        ]

        janela = sg.Window(
            "Tipos de Atendimento",
            layout,
            element_justification="center"
        )

        evento, valores = janela.read()
        janela.close()

        opcoes = {
            "-INCLUIR-": 1,
            "-ALTERAR-": 2,
            "-EXCLUIR-": 3,
            "-LISTAR-": 4,
            "-VOLTAR-": 0,
            sg.WIN_CLOSED: 0
        }

        return opcoes.get(evento, -1)

    def mostrar_dados(self) -> dict:
        layout = [
            [sg.Text(
                "DADOS DO TIPO DE ATENDIMENTO",
                font=("Arial", 14, "bold")
            )],

            [sg.Text("ID:", size=(15, 1)),
             sg.Input(key="id", size=(30, 1))],

            [sg.Text("Nome:", size=(15, 1)),
             sg.Input(key="nome", size=(30, 1))],

            [sg.Text("Descrição:", size=(15, 1)),
             sg.Input(key="descricao", size=(30, 1))],

            [sg.HorizontalSeparator()],

            [sg.Button("Confirmar", key="-CONFIRMAR-"),
             sg.Button("Cancelar", key="-CANCELAR-")]
        ]

        janela = sg.Window(
            "Dados do Tipo de Atendimento",
            layout
        )

        while True:
            evento, valores = janela.read()

            if evento in (sg.WIN_CLOSED, "-CANCELAR-"):
                janela.close()
                raise ValueError("Operação cancelada.")

            if evento == "-CONFIRMAR-":
                try:
                    dados = {
                        "id": int(valores["id"]),
                        "nome": valores["nome"],
                        "descricao": valores["descricao"]
                    }

                    janela.close()
                    return dados

                except ValueError:
                    self.exibir_erro(
                        "O ID deve ser um número inteiro."
                    )

    def mostrar_lista(self, dados: list) -> None:

        linhas = []

        for tipo in dados:
            linhas.append([
                tipo["id"],
                tipo["nome"],
                tipo["descricao"]
            ])

        layout = [
            [sg.Text(
                "TIPOS DE ATENDIMENTO CADASTRADOS",
                font=("Arial", 18, "bold")
            )],

            [sg.HorizontalSeparator()],

            [sg.Text(
                f"Total de tipos de atendimento: {len(linhas)}",
                font=("Arial", 12, "bold")
            )],

            [sg.Text("Pesquisar:"),
             sg.Input(
                 key="-PESQUISA-",
                 enable_events=True,
                 size=(35, 1)
             ),
             sg.Button("Limpar", key="-LIMPAR-")],

            [sg.Table(
                values=linhas,
                headings=[
                    "ID",
                    "Nome",
                    "Descrição"
                ],
                auto_size_columns=False,
                col_widths=[5, 25, 45],
                justification="left",
                num_rows=10,
                row_height=28,
                font=("Arial", 10),
                background_color="#FFFFFF",
                text_color="#26394C",
                alternating_row_color="#E8F1FA",
                header_background_color="#53799C",
                header_text_color="#FFFFFF",
                expand_x=True,
                expand_y=True,
                key="-TABELA-"
            )],

            [sg.Text(
                f"Exibindo {len(linhas)} de "
                f"{len(linhas)} tipos de atendimento.",
                key="-CONTADOR-"
            )],

            [sg.HorizontalSeparator()],

            [sg.Button(
                "Voltar",
                key="-VOLTAR-",
                size=(15, 2)
            )]
        ]

        janela = sg.Window(
            "Tipos de Atendimento Cadastrados",
            layout,
            resizable=True,
            element_justification="center",
            margins=(20, 15)
        )

        while True:
            evento, valores = janela.read()

            if evento in (sg.WIN_CLOSED, "-VOLTAR-"):
                break

            if evento == "-PESQUISA-":
                pesquisa = valores["-PESQUISA-"].strip().casefold()

                filtradas = [
                    linha for linha in linhas
                    if any(
                        pesquisa in str(campo).casefold()
                        for campo in linha
                    )
                ]

                janela["-TABELA-"].update(
                    values=filtradas
                )

                janela["-CONTADOR-"].update(
                    f"Exibindo {len(filtradas)} de "
                    f"{len(linhas)} tipos de atendimento."
                )

            elif evento == "-LIMPAR-":
                janela["-PESQUISA-"].update("")

                janela["-TABELA-"].update(
                    values=linhas
                )

                janela["-CONTADOR-"].update(
                    f"Exibindo {len(linhas)} de "
                    f"{len(linhas)} tipos de atendimento."
                )

        janela.close()

    def mostrar_mensagem(self, mensagem: str) -> None:
        sg.popup(mensagem, title="Tipos de Atendimento")

    def exibir_erro(self, mensagem: str) -> None:
        sg.popup_error(mensagem, title="Erro")
