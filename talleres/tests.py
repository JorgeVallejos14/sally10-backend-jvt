from rest_framework.test import APITestCase
from .models import Taller

# Create your tests here.
class ApiTests(APITestCase):
    def setUp(self):
        self.taller = Taller.objects.create(
            nombre="Estrategia", instructor="Sally", lugar="Sala 1",
            valor=1000, cupos=3,
        )
        self.inactivo = Taller.objects.create(
            nombre="Cerrado", instructor="Rotor", lugar="Sala 2",
            valor=500, cupos=10, activo=False,
        )

    def test_lista_talleres_sin_inactivos(self):
        r = self.client.get("/api/talleres/")
        self.assertEqual(r.status_code, 200)
        nombres = [t["nombre"] for t in r.data]
        self.assertIn("Estrategia", nombres)
        self.assertNotIn("Cerrado", nombres)

    def test_crea_reserva(self):
        datos = {"taller": self.taller.pk, "nombre": "Ana",
                 "correo": "ana@correo.cl", "cantidad": 2}
        r = self.client.post("/api/reservas/", datos)
        self.assertEqual(r.status_code, 201)
        self.assertNotIn("correo", r.data)

    def test_rechaza_sin_cupos(self):
        datos = {"taller": self.taller.pk, "nombre": "Ana",
                 "correo": "ana@correo.cl", "cantidad": 4}
        r = self.client.post("/api/reservas/", datos)
        self.assertEqual(r.status_code, 400)

    def test_no_permite_eliminar(self):
        r = self.client.delete("/api/talleres/")
        self.assertEqual(r.status_code, 405)