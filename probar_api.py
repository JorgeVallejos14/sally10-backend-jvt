import json
import urllib.error
import urllib.request

BASE = "http://127.0.0.1:8000"


def llamar(metodo, ruta, cuerpo=None):
    datos = json.dumps(cuerpo).encode() if cuerpo is not None else None
    peticion = urllib.request.Request(
        BASE + ruta, data=datos, method=metodo,
        headers={"Content-Type": "application/json"},
    )
    try:
        with urllib.request.urlopen(peticion) as resp:
            codigo, texto = resp.status, resp.read().decode()
    except urllib.error.HTTPError as error:
        codigo, texto = error.code, error.read().decode()
    try:
        texto = json.dumps(json.loads(texto), ensure_ascii=False)
    except ValueError:
        texto = texto[:80]
    return codigo, texto


def probar(numero, titulo, metodo, ruta, cuerpo, esperado):
    codigo, texto = llamar(metodo, ruta, cuerpo)
    estado = "OK " if codigo == esperado else "MAL"
    print(f"[{estado}] {numero}. {titulo}: esperado {esperado}, obtuve {codigo}")
    print(f"       {texto[:200]}")


print("--- Parte A: talleres ---")
probar("A1", "GET talleres", "GET", "/api/talleres/", None, 200)
probar("A2", "POST taller valido", "POST", "/api/talleres/",
       {"nombre": "Camuflaje", "instructor": "Antoine", "lugar": "Bosque",
        "valor": 0, "cupos": 50}, 201)
probar("A3", "POST con cupos 0", "POST", "/api/talleres/",
       {"nombre": "A", "instructor": "B", "lugar": "C", "valor": 1000, "cupos": 0}, 400)
probar("A4", "POST sin datos", "POST", "/api/talleres/", {"lugar": "B"}, 400)
probar("A5", "POST con valor negativo", "POST", "/api/talleres/",
       {"nombre": "A", "instructor": "B", "lugar": "C", "valor": -5, "cupos": 3}, 400)
probar("A6", "PUT talleres", "PUT", "/api/talleres/", {}, 405)
probar("A7", "DELETE talleres", "DELETE", "/api/talleres/", None, 405)
probar("A8", "DELETE talleres/1/", "DELETE", "/api/talleres/1/", None, 404)

print("--- Parte B: reservas (solo despues del Paso 11) ---")
probar("B1", "POST reserva valida", "POST", "/api/reservas/",
       {"taller": 1, "nombre": "Ana Rojas", "correo": "ana@correo.cl", "cantidad": 2}, 201)
probar("B2", "POST sin cantidad", "POST", "/api/reservas/",
       {"taller": 1, "nombre": "Beto", "correo": "beto@correo.cl"}, 201)
probar("B3", "POST correo invalido", "POST", "/api/reservas/",
       {"taller": 1, "nombre": "Ana", "correo": "no-es-correo", "cantidad": 2}, 400)
probar("B4", "POST cantidad 9", "POST", "/api/reservas/",
       {"taller": 1, "nombre": "Ana", "correo": "ana@correo.cl", "cantidad": 9}, 400)
probar("B5", "POST mas cupos de los que quedan", "POST", "/api/reservas/",
       {"taller": 2, "nombre": "Ana", "correo": "ana@correo.cl", "cantidad": 4}, 400)
probar("B6", "POST a taller inactivo", "POST", "/api/reservas/",
       {"taller": 4, "nombre": "Ana", "correo": "ana@correo.cl", "cantidad": 1}, 400)
probar("B7", "GET reservas", "GET", "/api/reservas/", None, 200)
probar("B8", "GET talleres (bajan los cupos)", "GET", "/api/talleres/", None, 200)
probar("B9", "PATCH reservas", "PATCH", "/api/reservas/", {}, 405)
probar("B10", "DELETE reservas", "DELETE", "/api/reservas/", None, 405)