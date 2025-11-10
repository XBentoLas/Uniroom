from app import db 

class Sala(db.Model):
    __tablename__ = 'salas' 
    
    IdSala = db.Column(db.Integer, primary_key=True, autoincrement=True)
    IdPredio = db.Column(db.Integer, db.ForeignKey('predio.IdPredio', ondelete='RESTRICT', onupdate='CASCADE'), nullable=False)
    NumeroSala = db.Column(db.String(10), nullable=False)
    Capacidade = db.Column(db.Integer, nullable=False)
    TipoSala = db.Column(db.String(50))
    
    predio = db.relationship('Predio', back_populates='salas')

    def to_dict(self):
        """ Retorna um dicionário para facilitar a serialização para JSON """
        return {
            "id": self.IdSala,
            "predio": self.IdPredio,
            "numero": self.NumeroSala,
            "capacidade": self.Capacidade,
            "tipo": self.TipoSala
        }