from views.procedimento_view import ProcedimentoView
from models.model_procedimento import Procedimento
from daos.procedimento_dao import ProcedimentoDAO

class ProcedimentoController:

    def __init__(self, lista_profissionais: list):
        self.__view = ProcedimentoView()
        self.__dao = ProcedimentoDAO()
        self.__procedimentos = self.__dao.get_all()
        self.__profissionais = lista_profissionais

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
                "Já existe um procedimento com este ID."
            )

        if not dados["descricao"].strip() or not dados["custo"] > 0:
            raise ValueError(
                "Descrição e custo maior que zero são obrigatórios."
            )

        profissional = next(
            (p for p in self.__profissionais
             if p.id == dados["id_profissional"]),
            None
        )

        if profissional is None:
            raise ValueError(
                "Profissional não encontrado no sistema."
            )

        novo_procedimento = Procedimento(
            id=dados["id"],
            descricao=dados["descricao"],
            custo=dados["custo"],
            profissional=profissional
        )

        if not novo_procedimento.validar_custo():
            raise ValueError(
                "O custo do procedimento é inválido."
            )

        self.__dao.add(
            novo_procedimento.id, novo_procedimento
        )

        self.__procedimentos[:] = self.__dao.get_all()

        self.__view.mostrar_mensagem(
            "Procedimento cadastrado com sucesso!"
        )

    def alterar(self) -> None:
        self.listar()

        self.__view.mostrar_mensagem(
            "Informe o ID do procedimento que deseja "
            "alterar e os novos dados."
        )

        novos_dados = self.__view.mostrar_dados()
        procedimento = self.__dao.get(novos_dados["id"])

        if procedimento is None:
            raise ValueError(
                "Procedimento não encontrado."
            )

        if not novos_dados["descricao"].strip() or not novos_dados["custo"] > 0:
            raise ValueError(
                "Descrição e custo maior que zero são obrigatórios."
            )

        profissional = next(
            (p for p in self.__profissionais
             if p.id == novos_dados["id_profissional"]),
            None
        )

        if profissional is None:
            raise ValueError(
                "Profissional não encontrado no sistema."
            )

        dados_anteriores = {
            "descricao": procedimento.descricao,
            "custo": procedimento.custo,
            "profissional": procedimento.profissional
        }

        try:
            procedimento.descricao = novos_dados["descricao"]
            procedimento.custo = novos_dados["custo"]
            procedimento.profissional = profissional

            if not procedimento.validar_custo():
                raise ValueError(
                    "O novo custo do procedimento é inválido."
                )

            self.__dao.salvar()

        except (RuntimeError, ValueError, TypeError):
            for atributo, valor in dados_anteriores.items():
                setattr(procedimento, atributo, valor)
            raise

        self.__view.mostrar_mensagem(
            "Procedimento alterado com sucesso!"
        )

    def excluir(self) -> None:
        self.listar()

        self.__view.mostrar_mensagem(
            "Para EXCLUIR, informe o ID e deixe "
            "os demais campos em branco."
        )

        dados = self.__view.mostrar_dados()
        procedimento = self.__dao.get(dados["id"])

        if procedimento is None:
            raise ValueError(
                "Procedimento não encontrado."
            )

        self.__dao.remove(procedimento.id)
        self.__procedimentos[:] = self.__dao.get_all()

        self.__view.mostrar_mensagem(
            "Procedimento excluído com sucesso!"
        )

    def listar(self) -> None:
        procedimentos = self.__dao.get_all()

        if not procedimentos:
            raise ValueError(
                "Nenhum procedimento cadastrado."
            )

        lista_procedimentos = []

        for procedimento in procedimentos:
            dados = {
                "id": procedimento.id,
                "descricao": procedimento.descricao,
                "custo": procedimento.custo,
                "profissional": procedimento.profissional.nome
            }

            lista_procedimentos.append(dados)

        self.__view.mostrar_lista(lista_procedimentos)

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
    def procedimentos(self) -> list:
        return self.__procedimentos
