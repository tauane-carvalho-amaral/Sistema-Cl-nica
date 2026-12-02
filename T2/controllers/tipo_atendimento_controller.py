from views.tipo_atendimento_view import TipoAtendimentoView
from models.model_tipo_atendimento import TipoAtendimento
from daos.tipo_atendimento_dao import TipoAtendimentoDAO

class TipoAtendimentoController:

    def __init__(self):
        self.__view = TipoAtendimentoView()
        self.__dao = TipoAtendimentoDAO()
        self.__tipos_atendimento = self.__dao.get_all()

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
                "Já existe um tipo de atendimento com este ID."
            )

        if not dados["nome"].strip():
            raise ValueError(
                "O nome do tipo de atendimento é obrigatório."
            )

        novo_tipo = TipoAtendimento(
            id=dados["id"],
            nome=dados["nome"],
            descricao=dados["descricao"]
        )

        self.__dao.add(novo_tipo.id, novo_tipo)
        self.__tipos_atendimento[:] = self.__dao.get_all()

        self.__view.mostrar_mensagem(
            "Tipo de atendimento cadastrado com sucesso!"
        )

    def alterar(self) -> None:
        self.listar()

        self.__view.mostrar_mensagem(
            "Informe o ID que deseja alterar e os novos dados."
        )

        novos_dados = self.__view.mostrar_dados()
        tipo = self.__dao.get(novos_dados["id"])

        if tipo is None:
            raise ValueError(
                "Tipo de atendimento não encontrado."
            )

        if not novos_dados["nome"].strip():
            raise ValueError(
                "O nome não pode ficar vazio."
            )

        dados_anteriores = {
            "nome": tipo.nome,
            "descricao": tipo.descricao
        }

        try:
            tipo.nome = novos_dados["nome"]
            tipo.descricao = novos_dados["descricao"]

            self.__dao.salvar()

        except (RuntimeError, ValueError, TypeError):
            for atributo, valor in dados_anteriores.items():
                setattr(tipo, atributo, valor)
            raise

        self.__view.mostrar_mensagem(
            "Tipo de atendimento alterado com sucesso!"
        )

    def excluir(self) -> None:
        self.listar()

        self.__view.mostrar_mensagem(
            "Para EXCLUIR, informe o ID e deixe "
            "os demais campos em branco."
        )

        dados = self.__view.mostrar_dados()
        tipo = self.__dao.get(dados["id"])

        if tipo is None:
            raise ValueError(
                "Tipo de atendimento não encontrado."
            )

        self.__dao.remove(tipo.id)
        self.__tipos_atendimento[:] = self.__dao.get_all()

        self.__view.mostrar_mensagem(
            "Tipo de atendimento excluído com sucesso!"
        )

    def listar(self) -> None:
        tipos = self.__dao.get_all()

        if not tipos:
            raise ValueError(
                "Nenhum tipo de atendimento cadastrado."
            )

        lista_tipos = []

        for tipo in tipos:
            dados = {
                "id": tipo.id,
                "nome": tipo.nome,
                "descricao": tipo.descricao
            }

            lista_tipos.append(dados)

        self.__view.mostrar_lista(lista_tipos)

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
    def tipos(self) -> list:
        return self.__tipos_atendimento
