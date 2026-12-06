from django.contrib.auth.models import User
from rest_framework.test import APITestCase
from .models import Taller, Reserva

# Create your tests here.
class ApiTests(APITestCase):
    def setUp(self):
        self.taller = Taller.objects.create(
            nombre="Estrategia", instructor="Sally", lugar="Sala 1",
            valor=1000, cupos=3,
        )
        self.ana = User.objects.create_user("ana", password="Inacap.2026")
        self.beto = User.objects.create_user("beto", password="Inacap.2026")

    def autenticar(self, usuario):
        token = self.client.post(
            "/api/token/", {"username": usuario, "password": "Inacap.2026"}
        ).data["access"]
        self.client.credentials(HTTP_AUTHORIZATION=f"Bearer {token}")

    def test_talleres_son_publicos(self):
        r = self.client.get("/api/talleres/")
        self.assertEqual(r.status_code, 200)

    def test_reservas_piden_token(self):
        r = self.client.get("/api/reservas/")
        self.assertEqual(r.status_code, 401)

    def test_reserva_queda_a_nombre_del_token(self):
        self.autenticar("ana")
        r = self.client.post("/api/reservas/", {"taller": self.taller.pk})
        self.assertEqual(r.status_code, 201)
        self.assertEqual(r.data["usuario"], "ana")

    def test_no_ve_reservas_ajenas(self):
        Reserva.objects.create(usuario=self.beto, taller=self.taller)
        self.autenticar("ana")
        r = self.client.get("/api/reservas/")
        self.assertEqual(len(r.data), 0)