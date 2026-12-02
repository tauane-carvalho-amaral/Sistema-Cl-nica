from abc import ABC, abstractmethod
from pathlib import Path
import pickle

class DAO(ABC):
    
    @abstractmethod
    def __init__(self, caminho_arquivo: str):
        self.__cache = {}
        self.__caminho_arquivo = caminho_arquivo
        self.carregar()
        
    def add(self, key, obj) -> None:
        if key in self.__cache:
            raise ValueError('Já existe um objeto com esta chave')
        
        self.__cache[key] = obj
        
        try:
            self.salvar()
        except RuntimeError:
            self.__cache.pop(key)
            raise
        
    def get(self, key) -> object:
        return self.__cache.get(key)
    
    def remove(self, key) -> None:
        if key not in self.__cache:
            raise ValueError('Objeto não encontrado')
        
        obj = self.__cache.pop(key)
        
        try:
            self.salvar()
        except RuntimeError:
            self.__cache[key] = obj
            raise
    def get_all(self) -> list:
        return list(self.__cache.values())
    
    def carregar(self) -> None:
        try:
            with open(self.__caminho_arquivo, 'rb') as arquivo:
                dados = pickle.load(arquivo)
                
            if not isinstance(dados, dict):
                raise ValueError('Formato de arquivo inválido')
            
            self.__cache = dados
        
        except FileNotFoundError:
            pass
        
        except (OSError, pickle.PickleError, EOError,
                ValueError, ImportError, AttributeError) as erro:
            self.tratar_erro_persistencia(erro)
            
    def salvar(self) -> None:
        try:
            caminho = Path(self.__caminho_arquivo)
            caminho.parent.mkdir(parents=True, exist_ok=True)
            
            temporario = caminho.with_name(caminho.name + '.tmp')
            with open(temporario, 'wb') as arquivo:
                pickle.dump(self.__cache, arquivo)
                
            temporario.replace(caminho)
            
        except (OSError, pickle.PickleError,
                TypeError, AttributeError) as erro:
            self.tratar_erro_persistencia(erro)
            
    def tratar_erro_persistencia(self, erro: Exception) -> None:
        raise RuntimeError(f'Erro de persistência: {erro}') from erro
