import FreeSimpleGUI as sg
from math import isfinite

class PagamentoView:

    def mostrar_menu(self) -> int:
        layout = [
            [sg.Text(
                "GERENCIAMENTO DE PAGAMENTOS",
                font=("Arial", 16, "bold")
            )],

            [sg.Button(
                "Incluir Pagamento",
                key="-INCLUIR-", size=(30, 2)
            )],

            [sg.Button(
                "Alterar Pagamento",
                key="-ALTERAR-", size=(30, 2)
            )],

            [sg.Button(
                "Excluir Pagamento",
                key="-EXCLUIR-", size=(30, 2)
            )],

            [sg.Button(
                "Listar Pagamentos",
                key="-LISTAR-", size=(30, 2)
            )],

            [sg.Button(
                "Voltar",
                key="-VOLTAR-", size=(30, 2)
            )]
        ]

        janela = sg.Window(
            "Pagamentos",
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

        campos_pix = [
            [sg.Text("CPF do Pagador:", size=(25, 1)),
             sg.Input(key="cpf_pagador", size=(30, 1))]
        ]

        campos_cartao = [
            [sg.Text("Últimos 4 dígitos do Cartão:", size=(25, 1)),
             sg.Input(key="numero_cartao", size=(30, 1))],

            [sg.Text("Bandeira do Cartão:", size=(25, 1)),
             sg.Input(key="bandeira", size=(30, 1))]
        ]

        layout = [
            [sg.Text(
                "DADOS DO PAGAMENTO",
                font=("Arial", 14, "bold")
            )],

            [sg.Text("ID do Pagamento:", size=(25, 1)),
             sg.Input(key="id", size=(30, 1))],

            [sg.Text("ID do Atendimento:", size=(25, 1)),
             sg.Input(key="id_atendimento", size=(30, 1))],

            [sg.Text("Data (DD/MM/AAAA):", size=(25, 1)),
             sg.Input(key="data", size=(30, 1))],

            [sg.Text("Valor (R$):", size=(25, 1)),
             sg.Input(key="valor", size=(30, 1))],

            [sg.Text("Modalidade:", size=(25, 1)),
             sg.Combo(
                 ["Dinheiro", "Pix", "Cartão de Crédito"],
                 readonly=True,
                 enable_events=True,
                 key="tipo",
                 size=(28, 1)
             )],

            [sg.pin(sg.Column(
                campos_pix,
                key="-CAMPOS-PIX-",
                visible=False
            ))],

            [sg.pin(sg.Column(
                campos_cartao,
                key="-CAMPOS-CARTAO-",
                visible=False
            ))],

            [sg.HorizontalSeparator()],

            [sg.Button("Confirmar", key="-CONFIRMAR-"),
             sg.Button("Cancelar", key="-CANCELAR-")]
        ]

        janela = sg.Window(
            "Dados do Pagamento",
            layout
        )

        modalidades = {
            "Dinheiro": "1",
            "Pix": "2",
            "Cartão de Crédito": "3"
        }

        while True:
            evento, valores = janela.read()

            if evento in (sg.WIN_CLOSED, "-CANCELAR-"):
                janela.close()
                raise ValueError("Operação cancelada.")

            if evento == "tipo":

                janela["-CAMPOS-PIX-"].update(
                    visible=valores["tipo"] == "Pix"
                )

                janela["-CAMPOS-CARTAO-"].update(
                    visible=valores["tipo"] == "Cartão de Crédito"
                )

            if evento == "-CONFIRMAR-":
                try:
                    id_atend = valores["id_atendimento"].strip()
                    valor_str = valores["valor"].strip()

                    id_atendimento = (
                        int(id_atend) if id_atend else None
                    )

                    valor = (
                        float(valor_str.replace(",", "."))
                        if valor_str else 0.0
                    )

                    if not isfinite(valor):
                        raise ValueError("Valor inválido.")

                    tipo = modalidades.get(
                        valores["tipo"], ""
                    )

                    dados = {
                        "id": int(valores["id"]),
                        "id_atendimento": id_atendimento,
                        "data": valores["data"],
                        "valor": valor,
                        "tipo": tipo
                    }

                    if tipo == "2":
                        dados["cpf_pagador"] = (
                            valores["cpf_pagador"]
                        )

                    elif tipo == "3":
                        numero_cartao = valores["numero_cartao"].strip()

                        if len(numero_cartao) != 4 or not numero_cartao.isdigit():
                            self.exibir_erro(
                                "Informe somente os últimos "
                                "4 dígitos do cartão."
                            )
                            continue

                        dados["numero_cartao"] = numero_cartao
                        dados["bandeira"] = valores["bandeira"]

                    janela.close()
                    return dados

                except ValueError:
                    self.exibir_erro(
                        "Os IDs devem ser números inteiros "
                        "e o valor deve ser um número válido."
                    )

    def mostrar_lista(self, dados: list) -> None:

        linhas = []
        saldos_atendimentos = {}

        total_recebido = sum(
            pagamento["valor"] for pagamento in dados
        )

        for pagamento in dados:

            restante = round(
                pagamento["valor_restante"], 2
            )

            saldos_atendimentos[
                pagamento["id_atendimento"]
            ] = restante

            if restante == 0:
                situacao = "Quitado"

            elif restante > 0:
                situacao = "Pendente"

            else:
                situacao = "Pago a maior"

            valor_pago = (
                f"{pagamento['valor']:,.2f}"
                .replace(",", "@")
                .replace(".", ",")
                .replace("@", ".")
            )

            valor_restante = (
                f"{restante:,.2f}"
                .replace(",", "@")
                .replace(".", ",")
                .replace("@", ".")
            )

            linhas.append([
                pagamento["id"],
                pagamento["id_atendimento"],
                pagamento["paciente"],
                pagamento["data"],
                pagamento["modalidade"],
                f"R$ {valor_pago}",
                f"R$ {valor_restante}",
                situacao,
                pagamento["detalhes"]
            ])

        total_pendente = sum(
            saldo for saldo in saldos_atendimentos.values()
            if saldo > 0
        )

        recebido_formatado = (
            f"{total_recebido:,.2f}"
            .replace(",", "@")
            .replace(".", ",")
            .replace("@", ".")
        )

        pendente_formatado = (
            f"{total_pendente:,.2f}"
            .replace(",", "@")
            .replace(".", ",")
            .replace("@", ".")
        )

        layout = [
            [sg.Text(
                "PAGAMENTOS REGISTRADOS",
                font=("Arial", 18, "bold")
            )],

            [sg.HorizontalSeparator()],

            [sg.Frame(
                "Total de pagamentos",
                [[sg.Text(
                    str(len(linhas)),
                    font=("Arial", 20, "bold")
                )]],
                size=(200, 80)
            ),

             sg.Frame(
                 "Total recebido",
                 [[sg.Text(
                     f"R$ {recebido_formatado}",
                     font=("Arial", 20, "bold"),
                     text_color="#26734D"
                 )]],
                 size=(220, 80)
             ),

             sg.Frame(
                 "Saldo dos atendimentos listados",
                 [[sg.Text(
                     f"R$ {pendente_formatado}",
                     font=("Arial", 20, "bold"),
                     text_color="#A65D03"
                 )]],
                 size=(280, 80)
             )],

            [sg.Text("Pesquisar:"),
             sg.Input(
                 key="-PESQUISA-",
                 enable_events=True,
                 size=(30, 1)
             ),

             sg.Text("Modalidade:"),
             sg.Combo(
                 [
                     "Todas",
                     "Dinheiro",
                     "Pix",
                     "Cartão de Crédito"
                 ],
                 default_value="Todas",
                 readonly=True,
                 enable_events=True,
                 key="-MODALIDADE-",
                 size=(20, 1)
             ),

             sg.Button("Limpar", key="-LIMPAR-")],

            [sg.Table(
                values=linhas,
                headings=[
                    "ID",
                    "Atend.",
                    "Paciente",
                    "Data",
                    "Modalidade",
                    "Valor Pago",
                    "Restante",
                    "Situação",
                    "Detalhes"
                ],
                auto_size_columns=False,
                col_widths=[
                    4, 7, 17, 11, 17, 12, 12, 12, 20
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
                f"{len(linhas)} pagamentos.",
                key="-CONTADOR-"
            )],

            [sg.Text(
                "O saldo restante corresponde ao atendimento, "
                "considerando todos os seus pagamentos.",
                font=("Arial", 9)
            )],

            [sg.HorizontalSeparator()],

            [sg.Button(
                "Voltar",
                key="-VOLTAR-",
                size=(15, 2)
            )]
        ]

        janela = sg.Window(
            "Pagamentos Registrados",
            layout,
            resizable=True,
            element_justification="center",
            margins=(20, 15)
        )

        while True:
            evento, valores = janela.read()

            if evento in (sg.WIN_CLOSED, "-VOLTAR-"):
                break

            if evento in ("-PESQUISA-", "-MODALIDADE-"):

                pesquisa = valores["-PESQUISA-"].strip().casefold()
                modalidade = valores["-MODALIDADE-"]

                filtradas = [
                    linha for linha in linhas
                    if (
                        modalidade == "Todas"
                        or linha[4] == modalidade
                    )
                    and any(
                        pesquisa in str(campo).casefold()
                        for campo in linha
                    )
                ]

                janela["-TABELA-"].update(
                    values=filtradas
                )

                janela["-CONTADOR-"].update(
                    f"Exibindo {len(filtradas)} de "
                    f"{len(linhas)} pagamentos."
                )

            elif evento == "-LIMPAR-":

                janela["-PESQUISA-"].update("")
                janela["-MODALIDADE-"].update("Todas")

                janela["-TABELA-"].update(
                    values=linhas
                )

                janela["-CONTADOR-"].update(
                    f"Exibindo {len(linhas)} de "
                    f"{len(linhas)} pagamentos."
                )

        janela.close()

    def mostrar_mensagem(self, mensagem: str) -> None:
        sg.popup(mensagem, title="Pagamentos")

    def exibir_erro(self, mensagem: str) -> None:
        sg.popup_error(mensagem, title="Erro")
