from fastapi.testclient import TestClient
from sqlalchemy.orm import Session

from src.database.models import ReservaDB


def test_crear_reserva_valida_guarda_en_bd(client_con_bd: TestClient, db_session: Session):
    payload = {
        "cliente_email": "test@correo.com",
        "zona": "VIP",
        "cantidad": 2,
    }

    response = client_con_bd.post("/reservas/concierto-2026", json=payload)

    assert response.status_code == 201

    reserva_en_bd = db_session.query(ReservaDB).filter(
        ReservaDB.evento_id == "concierto-2026"
    ).first()
    assert reserva_en_bd is not None
    assert reserva_en_bd.cliente_email == "test@correo.com"
