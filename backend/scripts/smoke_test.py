import json
from pathlib import Path
import sys
import threading
import time
import urllib.error
import urllib.request

import uvicorn

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from app.main import app


BASE_URL = "http://127.0.0.1:3010"


def request(method: str, path: str, body: dict | None = None, token: str | None = None) -> tuple[int, dict | None]:
    data = json.dumps(body).encode("utf-8") if body is not None else None
    headers = {"Content-Type": "application/json"}
    if token:
        headers["Authorization"] = f"Bearer {token}"

    req = urllib.request.Request(f"{BASE_URL}{path}", data=data, headers=headers, method=method)
    try:
        with urllib.request.urlopen(req, timeout=3) as response:
            raw = response.read().decode("utf-8")
            return response.status, json.loads(raw) if raw else None
    except urllib.error.HTTPError as exc:
        raw = exc.read().decode("utf-8")
        return exc.code, json.loads(raw) if raw else None


def wait_for_server() -> None:
    for _ in range(40):
        try:
            status, _ = request("GET", "/health")
            if status == 200:
                return
        except Exception:
            time.sleep(0.25)
    raise RuntimeError("El servidor de prueba no arrancó")


def main() -> None:
    config = uvicorn.Config(app, host="127.0.0.1", port=3010, log_level="error")
    server = uvicorn.Server(config)
    thread = threading.Thread(target=server.run, daemon=True)
    thread.start()

    try:
        wait_for_server()

        login_status, login_body = request(
            "POST",
            "/api/login",
            {"username": "admin", "password": "admin123"},
        )
        token = login_body["token"] if login_body else ""

        products_status, products = request("GET", "/productos", token=token)
        create_status, created = request(
            "POST",
            "/productos",
            {"nombre": "Producto smoke test", "precio": 12.5, "activo": True},
            token=token,
        )
        delete_status, _ = request("DELETE", f"/productos/{created['id']}", token=token)

        print(
            json.dumps(
                {
                    "login": login_status,
                    "jwt_valido": len(token.split(".")) == 3,
                    "productos": products_status,
                    "productos_iniciales": len(products or []),
                    "crear_producto": create_status,
                    "borrar_producto": delete_status,
                },
                ensure_ascii=False,
                indent=2,
            )
        )
    finally:
        server.should_exit = True
        thread.join(timeout=5)


if __name__ == "__main__":
    main()
