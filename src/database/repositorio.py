from sqlalchemy.orm import Session
from src.database.models import ReservaDB

PRECIOS_ZONA = {
    "VIP": 150000,
    "General": 50000,
}


class ReservasRepositorio:
    def __init__(self, db: Session):
        self.db = db

    def guardar_reserva(self, evento_id: str, cliente_email: str, zona: str, cantidad: int) -> ReservaDB:
        reserva = ReservaDB(
            evento_id=evento_id,
            cliente_email=cliente_email,
            zona=zona,
            cantidad=cantidad,
        )
        self.db.add(reserva)
        self.db.commit()
        self.db.refresh(reserva)
        return reserva

    def calcular_total_evento(self, evento_id: str) -> int:
        reservas = self.db.query(ReservaDB).filter(ReservaDB.evento_id == evento_id).all()
        return sum(r.cantidad * PRECIOS_ZONA[r.zona] for r in reservas)
