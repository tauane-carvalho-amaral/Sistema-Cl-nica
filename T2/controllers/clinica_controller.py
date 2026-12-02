from views.clinica_view import ClinicaView
from models.model_clinica import Clinica
from datetime import datetime
from daos.clinica_dao import ClinicaDAO

class ClinicaController:
    def __init__(self):
        self.__view = ClinicaView()
        self.__dao = ClinicaDAO()
        self.__clinicas = self.__dao.get_all()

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
                self.__view.exibir_erro("Opção inválida selecionada.")
    
    def incluir(self) -> None:
        dados = self.__view.mostrar_dados()
        
        if self.__dao.get(dados['id']) is not None:
            raise ValueError("Já existe uma clínica cadastrada com este ID.")
        
        if not all([dados['nome'],
                    dados['horario_abertura'],
                    dados['horario_fechamento']]):
            raise ValueError("Nome e horários são obrigatórios para incluir.")
        
        abertura = datetime.strptime(
            dados["horario_abertura"], "%H:%M").time()
        fechamento = datetime.strptime(
            dados["horario_fechamento"], "%H:%M").time()
        
        nova_clinica = Clinica(
            id=dados["id"], 
            nome=dados["nome"], 
            cidade=dados["cidade"], 
            descricao=dados["descricao"], 
            horario_abertura=abertura, 
            horario_fechamento=fechamento
        )
        
        self.__dao.add(nova_clinica.id, nova_clinica)
        self.__clinicas[:] = self.__dao.get_all()
        
        self.__view.mostrar_mensagem(
            "Clínica cadastrada com sucesso!")

    def alterar(self) -> None:
        self.listar()
        self.__view.mostrar_mensagem(
            "Informe o ID da Clínica que deseja alterar e os novos dados:")
        novos_dados = self.__view.mostrar_dados()
        
        clinica = self.__dao.get(novos_dados['id'])
        
        if clinica is None:
            raise ValueError("Clínica não encontrada no sistema.")
        
        if not all([novos_dados["nome"],
                    novos_dados["horario_abertura"],
                    novos_dados["horario_fechamento"]]):
            raise ValueError("Os novos dados (nome e horários) não podem ficar vazios na alteração.")
        
        abertura = datetime.strptime(
            novos_dados["horario_abertura"], "%H:%M").time()

        fechamento = datetime.strptime(
            novos_dados["horario_fechamento"], "%H:%M").time()
        
        dados_anteriores = (
            clinica.nome,
            clinica.cidade,
            clinica.descricao,
            clinica.horario_abertura,
            clinica.horario_fechamento)
        
        clinica.nome = novos_dados["nome"]
        clinica.cidade = novos_dados["cidade"]
        clinica.descricao = novos_dados["descricao"]
        clinica.horario_abertura = abertura
        clinica.horario_fechamento = fechamento
        
        try:
            self.__dao.salver()
        except RuntimeError:
            (clinica.nome,
             clinica.cidade,
             clinica.descricao,
             clinica.horario_abertura,
             clinica.horario_fechamento) = dados_anteriores
            raise
        
        self.__view.mostrar_mensagem(
            "Clínica alterada com sucesso!")

    def excluir(self) -> None:
        self.listar()
        self.__view.mostrar_mensagem(
            "Para EXCLUIR, informe o ID e aperte Enter nos demais campos:")
        dados = self.__view.mostrar_dados()
        
        if self.__dao.get(dados['id']) is None:
            raise ValueError("Clínica não encontrada.")
        
        self.__dao.remove(dados['id'])
        self.__clinicas[:] = self.__dao.get_all()
        self.__view.mostrar_mensagem(
            "Clínica excluída com sucesso!")
        
    def listar(self) -> None:
        clinicas = self.__dao.get_all()

        if not clinicas:
            raise ValueError("Não há clínicas cadastradas.")
        
        lista_clinicas = []

        for clinica in clinicas:
            dados = {
                "id": clinica.id,
                "nome": clinica.nome,
                "cidade": clinica.cidade,
                "descricao": clinica.descricao,
                "horario_abertura": clinica.horario_abertura.strftime("%H:%M"),
                "horario_fechamento": clinica.horario_fechamento.strftime("%H:%M")
            }

        lista_clinicas.append(dados)

        self.__view.mostrar_lista(lista_clinicas)

    def tratar_excecoes(self, funcao_metodo) -> None:
        try:
            funcao_metodo()
        except ValueError as e:
            self.__view.exibir_erro(
                f"Erro de Validação/Dados: {e}")
        except TypeError as e:
            self.__view.exibir_erro(
                f"Erro de Tipagem: {e}")
        except Exception as e:
            self.__view.exibir_erro(
                f"Falha Crítica Inesperada: {e}")

    # Este getter é essencial para o AtendimentoController conseguir ler a lista de clínicas!
    @property
    def clinicas(self) -> list:
        return self.__clinicas
