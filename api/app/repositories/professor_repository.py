from app import db
from app.models.professor_model import Professor
from sqlalchemy.exc import SQLAlchemyError

class ProfessorRepository:
    @staticmethod
    def get_all():
        return Professor.query.all()
    
    @staticmethod
    def get_by_id(Idprofessor):
        return Professor.query.get(Idprofessor)
    
    @staticmethod
    def create(data):
        try:
            novo_professor = Professor(**data)
            db.session.add(novo_professor)
            db.session.commit()
            return novo_professor
        except SQLAlchemyError as e:
            db.session.rollback()
            raise RuntimeError("Erro ao criar professor no banco de dados") from e
    
    @staticmethod
    def exists(nome, email, ignore_id=None):
        query = Professor.query.filter_by(Nome=nome, Email=email)
        if ignore_id:
            query = query.filter(Professor.Idprofessor != ignore_id)
        return db.session.query(query.exists()).scalar()

    @staticmethod
    def update(Idprofessor, data):
        try:
            professor = Professor.query.get(Idprofessor)
            if not professor:
                return None
            for key, value in data.items():
                if hasattr(professor, key):
                    setattr(professor, key, value)
            db.session.commit()
            return professor
        except SQLAlchemyError as e:
            db.session.rollback()
            raise RuntimeError(f"Erro ao atualizar professor {Idprofessor}") from e
        
    @staticmethod
    def delete(Idprofessor):
        try:
            professor = Professor.query.get(Idprofessor)
            if not professor:
                return False
            db.session.delete(professor)
            db.session.commit()
            return True
        except SQLAlchemyError as e:
            db.session.rollback()
            raise RuntimeError(f"Erro ao deletar professor {Idprofessor}") from e
