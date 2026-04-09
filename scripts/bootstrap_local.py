from __future__ import annotations

import json
import urllib.request


def main() -> None:
    login_request = urllib.request.Request(
        "http://localhost:8000/api/auth/login",
        data=json.dumps({"email": "dono@local", "senha": "dono123"}).encode("utf-8"),
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    with urllib.request.urlopen(login_request) as response:
        payload = json.loads(response.read().decode("utf-8"))
        token = payload["access_token"]

    tipos_request = urllib.request.Request(
        "http://localhost:8000/api/tipos-lancamento",
        headers={"Authorization": f"Bearer {token}"},
        method="GET",
    )
    with urllib.request.urlopen(tipos_request) as response:
        tipos = json.loads(response.read().decode("utf-8"))

    print(
        json.dumps(
            {
                "status": "ok",
                "tipos_seed": [item["id"] for item in tipos],
                "usuario_seed": payload["user"]["email"],
            }
        )
    )


if __name__ == "__main__":
    main()
