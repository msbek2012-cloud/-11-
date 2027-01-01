import json
from pathlib import Path

FAYL = Path(__file__).parent / "rekordlar.json"


def rekordlarni_oqi():
    if not FAYL.exists():
        return []
    try:
        data = json.loads(FAYL.read_text(encoding="utf-8"))
        return data if isinstance(data, list) else []
    except (json.JSONDecodeError, OSError):
        return []


def rekord_saqla(ism, ball, urinish):
    rekordlar = rekordlarni_oqi()
    rekordlar.append({"ism": ism, "ball": ball, "urinish": urinish})
    rekordlar.sort(key=lambda x: (-x.get("ball", 0), x.get("urinish", 999)))
    FAYL.write_text(json.dumps(rekordlar, ensure_ascii=False, indent=2), encoding="utf-8")
