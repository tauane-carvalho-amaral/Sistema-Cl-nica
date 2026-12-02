from views.pessoa_view import PessoaView
from models.model_pessoa_paciente import Paciente
from models.model_pessoa_profissional_saude import ProfissionalSaude
from datetime import datetime
from daos.pessoa_dao import PessoaDAO

class PessoaController:

    def __init__(self):
        self.__view = PessoaView()
        self.__dao = PessoaDAO()
        self.__pacientes = []
        self.__profissionais = []
        self.atualizar_listas()

    def atualizar_listas(self) -> None:
        pessoas = self.__dao.get_all()

        self.__pacientes[:] = [
            p for p in pessoas if isinstance(p, Paciente)
        ]

        self.__profissionais[:] = [
            p for p in pessoas if isinstance(p, ProfissionalSaude)
        ]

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
            raise ValueError("Já existe um registro com este ID.")

        if not all([
            dados["nome"].strip(),
            dados["cpf"].strip(),
            dados["data_nascimento"]
        ]):
            raise ValueError(
                "Nome, CPF e data de nascimento são obrigatórios."
            )

        data_nasc_obj = datetime.strptime(
            dados["data_nascimento"], "%d/%m/%Y"
        ).date()

        # 1 - Instancia Paciente
        if dados["tipo"] == "1":
            pessoa = Paciente(
                id=dados["id"],
                nome=dados["nome"],
                cpf=dados["cpf"],
                data_nascimento=data_nasc_obj
            )

        # 2 - Instancia Profissional de Saúde
        elif dados["tipo"] == "2":
            if not all([
                dados["especialidade"].strip(),
                dados["registro_profissional"].strip()
            ]):
                raise ValueError(
                    "Especialidade e registro profissional são obrigatórios."
                )

            pessoa = ProfissionalSaude(
                id=dados["id"],
                nome=dados["nome"],
                cpf=dados["cpf"],
                data_nascimento=data_nasc_obj,
                especialidade=dados["especialidade"],
                registro_profissional=dados["registro_profissional"]
            )

        else:
            raise ValueError("Tipo de pessoa inválido.")

        self.__dao.add(pessoa.id, pessoa)
        self.atualizar_listas()

        self.__view.mostrar_mensagem(
            "Pessoa cadastrada com sucesso!"
        )

    def alterar(self) -> None:
        self.listar()

        self.__view.mostrar_mensagem(
            "Para ALTERAR, insira o Tipo, o ID atual e os novos dados:"
        )

        novos_dados = self.__view.mostrar_dados()
        pessoa = self.__dao.get(novos_dados["id"])

        tipos = {
            "1": Paciente,
            "2": ProfissionalSaude
        }

        if not isinstance(pessoa, tipos[novos_dados["tipo"]]):
            raise ValueError("Registro não encontrado no sistema.")

        if not all([
            novos_dados["nome"].strip(),
            novos_dados["cpf"].strip(),
            novos_dados["data_nascimento"]
        ]):
            raise ValueError(
                "Nome, CPF e data de nascimento são obrigatórios."
            )

        data_nascimento = datetime.strptime(
            novos_dados["data_nascimento"], "%d/%m/%Y"
        ).date()

        dados_anteriores = {
            "nome": pessoa.nome,
            "cpf": pessoa.cpf,
            "data_nascimento": pessoa.data_nascimento
        }

        if isinstance(pessoa, ProfissionalSaude):
            if not all([
                novos_dados["especialidade"].strip(),
                novos_dados["registro_profissional"].strip()
            ]):
                raise ValueError(
                    "Especialidade e registro profissional são obrigatórios."
                )

            dados_anteriores["especialidade"] = pessoa.especialidade
            dados_anteriores["registro_profissional"] = (
                pessoa.registro_profissional
            )

        try:
            pessoa.nome = novos_dados["nome"]
            pessoa.cpf = novos_dados["cpf"]
            pessoa.data_nascimento = data_nascimento

            if isinstance(pessoa, ProfissionalSaude):
                pessoa.especialidade = novos_dados["especialidade"]
                pessoa.registro_profissional = (
                    novos_dados["registro_profissional"]
                )

            self.__dao.salvar()

        except (RuntimeError, ValueError, TypeError):
            for atributo, valor in dados_anteriores.items():
                setattr(pessoa, atributo, valor)
            raise

        self.__view.mostrar_mensagem(
            "Cadastro alterado com sucesso!"
        )

    def excluir(self) -> None:
        self.listar()

        self.__view.mostrar_mensagem(
            "Para EXCLUIR, informe o Tipo e o ID. "
            "Deixe os demais campos em branco."
        )

        dados = self.__view.mostrar_dados()
        pessoa = self.__dao.get(dados["id"])

        tipos = {
            "1": Paciente,
            "2": ProfissionalSaude
        }

        if not isinstance(pessoa, tipos[dados["tipo"]]):
            raise ValueError("Cadastro não encontrado.")

        self.__dao.remove(pessoa.id)
        self.atualizar_listas()

        self.__view.mostrar_mensagem(
            "Cadastro excluído com sucesso!"
        )

    def listar(self) -> None:
        pessoas = self.__dao.get_all()

        if not pessoas:
            raise ValueError("Não há pessoas cadastradas no sistema.")

        lista_pessoas = []

        for pessoa in pessoas:
            dados_dict = {
                "id": pessoa.id,
                "nome": pessoa.nome,
                "cpf": pessoa.cpf,
                "data_nascimento": pessoa.data_nascimento.strftime(
                    "%d/%m/%Y"
                )
            }

            if isinstance(pessoa, Paciente):
                dados_dict["tipo"] = "Paciente"

            elif isinstance(pessoa, ProfissionalSaude):
                dados_dict["tipo"] = "Profissional"
                dados_dict["especialidade"] = pessoa.especialidade
                dados_dict["registro_profissional"] = (
                    pessoa.registro_profissional
                )

            lista_pessoas.append(dados_dict)

        self.__view.mostrar_lista(lista_pessoas)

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
                f"Ocorreu um erro crítico: {e}"
            )

    @property
    def pacientes(self) -> list:
        return self.__pacientes

    @property
    def profissionais(self) -> list:
        return self.__profissionais
