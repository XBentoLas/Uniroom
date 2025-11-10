from app import db
from app.models.salas_model import Sala
from sqlalchemy.exc import SQLAlchemyError

class SalasRepository:
    @staticmethod
    def get_all():
        return Sala.query.all()
    
    @staticmethod
    def get_by_id(id_sala):
        return Sala.query.get(id_sala)
    
    @staticmethod
    def create(data):
        try:
            nova_sala = Sala(**data)
            db.session.add(nova_sala)
            db.session.commit()
            return nova_sala
        except SQLAlchemyError as e:
            db.session.rollback()
            raise RuntimeError("Erro ao criar sala no banco de dados") from e
    @staticmethod
    def exists(numero_sala, id_predio, ignore_id=None):
        query = Sala.query.filter_by(NumeroSala=numero_sala, IdPredio=id_predio)
        if ignore_id:
            query = query.filter(Sala.IdSala != ignore_id)
        return db.session.query(query.exists()).scalar()

    @staticmethod
    def update(id_sala, data):
        try:
            sala = Sala.query.get(id_sala)
            if not sala:
                return None
            for key, value in data.items():
                if hasattr(sala, key):
                    setattr(sala, key, value)
            db.session.commit()
            return sala
        except SQLAlchemyError as e:
            db.session.rollback()
            raise RuntimeError(f"Erro ao atualizar sala {id_sala}") from e
        
    @staticmethod
    def delete(id_sala):
        try:
            sala = Sala.query.get(id_sala)
            if not sala:
                return False
            db.session.delete(sala)
            db.session.commit()
            return True
        except SQLAlchemyError as e:
            db.session.rollback()
            raise RuntimeError(f"Erro ao deletar sala {id_sala}") from e