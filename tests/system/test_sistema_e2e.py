import httpx

BASE_URL = "http://localhost:8001"


def test_flujo_reserva_y_resumen_financiero():
    payload = {
        "cliente_email": "sistema@correo.com",
        "zona": "General",
        "cantidad": 3,
    }

    respuesta_post = httpx.post(f"{BASE_URL}/reservas/sistema-evento-xyz", json=payload)
    assert respuesta_post.status_code == 201

    respuesta_get = httpx.get(f"{BASE_URL}/reservas/sistema-evento-xyz/resumen")
    assert respuesta_get.status_code == 200

    datos = respuesta_get.json()
    assert datos["total_recaudado"] == 150000
