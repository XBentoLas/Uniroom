from app.repositories.salas_repository import SalasRepository
from sqlalchemy.exc import SQLAlchemyError


class SalasService:
    @staticmethod
    def get_all():
        """Retorna todas as salas cadastradas."""
        try:
            return SalasRepository.get_all()
        except SQLAlchemyError as e:
            raise RuntimeError("Erro ao buscar salas") from e

    @staticmethod
    def get_by_id(id):
        """Busca uma sala pelo ID."""
        try:
            sala = SalasRepository.get_by_id(id)
        except SQLAlchemyError as e:
            raise RuntimeError("Erro ao buscar sala") from e

        if not sala:
            raise ValueError("Sala não encontrada")
        return sala

    @staticmethod
    def create(data):
        """Cria uma nova sala no banco de dados."""
        numero = data.get("NumeroSala")
        predio = data.get("IdPredio")
        capacidade = data.get("Capacidade")

        # Validações
        if SalasRepository.exists(numero, predio):
            raise ValueError("Já existe uma sala com esse número neste prédio")
        if capacidade is not None and int(capacidade) <= 0:
            raise ValueError("A capacidade da sala deve ser maior que zero")

        try:
            return SalasRepository.create(data)
        except SQLAlchemyError as e:
            raise RuntimeError("Erro ao criar sala no banco de dados") from e

    @staticmethod
    def update(id, data):
        """Atualiza uma sala existente."""
        try:
            sala_existente = SalasRepository.get_by_id(id)
            if not sala_existente:
                raise ValueError("Sala não encontrada.")

            novo_numero = data.get("NumeroSala")
            novo_predio = data.get("IdPredio")

            if novo_numero and novo_predio:
                if SalasRepository.exists(novo_numero, novo_predio, ignore_id=id):
                    raise ValueError("Já existe outra sala com esse número no prédio")

            return SalasRepository.update(id, data)
        except SQLAlchemyError as e:
            raise RuntimeError("Erro ao atualizar sala no banco de dados") from e

    @staticmethod
    def delete(id):
        """Remove uma sala pelo ID."""
        try:
            sala = SalasRepository.get_by_id(id)
            if not sala:
                raise ValueError("Sala não encontrada")
            return SalasRepository.delete(id)
        except SQLAlchemyError as e:
            raise RuntimeError("Erro ao deletar sala no banco de dados") from e
