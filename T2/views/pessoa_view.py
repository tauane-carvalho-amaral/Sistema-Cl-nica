import FreeSimpleGUI as sg

class PessoaView:

    def mostrar_menu(self) -> int:
        layout = [
            [sg.Text("GERENCIAMENTO DE PESSOAS",
                     font=("Arial", 16, "bold"))],

            [sg.Button("Incluir Pessoa",
                       key="-INCLUIR-", size=(30, 2))],

            [sg.Button("Alterar Pessoa",
                       key="-ALTERAR-", size=(30, 2))],

            [sg.Button("Excluir Pessoa",
                       key="-EXCLUIR-", size=(30, 2))],

            [sg.Button("Listar Pessoas",
                       key="-LISTAR-", size=(30, 2))],

            [sg.Button("Voltar",
                       key="-VOLTAR-", size=(30, 2))]
        ]

        janela = sg.Window(
            "Pessoas",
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

        campos_profissional = [
            [sg.Text("Especialidade:", size=(22, 1)),
             sg.Input(key="especialidade", size=(30, 1))],

            [sg.Text("Registro Profissional:", size=(22, 1)),
             sg.Input(key="registro_profissional", size=(30, 1))]
        ]

        layout = [
            [sg.Text("DADOS DA PESSOA",
                     font=("Arial", 14, "bold"))],

            [sg.Text("Tipo:", size=(22, 1)),
             sg.Combo(
                 ["Paciente", "Profissional de Saúde"],
                 default_value="Paciente",
                 readonly=True,
                 enable_events=True,
                 key="tipo",
                 size=(28, 1)
             )],

            [sg.Text("ID:", size=(22, 1)),
             sg.Input(key="id", size=(30, 1))],

            [sg.Text("Nome:", size=(22, 1)),
             sg.Input(key="nome", size=(30, 1))],

            [sg.Text("CPF:", size=(22, 1)),
             sg.Input(key="cpf", size=(30, 1))],

            [sg.Text("Nascimento (DD/MM/AAAA):", size=(22, 1)),
             sg.Input(key="data_nascimento", size=(30, 1))],

            [sg.pin(sg.Column(
                campos_profissional,
                key="-CAMPOS-PROFISSIONAL-",
                visible=False
            ))],

            [sg.HorizontalSeparator()],

            [sg.Button("Confirmar"), sg.Button("Cancelar")]
        ]

        janela = sg.Window("Dados da Pessoa", layout)

        while True:
            evento, valores = janela.read()

            if evento in (sg.WIN_CLOSED, "Cancelar"):
                janela.close()
                raise ValueError("Operação cancelada.")

            if evento == "tipo":
                janela["-CAMPOS-PROFISSIONAL-"].update(
                    visible=valores["tipo"] == "Profissional de Saúde"
                )

            if evento == "Confirmar":
                try:
                    tipo = (
                        "1" if valores["tipo"] == "Paciente"
                        else "2"
                    )

                    dados = {
                        "tipo": tipo,
                        "id": int(valores["id"]),
                        "nome": valores["nome"],
                        "cpf": valores["cpf"],
                        "data_nascimento": valores["data_nascimento"]
                    }

                    if tipo == "2":
                        dados["especialidade"] = valores["especialidade"]
                        dados["registro_profissional"] = valores["registro_profissional"]

                    janela.close()
                    return dados

                except ValueError:
                    self.exibir_erro(
                        "O ID deve ser um número inteiro."
                    )
                    
    def mostrar_lista(self, dados: list) -> None:

        pacientes = []
        profissionais = []

        for pessoa in dados:

            if pessoa["tipo"] == "Paciente":
                pacientes.append([
                    pessoa["id"],
                    pessoa["nome"],
                    pessoa["cpf"],
                    pessoa["data_nascimento"]
                ])

            elif pessoa["tipo"] == "Profissional":
                profissionais.append([
                    pessoa["id"],
                    pessoa["nome"],
                    pessoa["cpf"],
                    pessoa["data_nascimento"],
                    pessoa["especialidade"],
                    pessoa["registro_profissional"]
                ])

        tabela_pacientes = [
            [sg.Text(
                f"PACIENTES ({len(pacientes)})",
                font=("Arial", 12, "bold")
            )],

            [sg.Table(
                values=pacientes,
                headings=[
                    "ID", "Nome", "CPF", "Nascimento"
                ],
                auto_size_columns=False,
                col_widths=[5, 25, 15, 15],
                justification="left",
                num_rows=6,
                key="-TABELA-PACIENTES-"
            )]
        ]

        tabela_profissionais = [
            [sg.Text(
                f"PROFISSIONAIS DE SAÚDE ({len(profissionais)})",
                font=("Arial", 12, "bold")
            )],

            [sg.Table(
                values=profissionais,
                headings=[
                    "ID", "Nome", "CPF", "Nascimento",
                    "Especialidade", "Registro"
                ],
                auto_size_columns=False,
                col_widths=[5, 25, 15, 15, 20, 15],
                justification="left",
                num_rows=6,
                key="-TABELA-PROFISSIONAIS-"
            )]
        ]

        layout = [
            [sg.Text(
                "PESSOAS CADASTRADAS",
                font=("Arial", 16, "bold")
            )],

            [sg.Text(f"Total de pessoas: {len(dados)}"),
             sg.Text(f"Pacientes: {len(pacientes)}"),
             sg.Text(f"Profissionais: {len(profissionais)}")],

            [sg.Text("Exibir:"),
             sg.Combo(
                 ["Todos", "Pacientes", "Profissionais de Saúde"],
                 default_value="Todos",
                 readonly=True,
                 enable_events=True,
                 key="-FILTRO-",
                 size=(25, 1)
             )],

            [sg.HorizontalSeparator()],

            [sg.pin(sg.Column(
                tabela_pacientes,
                key="-PACIENTES-"
            ))],

            [sg.pin(sg.Column(
                tabela_profissionais,
                key="-PROFISSIONAIS-"
            ))],

            [sg.HorizontalSeparator()],

            [sg.Button(
                "Voltar",
                key="-VOLTAR-",
                size=(15, 2)
            )]
        ]

        janela = sg.Window(
            "Pessoas Cadastradas",
            layout,
            resizable=True
        )

        while True:
            evento, valores = janela.read()

            if evento in (sg.WIN_CLOSED, "-VOLTAR-"):
                break

            if evento == "-FILTRO-":
                filtro = valores["-FILTRO-"]

                janela["-PACIENTES-"].update(
                    visible=filtro in ("Todos", "Pacientes")
                )

                janela["-PROFISSIONAIS-"].update(
                    visible=filtro in ("Todos", "Profissionais de Saúde")
                )

        janela.close()

    def mostrar_mensagem(self, mensagem: str) -> None:
        sg.popup(mensagem, title="Pessoas")

    def exibir_erro(self, mensagem: str) -> None:
        sg.popup_error(mensagem, title="Erro")
