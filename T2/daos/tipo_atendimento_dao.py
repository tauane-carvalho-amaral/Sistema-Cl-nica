from daos.dao import DAO
from pathlib import Path

class TipoAtendimentoDAO(DAO):
    def __init__(self):
        caminho = Path(__file__).resolve().parent.parent
        arquivo = caminho / "dados" / "tipos_atendimento.pkl"

        super().__init__(str(arquivo))
