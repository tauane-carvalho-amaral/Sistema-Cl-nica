import FreeSimpleGUI as sg
from math import isfinite

class ProcedimentoView:

    def mostrar_menu(self) -> int:
        layout = [
            [sg.Text(
                "GERENCIAMENTO DE PROCEDIMENTOS",
                font=("Arial", 16, "bold")
            )],

            [sg.Button(
                "Incluir Procedimento",
                key="-INCLUIR-", size=(30, 2)
            )],

            [sg.Button(
                "Alterar Procedimento",
                key="-ALTERAR-", size=(30, 2)
            )],

            [sg.Button(
                "Excluir Procedimento",
                key="-EXCLUIR-", size=(30, 2)
            )],

            [sg.Button(
                "Listar Procedimentos",
                key="-LISTAR-", size=(30, 2)
            )],

            [sg.Button(
                "Voltar",
                key="-VOLTAR-", size=(30, 2)
            )]
        ]

        janela = sg.Window(
            "Procedimentos",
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
                "DADOS DO PROCEDIMENTO",
                font=("Arial", 14, "bold")
            )],

            [sg.Text("ID:", size=(25, 1)),
             sg.Input(key="id", size=(30, 1))],

            [sg.Text("Descrição:", size=(25, 1)),
             sg.Input(key="descricao", size=(30, 1))],

            [sg.Text("Custo (R$):", size=(25, 1)),
             sg.Input(key="custo", size=(30, 1))],

            [sg.Text("ID do Profissional:", size=(25, 1)),
             sg.Input(key="id_profissional", size=(30, 1))],

            [sg.HorizontalSeparator()],

            [sg.Button("Confirmar", key="-CONFIRMAR-"),
             sg.Button("Cancelar", key="-CANCELAR-")]
        ]

        janela = sg.Window(
            "Dados do Procedimento",
            layout
        )

        while True:
            evento, valores = janela.read()

            if evento in (sg.WIN_CLOSED, "-CANCELAR-"):
                janela.close()
                raise ValueError("Operação cancelada.")

            if evento == "-CONFIRMAR-":
                try:
                    custo_str = valores["custo"].strip()
                    id_prof = valores["id_profissional"].strip()

                    custo = (
                        float(custo_str.replace(",", "."))
                        if custo_str else 0.0
                    )

                    if not isfinite(custo):
                        raise ValueError("Custo inválido.")

                    id_profissional = (
                        int(id_prof) if id_prof else None
                    )

                    dados = {
                        "id": int(valores["id"]),
                        "descricao": valores["descricao"],
                        "custo": custo,
                        "id_profissional": id_profissional
                    }

                    janela.close()
                    return dados

                except ValueError:
                    self.exibir_erro(
                        "Os IDs devem ser números inteiros "
                        "e o custo deve ser um número válido."
                    )

    def mostrar_lista(self, dados: list) -> None:

        linhas = []

        for procedimento in dados:
            custo = f"{procedimento['custo']:,.2f}"
            custo = custo.replace(",", "@")
            custo = custo.replace(".", ",")
            custo = custo.replace("@", ".")

            linhas.append([
                procedimento["id"],
                procedimento["descricao"],
                f"R$ {custo}",
                procedimento["profissional"]
            ])

        layout = [
            [sg.Text(
                "PROCEDIMENTOS CADASTRADOS",
                font=("Arial", 18, "bold")
            )],

            [sg.HorizontalSeparator()],

            [sg.Text(
                f"Total de procedimentos: {len(linhas)}",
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
                    "Descrição",
                    "Custo",
                    "Profissional Responsável"
                ],
                auto_size_columns=False,
                col_widths=[5, 30, 15, 30],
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
                f"{len(linhas)} procedimentos.",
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
            "Procedimentos Cadastrados",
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
                    f"{len(linhas)} procedimentos."
                )

            elif evento == "-LIMPAR-":
                janela["-PESQUISA-"].update("")

                janela["-TABELA-"].update(
                    values=linhas
                )

                janela["-CONTADOR-"].update(
                    f"Exibindo {len(linhas)} de "
                    f"{len(linhas)} procedimentos."
                )

        janela.close()

    def mostrar_mensagem(self, mensagem: str) -> None:
        sg.popup(mensagem, title="Procedimentos")

    def exibir_erro(self, mensagem: str) -> None:
        sg.popup_error(mensagem, title="Erro")
