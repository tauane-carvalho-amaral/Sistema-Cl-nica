import FreeSimpleGUI as sg

class RelatorioView:

    def mostrar_menu(self) -> int:

        layout = [
            [sg.Column(
                [
                    [sg.Text(
                        "CENTRAL DE RELATÓRIOS",
                        font=("Arial", 22, "bold"),
                        background_color="#294B6B",
                        text_color="#FFFFFF"
                    )],

                    [sg.Text(
                        "Sistema de Clínicas | Indicadores gerenciais",
                        font=("Arial", 11),
                        background_color="#294B6B",
                        text_color="#DCE9F5"
                    )]
                ],
                background_color="#294B6B",
                element_justification="center",
                expand_x=True,
                pad=(0, 10)
            )],

            [sg.Text(
                "01 — CLÍNICAS",
                font=("Arial", 12, "bold"),
                text_color="#294B6B"
            )],

            [sg.Button(
                "Clínica com Mais Atendimentos",
                key="-CLINICA-",
                size=(64, 2),
                button_color=("#FFFFFF", "#53799C")
            )],

            [sg.HorizontalSeparator()],

            [sg.Text(
                "02 — ATENDIMENTOS",
                font=("Arial", 12, "bold"),
                text_color="#294B6B"
            )],

            [sg.Button(
                "Atendimento Mais Caro",
                key="-ATENDIMENTO-CARO-",
                size=(30, 2),
                button_color=("#FFFFFF", "#53799C")
            ),

             sg.Button(
                 "Atendimento Mais Barato",
                 key="-ATENDIMENTO-BARATO-",
                 size=(30, 2),
                 button_color=("#FFFFFF", "#53799C")
             )],

            [sg.HorizontalSeparator()],

            [sg.Text(
                "03 — PROCEDIMENTOS",
                font=("Arial", 12, "bold"),
                text_color="#294B6B"
            )],

            [sg.Button(
                "Procedimento Mais Realizado",
                key="-PROCEDIMENTO-POPULAR-",
                size=(64, 2),
                button_color=("#FFFFFF", "#53799C")
            )],

            [sg.Button(
                "Procedimento Mais Caro",
                key="-PROCEDIMENTO-CARO-",
                size=(30, 2),
                button_color=("#FFFFFF", "#53799C")
            ),

             sg.Button(
                 "Procedimento Mais Barato",
                 key="-PROCEDIMENTO-BARATO-",
                 size=(30, 2),
                 button_color=("#FFFFFF", "#53799C")
             )],

            [sg.HorizontalSeparator()],

            [sg.Text(
                "Selecione um relatório para consultar os resultados.",
                font=("Arial", 10)
            )],

            [sg.Button(
                "Voltar",
                key="-VOLTAR-",
                size=(20, 2),
                button_color=("#FFFFFF", "#294B6B")
            )]
        ]

        janela = sg.Window(
            "Central de Relatórios",
            layout,
            element_justification="center",
            margins=(20, 15)
        )

        evento, valores = janela.read()
        janela.close()

        opcoes = {
            "-CLINICA-": 1,
            "-ATENDIMENTO-CARO-": 2,
            "-ATENDIMENTO-BARATO-": 3,
            "-PROCEDIMENTO-POPULAR-": 4,
            "-PROCEDIMENTO-CARO-": 5,
            "-PROCEDIMENTO-BARATO-": 6,
            "-VOLTAR-": 0,
            sg.WIN_CLOSED: 0
        }

        return opcoes.get(evento, -1)

    def __mostrar_relatorio(self, titulo: str, rotulo: str,
                            destaque: str, detalhes: list) -> None:

        informacoes = []

        for campo, valor in detalhes:

            informacoes.append([
                sg.Text(
                    f"{campo}:",
                    font=("Arial", 11),
                    size=(25, 1),
                    text_color="#475569",
                    background_color="#E8F1FA"
                ),

                sg.Text(
                    str(valor),
                    font=("Arial", 11, "bold"),
                    text_color="#26394C",
                    background_color="#E8F1FA"
                )
            ])

        layout = [
            [sg.Column(
                [
                    [sg.Text(
                        "SISTEMA DE CLÍNICAS",
                        font=("Arial", 10),
                        background_color="#294B6B",
                        text_color="#DCE9F5"
                    )],

                    [sg.Text(
                        titulo.upper(),
                        font=("Arial", 18, "bold"),
                        background_color="#294B6B",
                        text_color="#FFFFFF"
                    )]
                ],
                background_color="#294B6B",
                element_justification="center",
                expand_x=True,
                pad=(0, 10)
            )],

            [sg.Column(
                [
                    [sg.Text(
                        rotulo,
                        font=("Arial", 11, "bold"),
                        background_color="#FFFFFF",
                        text_color="#53799C"
                    )],

                    [sg.Text(
                        destaque,
                        font=("Arial", 28, "bold"),
                        background_color="#FFFFFF",
                        text_color="#294B6B",
                        justification="center",
                        pad=(20, 20)
                    )]
                ],
                background_color="#FFFFFF",
                element_justification="center",
                expand_x=True,
                pad=(0, 10)
            )],

            [sg.Text(
                "INFORMAÇÕES DO RELATÓRIO",
                font=("Arial", 12, "bold"),
                text_color="#294B6B"
            )],

            [sg.Column(
                informacoes,
                background_color="#E8F1FA",
                expand_x=True,
                pad=(0, 10)
            )],

            [sg.HorizontalSeparator()],

            [sg.Text(
                "Relatório gerado a partir dos registros do sistema.",
                font=("Arial", 10),
                text_color="#475569"
            )],

            [sg.Button(
                "Voltar aos Relatórios",
                key="-VOLTAR-",
                size=(22, 2),
                button_color=("#FFFFFF", "#53799C")
            )]
        ]

        janela = sg.Window(
            titulo,
            layout,
            element_justification="center",
            margins=(20, 15),
            resizable=True
        )

        while True:
            evento, valores = janela.read()

            if evento in (sg.WIN_CLOSED, "-VOLTAR-"):
                break

        janela.close()

    def mostrar_clinica_mais_atendimentos(
            self, clinica_nome: str, total: int) -> None:

        self.__mostrar_relatorio(
            titulo="Clínica com Mais Atendimentos",
            rotulo="CLÍNICA DESTAQUE",
            destaque=clinica_nome,
            detalhes=[
                ("Atendimentos realizados", total)
            ]
        )

    def mostrar_atendimento_mais_caro(self, dados: dict) -> None:

        valor = (
            f"{dados['valor']:,.2f}"
            .replace(",", "@")
            .replace(".", ",")
            .replace("@", ".")
        )

        self.__mostrar_relatorio(
            titulo="Atendimento Mais Caro",
            rotulo="MAIOR VALOR DE ATENDIMENTO",
            destaque=f"R$ {valor}",
            detalhes=[
                ("ID do atendimento", dados["id"]),
                ("Paciente", dados["paciente"]),
                ("Data", dados["data"])
            ]
        )

    def mostrar_atendimento_mais_barato(self, dados: dict) -> None:

        valor = (
            f"{dados['valor']:,.2f}"
            .replace(",", "@")
            .replace(".", ",")
            .replace("@", ".")
        )

        self.__mostrar_relatorio(
            titulo="Atendimento Mais Barato",
            rotulo="MENOR VALOR DE ATENDIMENTO",
            destaque=f"R$ {valor}",
            detalhes=[
                ("ID do atendimento", dados["id"]),
                ("Paciente", dados["paciente"]),
                ("Data", dados["data"])
            ]
        )

    def mostrar_procedimento_popular(
            self, nome: str, qtd: int) -> None:

        self.__mostrar_relatorio(
            titulo="Procedimento Mais Realizado",
            rotulo="PROCEDIMENTO DESTAQUE",
            destaque=nome,
            detalhes=[
                ("Quantidade de realizações", qtd)
            ]
        )

    def mostrar_procedimento_mais_caro(self, dados: dict) -> None:

        custo = (
            f"{dados['custo']:,.2f}"
            .replace(",", "@")
            .replace(".", ",")
            .replace("@", ".")
        )

        self.__mostrar_relatorio(
            titulo="Procedimento Mais Caro",
            rotulo="MAIOR CUSTO",
            destaque=f"R$ {custo}",
            detalhes=[
                ("ID do procedimento", dados["id"]),
                ("Descrição", dados["descricao"])
            ]
        )

    def mostrar_procedimento_mais_barato(self, dados: dict) -> None:

        custo = (
            f"{dados['custo']:,.2f}"
            .replace(",", "@")
            .replace(".", ",")
            .replace("@", ".")
        )

        self.__mostrar_relatorio(
            titulo="Procedimento Mais Barato",
            rotulo="MENOR CUSTO",
            destaque=f"R$ {custo}",
            detalhes=[
                ("ID do procedimento", dados["id"]),
                ("Descrição", dados["descricao"])
            ]
        )

    def mostrar_mensagem(self, msg: str) -> None:
        sg.popup(msg, title="Relatórios")

    def exibir_erro(self, mensagem: str) -> None:
        sg.popup_error(mensagem, title="Erro")
