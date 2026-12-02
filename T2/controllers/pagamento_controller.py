
from views.pagamento_view import PagamentoView
from models.model_pagamento_dinheiro import PagamentoDinheiro
from models.model_pagamento_pix import PagamentoPix
from models.model_pagamento_cartao import PagamentoCartao
from daos.pagamento_dao import PagamentoDAO
from datetime import datetime
from math import isfinite


class PagamentoController:

    def __init__(self, lista_atendimentos: list):
        self.__view = PagamentoView()
        self.__dao = PagamentoDAO()
        self.__pagamentos = self.__dao.get_all()
        self.__atendimentos = lista_atendimentos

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
                "Já existe um pagamento com este ID."
            )

        if not isfinite(dados["valor"]) or dados["valor"] <= 0:
            raise ValueError(
                "O valor do pagamento deve ser maior que zero."
            )

        atendimento = next(
            (a for a in self.__atendimentos
             if a.id == dados["id_atendimento"]), None
        )

        if atendimento is None:
            raise ValueError(
                "Atendimento não encontrado no sistema."
            )

        data_pagamento = datetime.strptime(
            dados["data"], "%d/%m/%Y"
        ).date()

        if data_pagamento > atendimento.data:
            raise ValueError(
                "A data do pagamento não pode ser posterior "
                "à data do atendimento."
            )

        if dados["tipo"] == "1":
            novo_pagamento = PagamentoDinheiro(
                id=dados["id"],
                data=data_pagamento,
                atendimento=atendimento,
                valor_pago=dados["valor"],
                paciente=atendimento.paciente
            )

        elif dados["tipo"] == "2":

            if not dados.get("cpf_pagador"):
                raise ValueError(
                    "O CPF do pagador é obrigatório para Pix."
                )

            novo_pagamento = PagamentoPix(
                id=dados["id"],
                data=data_pagamento,
                atendimento=atendimento,
                valor_pago=dados["valor"],
                paciente=atendimento.paciente,
                cpf_pagador=dados["cpf_pagador"]
            )

        elif dados["tipo"] == "3":

            if not dados.get("numero_cartao") or not dados.get("bandeira"):
                raise ValueError(
                    "Os dados do cartão são obrigatórios."
                )

            novo_pagamento = PagamentoCartao(
                id=dados["id"],
                data=data_pagamento,
                atendimento=atendimento,
                valor_pago=dados["valor"],
                paciente=atendimento.paciente,
                numero_cartao=dados["numero_cartao"][-4:],
                bandeira=dados["bandeira"]
            )

        else:
            raise ValueError(
                "Modalidade de pagamento inválida."
            )

        if not novo_pagamento.confirmar_pagamento():
            raise ValueError(
                "Não foi possível confirmar o pagamento."
            )

        self.__dao.add(
            novo_pagamento.id, novo_pagamento
        )

        self.__pagamentos[:] = self.__dao.get_all()

        valor_restante = novo_pagamento.calcular_valor_restante(
            self.__pagamentos
        )

        self.__view.mostrar_mensagem(
            "Pagamento registrado com sucesso!\n"
            f"Valor restante: R$ {valor_restante:.2f}"
        )

    def alterar(self) -> None:
        self.__view.exibir_erro(
            "Por questões de auditoria financeira, "
            "os pagamentos não devem ser alterados.\n"
            "Exclua o registro incorreto e insira um novo."
        )

    def excluir(self) -> None:
        self.listar()

        self.__view.mostrar_mensagem(
            "Para EXCLUIR, informe o ID do pagamento "
            "e deixe os demais campos em branco."
        )

        dados = self.__view.mostrar_dados()
        pagamento = self.__dao.get(dados["id"])

        if pagamento is None:
            raise ValueError(
                "Pagamento não encontrado."
            )

        self.__dao.remove(pagamento.id)
        self.__pagamentos[:] = self.__dao.get_all()

        self.__view.mostrar_mensagem(
            "Pagamento excluído com sucesso!"
        )

    def listar(self) -> None:
        pagamentos = self.__dao.get_all()

        if not pagamentos:
            raise ValueError(
                "Nenhum pagamento registrado."
            )

        lista_pagamentos = []

        for pagamento in pagamentos:

            dados = {
                "id": pagamento.id,
                "id_atendimento": pagamento.atendimento.id,
                "paciente": pagamento.paciente.nome,
                "data": pagamento.data.strftime("%d/%m/%Y"),
                "valor": pagamento.valor_pago,
                "valor_restante":
                    pagamento.calcular_valor_restante(
                        self.__pagamentos
                    )
            }

            if isinstance(pagamento, PagamentoDinheiro):
                dados["modalidade"] = "Dinheiro"
                dados["detalhes"] = "-"

            elif isinstance(pagamento, PagamentoPix):
                dados["modalidade"] = "Pix"

                cpf = str(pagamento.cpf_pagador)
                dados["detalhes"] = (
                    f"CPF: ***.***.***-{cpf[-2:]}"
                )

            elif isinstance(pagamento, PagamentoCartao):
                dados["modalidade"] = "Cartão de Crédito"

                dados["detalhes"] = (
                    f"**** {str(pagamento.numero_cartao)[-4:]} "
                    f"({pagamento.bandeira})"
                )

            lista_pagamentos.append(dados)

        self.__view.mostrar_lista(lista_pagamentos)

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
    def pagamentos(self) -> list:
        return self.__pagamentos
