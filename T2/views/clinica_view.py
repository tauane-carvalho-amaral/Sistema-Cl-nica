import FreeSimpleGUI as sg

class ClinicaView:

    def mostrar_menu(self) -> int:
        layout = [
            [sg.Text(
                "GERENCIAMENTO DE CLÍNICAS",
                font=("Arial", 16, "bold")
            )],

            [sg.Button(
                "Incluir Clínica",
                key="-INCLUIR-", size=(30, 2)
            )],

            [sg.Button(
                "Alterar Clínica",
                key="-ALTERAR-", size=(30, 2)
            )],

            [sg.Button(
                "Excluir Clínica",
                key="-EXCLUIR-", size=(30, 2)
            )],

            [sg.Button(
                "Listar Clínicas",
                key="-LISTAR-", size=(30, 2)
            )],

            [sg.Button(
                "Voltar",
                key="-VOLTAR-", size=(30, 2)
            )]
        ]

        janela = sg.Window(
            "Clínicas",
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
                "DADOS DA CLÍNICA",
                font=("Arial", 14, "bold")
            )],

            [sg.Text("ID:", size=(22, 1)),
             sg.Input(key="id", size=(30, 1))],

            [sg.Text("Nome:", size=(22, 1)),
             sg.Input(key="nome", size=(30, 1))],

            [sg.Text("Cidade:", size=(22, 1)),
             sg.Input(key="cidade", size=(30, 1))],

            [sg.Text("Descrição:", size=(22, 1)),
             sg.Input(key="descricao", size=(30, 1))],

            [sg.Text("Abertura (HH:MM):", size=(22, 1)),
             sg.Input(key="horario_abertura", size=(30, 1))],

            [sg.Text("Fechamento (HH:MM):", size=(22, 1)),
             sg.Input(key="horario_fechamento", size=(30, 1))],

            [sg.HorizontalSeparator()],

            [sg.Button("Confirmar", key="-CONFIRMAR-"),
             sg.Button("Cancelar", key="-CANCELAR-")]
        ]

        janela = sg.Window(
            "Dados da Clínica",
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
                        "cidade": valores["cidade"],
                        "descricao": valores["descricao"],
                        "horario_abertura":
                            valores["horario_abertura"],
                        "horario_fechamento":
                            valores["horario_fechamento"]
                    }

                    janela.close()
                    return dados

                except ValueError:
                    self.exibir_erro(
                        "O ID deve ser um número inteiro."
                    )

    def mostrar_lista(self, dados: list) -> None:

        linhas = []

        for clinica in dados:
            linhas.append([
                clinica["id"],
                clinica["nome"],
                clinica["cidade"],
                clinica["descricao"],
                clinica["horario_abertura"],
                clinica["horario_fechamento"]
            ])

        layout = [
            [sg.Text(
                "CLÍNICAS CADASTRADAS",
                font=("Arial", 18, "bold")
            )],

            [sg.HorizontalSeparator()],

            [sg.Text(
                f"Total de clínicas: {len(linhas)}",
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
                    "Cidade",
                    "Descrição",
                    "Abertura",
                    "Fechamento"
                ],
                auto_size_columns=False,
                col_widths=[5, 22, 17, 24, 10, 12],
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
                f"{len(linhas)} clínicas.",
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
            "Clínicas Cadastradas",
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
                    f"{len(linhas)} clínicas."
                )

            elif evento == "-LIMPAR-":
                janela["-PESQUISA-"].update("")

                janela["-TABELA-"].update(
                    values=linhas
                )

                janela["-CONTADOR-"].update(
                    f"Exibindo {len(linhas)} de "
                    f"{len(linhas)} clínicas."
                )

        janela.close()

    def mostrar_mensagem(self, mensagem: str) -> None:
        sg.popup(mensagem, title="Clínicas")

    def exibir_erro(self, mensagem: str) -> None:
        sg.popup_error(mensagem, title="Erro")
