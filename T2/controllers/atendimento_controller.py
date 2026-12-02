from views.atendimento_view import AtendimentoView
from models.model_atendimento import Atendimento
from daos.atendimento_dao import AtendimentoDAO
from datetime import datetime

class AtendimentoController:

    def __init__(self, clinicas: list, pacientes: list,
                 profissionais: list, tipos: list,
                 procedimentos: list):

        self.__view = AtendimentoView()
        self.__dao = AtendimentoDAO()
        self.__atendimentos = self.__dao.get_all()
        self.__clinicas = clinicas
        self.__pacientes = pacientes
        self.__profissionais = profissionais
        self.__tipos = tipos
        self.__procedimentos_cadastrados = procedimentos

    def abrir_menu(self) -> None:
        opcoes = {
            1: self.incluir,
            2: self.alterar,
            3: self.excluir,
            4: self.listar
        }

        while True:
            opcao = self.__view.mostrar_menu()

            if opcao == 0:
                break

            elif opcao in opcoes:
                self.tratar_excecoes(opcoes[opcao])

            else:
                self.__view.exibir_erro(
                    "Opção inválida selecionada."
                )

    def incluir(self) -> None:
        dados = self.__view.mostrar_dados()

        if self.__dao.get(dados["id"]) is not None:
            raise ValueError(
                "Já existe um atendimento com este ID."
            )

        clinica = next(
            (c for c in self.__clinicas
             if c.id == dados["id_clinica"]), None
        )

        paciente = next(
            (p for p in self.__pacientes
             if p.id == dados["id_paciente"]), None
        )

        profissional = next(
            (p for p in self.__profissionais
             if p.id == dados["id_profissional"]), None
        )

        tipo = next(
            (t for t in self.__tipos
             if t.id == dados["id_tipo"]), None
        )

        if not all([clinica, paciente, profissional, tipo]):
            raise ValueError(
                "Um ou mais IDs informados não existem no sistema."
            )

        data = datetime.strptime(
            dados["data"], "%d/%m/%Y"
        ).date()

        horario_inicio = datetime.strptime(
            dados["horario_inicio"], "%H:%M"
        ).time()

        horario_fim = datetime.strptime(
            dados["horario_fim"], "%H:%M"
        ).time()

        procedimentos = []

        if dados["procedimentos_str"].strip():

            for id_str in dados["procedimentos_str"].split(","):

                try:
                    id_procedimento = int(id_str.strip())

                    procedimento = next(
                        (p for p in self.__procedimentos_cadastrados
                         if p.id == id_procedimento), None
                    )

                    if procedimento is not None:
                        procedimentos.append(procedimento)

                    else:
                        self.__view.exibir_erro(
                            f"Procedimento ID {id_procedimento} "
                            "não encontrado e ignorado."
                        )

                except ValueError:
                    self.__view.exibir_erro(
                        f"O valor '{id_str}' não é um ID válido."
                    )

        valor_total = sum(
            p.custo for p in procedimentos
        )

        novo_atendimento = Atendimento(
            id=dados["id"],
            clinica=clinica,
            paciente=paciente,
            profissional=profissional,
            data=data,
            horario_inicio=horario_inicio,
            horario_fim=horario_fim,
            tipo_atendimento=tipo,
            procedimentos=procedimentos,
            valor_total=valor_total
        )

        novo_atendimento.validar_regras_agendamento()

        self.__dao.add(
            novo_atendimento.id, novo_atendimento
        )

        self.__atendimentos[:] = self.__dao.get_all()

        self.__view.mostrar_mensagem(
            "Atendimento registrado com sucesso!"
        )

    def alterar(self) -> None:
        self.listar()

        id_selecionado = self.__view.selecionar_atendimento()
        atendimento = self.__dao.get(id_selecionado)

        if atendimento is None:
            raise ValueError(
                "Atendimento não encontrado."
            )

        self.__view.mostrar_mensagem(
            "Informe os novos dados do atendimento. "
            "O ID e os procedimentos atuais serão mantidos."
        )

        novos_dados = self.__view.mostrar_dados()

        clinica = next(
            (c for c in self.__clinicas
             if c.id == novos_dados["id_clinica"]), None
        )

        paciente = next(
            (p for p in self.__pacientes
             if p.id == novos_dados["id_paciente"]), None
        )

        profissional = next(
            (p for p in self.__profissionais
             if p.id == novos_dados["id_profissional"]), None
        )

        tipo = next(
            (t for t in self.__tipos
             if t.id == novos_dados["id_tipo"]), None
        )

        if not all([clinica, paciente, profissional, tipo]):
            raise ValueError(
                "Um ou mais IDs informados não existem."
            )

        data = datetime.strptime(
            novos_dados["data"], "%d/%m/%Y"
        ).date()

        horario_inicio = datetime.strptime(
            novos_dados["horario_inicio"], "%H:%M"
        ).time()

        horario_fim = datetime.strptime(
            novos_dados["horario_fim"], "%H:%M"
        ).time()

        dados_anteriores = {
            "clinica": atendimento.clinica,
            "paciente": atendimento.paciente,
            "profissional": atendimento.profissional,
            "tipo_atendimento": atendimento.tipo_atendimento,
            "data": atendimento.data,
            "horario_inicio": atendimento.horario_inicio,
            "horario_fim": atendimento.horario_fim
        }

        try:
            atendimento.clinica = clinica
            atendimento.paciente = paciente
            atendimento.profissional = profissional
            atendimento.tipo_atendimento = tipo
            atendimento.data = data
            atendimento.horario_inicio = horario_inicio
            atendimento.horario_fim = horario_fim

            atendimento.validar_regras_agendamento()
            atendimento.calcular_valor_total()

            self.__dao.salvar()

        except (RuntimeError, ValueError, TypeError):

            for atributo, valor in dados_anteriores.items():
                setattr(atendimento, atributo, valor)

            raise

        self.__view.mostrar_mensagem(
            "Atendimento alterado com sucesso!"
        )

    def excluir(self) -> None:
        self.listar()

        id_selecionado = self.__view.selecionar_atendimento()
        atendimento = self.__dao.get(id_selecionado)

        if atendimento is None:
            raise ValueError(
                "Atendimento não encontrado."
            )

        self.__dao.remove(atendimento.id)
        self.__atendimentos[:] = self.__dao.get_all()

        self.__view.mostrar_mensagem(
            "Atendimento excluído com sucesso!"
        )

    def listar(self) -> None:
        atendimentos = self.__dao.get_all()

        if not atendimentos:
            raise ValueError(
                "Não há atendimentos registrados."
            )

        lista_atendimentos = []

        for atendimento in atendimentos:

            dados = {
                "id": atendimento.id,
                "data": atendimento.data.strftime("%d/%m/%Y"),
                "clinica": atendimento.clinica.nome,
                "tipo": atendimento.tipo_atendimento.nome,
                "paciente": atendimento.paciente.nome,
                "profissional": atendimento.profissional.nome,
                "horario_inicio":
                    atendimento.horario_inicio.strftime("%H:%M"),
                "horario_fim":
                    atendimento.horario_fim.strftime("%H:%M"),
                "valor_total": atendimento.calcular_valor_total()
            }

            lista_atendimentos.append(dados)

        self.__view.mostrar_lista(lista_atendimentos)

    def tratar_excecoes(self, funcao_metodo) -> None:
        try:
            funcao_metodo()

        except ValueError as e:
            self.__view.exibir_erro(
                f"Erro de Validação: {e}"
            )

        except TypeError as e:
            self.__view.exibir_erro(
                f"Erro de Tipagem: {e}"
            )

        except RuntimeError as e:
            self.__view.exibir_erro(str(e))

        except Exception as e:
            self.__view.exibir_erro(
                f"Erro inesperado: {e}"
            )

    @property
    def atendimentos(self) -> list:
        return self.__atendimentos
