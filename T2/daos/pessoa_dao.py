from daos.dao import DAO
from pathlib import Path

class PessoaDAO(DAO):
    def __init__(self):
        caminho = Path(__file__).resolve().parent.parent
        arquivo = caminho / 'dados' / 'pessoas.pkl'
        
        super().__init__(str(arquivo))
