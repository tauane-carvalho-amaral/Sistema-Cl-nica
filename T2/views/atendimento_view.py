import FreeSimpleGUI as sg

class AtendimentoView:

    def mostrar_menu(self) -> int:
        layout = [
            [sg.Text(
                "GERENCIAMENTO DE ATENDIMENTOS",
                font=("Arial", 16, "bold")
            )],

            [sg.Button(
                "Incluir Atendimento",
                key="-INCLUIR-", size=(30, 2)
            )],

            [sg.Button(
                "Alterar Atendimento",
                key="-ALTERAR-", size=(30, 2)
            )],

            [sg.Button(
                "Excluir Atendimento",
                key="-EXCLUIR-", size=(30, 2)
            )],

            [sg.Button(
                "Listar Atendimentos",
                key="-LISTAR-", size=(30, 2)
            )],

            [sg.Button(
                "Voltar",
                key="-VOLTAR-", size=(30, 2)
            )]
        ]

        janela = sg.Window(
            "Atendimentos",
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
                "DADOS DO ATENDIMENTO",
                font=("Arial", 14, "bold")
            )],

            [sg.Text("ID do Atendimento:", size=(28, 1)),
             sg.Input(key="id", size=(30, 1))],

            [sg.Text("ID da Clínica:", size=(28, 1)),
             sg.Input(key="id_clinica", size=(30, 1))],

            [sg.Text("ID do Paciente:", size=(28, 1)),
             sg.Input(key="id_paciente", size=(30, 1))],

            [sg.Text("ID do Profissional:", size=(28, 1)),
             sg.Input(key="id_profissional", size=(30, 1))],

            [sg.Text("ID do Tipo de Atendimento:", size=(28, 1)),
             sg.Input(key="id_tipo", size=(30, 1))],

            [sg.Text("Data (DD/MM/AAAA):", size=(28, 1)),
             sg.Input(key="data", size=(30, 1))],

            [sg.Text("Horário de Início (HH:MM):", size=(28, 1)),
             sg.Input(key="horario_inicio", size=(30, 1))],

            [sg.Text("Horário de Fim (HH:MM):", size=(28, 1)),
             sg.Input(key="horario_fim", size=(30, 1))],

            [sg.Text("IDs dos Procedimentos:", size=(28, 1)),
             sg.Input(key="procedimentos_str", size=(30, 1))],

            [sg.Text(
                "Separe os IDs dos procedimentos por vírgula."
            )],

            [sg.Text(
                "Deixe em branco caso não haja procedimentos."
            )],

            [sg.HorizontalSeparator()],

            [sg.Button("Confirmar", key="-CONFIRMAR-"),
             sg.Button("Cancelar", key="-CANCELAR-")]
        ]

        janela = sg.Window(
            "Dados do Atendimento",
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
                        "id_clinica": int(valores["id_clinica"]),
                        "id_paciente": int(valores["id_paciente"]),
                        "id_profissional": int(valores["id_profissional"]),
                        "id_tipo": int(valores["id_tipo"]),
                        "data": valores["data"],
                        "horario_inicio": valores["horario_inicio"],
                        "horario_fim": valores["horario_fim"],
                        "procedimentos_str": valores["procedimentos_str"]
                    }

                    janela.close()
                    return dados

                except ValueError:
                    self.exibir_erro(
                        "Os IDs devem ser números inteiros."
                    )

    def selecionar_atendimento(self) -> int:
        layout = [
            [sg.Text(
                "SELECIONAR ATENDIMENTO",
                font=("Arial", 14, "bold")
            )],

            [sg.Text("Informe o ID do atendimento:")],

            [sg.Input(key="id", size=(30, 1))],

            [sg.Button("Confirmar", key="-CONFIRMAR-"),
             sg.Button("Cancelar", key="-CANCELAR-")]
        ]

        janela = sg.Window(
            "Selecionar Atendimento",
            layout
        )

        while True:
            evento, valores = janela.read()

            if evento in (sg.WIN_CLOSED, "-CANCELAR-"):
                janela.close()
                raise ValueError("Operação cancelada.")

            if evento == "-CONFIRMAR-":
                try:
                    id_atendimento = int(valores["id"])

                    janela.close()
                    return id_atendimento

                except ValueError:
                    self.exibir_erro(
                        "O ID deve ser um número inteiro."
                    )

    def mostrar_lista(self, dados: list) -> None:

        linhas = []

        valor_geral = sum(
            atendimento["valor_total"]
            for atendimento in dados
        )

        valor_geral_formatado = (
            f"{valor_geral:,.2f}"
            .replace(",", "@")
            .replace(".", ",")
            .replace("@", ".")
        )

        for atendimento in dados:

            valor = (
                f"{atendimento['valor_total']:,.2f}"
                .replace(",", "@")
                .replace(".", ",")
                .replace("@", ".")
            )

            linhas.append([
                atendimento["id"],
                atendimento["data"],
                atendimento["clinica"],
                atendimento["tipo"],
                atendimento["paciente"],
                atendimento["profissional"],
                atendimento["horario_inicio"],
                atendimento["horario_fim"],
                f"R$ {valor}"
            ])

        layout = [
            [sg.Text(
                "ATENDIMENTOS REGISTRADOS",
                font=("Arial", 18, "bold")
            )],

            [sg.HorizontalSeparator()],

            [sg.Frame(
                "Total de atendimentos",
                [[sg.Text(
                    str(len(linhas)),
                    font=("Arial", 20, "bold")
                )]],
                size=(220, 80)
            ),

             sg.Frame(
                 "Valor total dos atendimentos",
                 [[sg.Text(
                     f"R$ {valor_geral_formatado}",
                     font=("Arial", 20, "bold")
                 )]],
                 size=(300, 80)
             )],

            [sg.Text("Pesquisar:"),
             sg.Input(
                 key="-PESQUISA-",
                 enable_events=True,
                 size=(40, 1)
             ),
             sg.Button("Limpar", key="-LIMPAR-")],

            [sg.Table(
                values=linhas,
                headings=[
                    "ID",
                    "Data",
                    "Clínica",
                    "Tipo",
                    "Paciente",
                    "Profissional",
                    "Início",
                    "Fim",
                    "Valor Total"
                ],
                auto_size_columns=False,
                col_widths=[
                    4, 12, 16, 13, 18, 18, 7, 7, 13
                ],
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
                f"{len(linhas)} atendimentos.",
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
            "Atendimentos Registrados",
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
                    f"{len(linhas)} atendimentos."
                )

            elif evento == "-LIMPAR-":
                janela["-PESQUISA-"].update("")

                janela["-TABELA-"].update(
                    values=linhas
                )

                janela["-CONTADOR-"].update(
                    f"Exibindo {len(linhas)} de "
                    f"{len(linhas)} atendimentos."
                )

        janela.close()

    def mostrar_mensagem(self, mensagem: str) -> None:
        sg.popup(mensagem, title="Atendimentos")

    def exibir_erro(self, mensagem: str) -> None:
        sg.popup_error(mensagem, title="Erro")
