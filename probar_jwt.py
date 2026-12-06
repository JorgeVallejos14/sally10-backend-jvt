import json
import urllib.error
import urllib.request

BASE = "http://127.0.0.1:8000"


def llamar(metodo, ruta, cuerpo=None, token=None):
    cabeceras = {"Content-Type": "application/json"}
    if token:
        cabeceras["Authorization"] = f"Bearer {token}"
    datos = json.dumps(cuerpo).encode() if cuerpo is not None else None
    peticion = urllib.request.Request(
        BASE + ruta, data=datos, method=metodo, headers=cabeceras
    )
    try:
        with urllib.request.urlopen(peticion) as resp:
            codigo, texto = resp.status, resp.read().decode()
    except urllib.error.HTTPError as error:
        codigo, texto = error.code, error.read().decode()
    try:
        cuerpo_json = json.loads(texto)
    except ValueError:
        cuerpo_json = texto[:80]
    return codigo, cuerpo_json


def revisar(titulo, resultado, esperado):
    codigo, cuerpo = resultado
    estado = "OK " if codigo == esperado else "MAL"
    resumen = json.dumps(cuerpo, ensure_ascii=False)
    print(f"[{estado}] {titulo}: esperado {esperado}, obtuve {codigo}")
    print(f"       {resumen[:170]}")
    return cuerpo


def pedir_token(usuario, clave="Inacap.2026"):
    return llamar("POST", "/api/token/", {"username": usuario, "password": clave})


print("--- Paso 6: pedir tokens ---")
ana = revisar("Token de ana", pedir_token("ana"), 200)
beto = revisar("Token de beto", pedir_token("beto"), 200)
revisar("Token con clave incorrecta", pedir_token("ana", "mala"), 401)
token_ana, token_beto = ana["access"], beto["access"]

print("--- Paso 7: usar el token ---")
nuevo = {"nombre": "Charla de supervivencia", "instructor": "Nicole",
         "lugar": "Aula 303", "valor": 0, "cupos": 40}
revisar("1. GET talleres sin token", llamar("GET", "/api/talleres/"), 200)
revisar("2. POST taller sin token", llamar("POST", "/api/talleres/", nuevo), 401)
revisar("3. POST taller con token de ana",
        llamar("POST", "/api/talleres/", nuevo, token_ana), 201)
revisar("4. GET reservas sin token", llamar("GET", "/api/reservas/"), 401)
revisar("5. GET con token inventado",
        llamar("GET", "/api/reservas/", token="abc.def.ghi"), 401)
r6 = revisar("6. POST reserva con token de ana",
             llamar("POST", "/api/reservas/", {"taller": 1, "cantidad": 2}, token_ana), 201)
r7 = revisar("7. POST enviando otro dueno",
             llamar("POST", "/api/reservas/",
                    {"taller": 1, "cantidad": 1, "usuario": "beto"}, token_ana), 201)
revisar("8. POST con cantidad 9",
        llamar("POST", "/api/reservas/", {"taller": 1, "cantidad": 9}, token_ana), 400)
lista_ana = revisar("9. GET reservas con token de ana",
                    llamar("GET", "/api/reservas/", token=token_ana), 200)
lista_beto = revisar("10. GET reservas con token de beto",
                     llamar("GET", "/api/reservas/", token=token_beto), 200)
revisar("11. DELETE reservas con token de ana",
        llamar("DELETE", "/api/reservas/", token=token_ana), 405)

print("--- Resumen ---")
print("Dueno de la reserva 6:", r6["usuario"], "| de la 7:", r7["usuario"])
print("Reservas que ve ana:", len(lista_ana), "| todas suyas:",
      all(r["usuario"] == "ana" for r in lista_ana))
print("Reservas que ve beto:", len(lista_beto))

print("--- Paso 8: renovar ---")
revisar("Refresh", llamar("POST", "/api/token/refresh/", {"refresh": ana["refresh"]}), 200)
revisar("Enviar el access al refresh",
        llamar("POST", "/api/token/refresh/", {"refresh": ana["access"]}), 401)