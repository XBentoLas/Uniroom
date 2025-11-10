from app import db

class Professor(db.model):
    __tablename__ = 'professor'
    
    Idprofessor = db.column(db.Integer, primary_key=True, autoincrement=True)
    Nome = db.column(db.String(100), nullable=False)
    Email = db.column(db.String(100), nullable=False)
    Telefone = db.column(db.String(20), nullable=False)
    
    def to_dict(self):
        return {
            "id": self.Idprofessor,
            "nome": self.Nome,
            "email": self.Email,
            "telefone": self.Telefone,
        }