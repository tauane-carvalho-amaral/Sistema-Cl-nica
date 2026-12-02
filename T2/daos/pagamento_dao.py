from daos.dao import DAO
from pathlib import Path

class PagamentoDAO(DAO):
    def __init__(self):
        caminho = Path(__file__).resolve().parent.parent
        arquivo = caminho / "dados" / "pagamentos.pkl"

        super().__init__(str(arquivo))
