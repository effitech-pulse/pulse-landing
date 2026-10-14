"""Независимая сборка лендинга из шаблона и подготовленных демоданных."""
from __future__ import annotations
import base64
import json
import logging
from pathlib import Path
ROOT = Path(__file__).resolve().parent

def main() -> None:
    demo = json.loads((ROOT / "assets/demo.json").read_text(encoding="utf-8"))
    html = (ROOT / "template.html").read_text(encoding="utf-8")
    for token, filename in {"__DASHBOARD__": "dashboard", "__MLRISK__": "ml_risk", "__UPLOAD__": "upload_check", "__WELLCARD__": "well_card"}.items():
        data = base64.b64encode((ROOT / "assets" / (filename + ".png")).read_bytes()).decode()
        html = html.replace(token, "data:image/png;base64," + data)
    html = html.replace("__WELLS_JSON__", json.dumps(demo["wells"], separators=(",", ":")))
    html = html.replace("__CURVE_JSON__", json.dumps(demo["curve"], separators=(",", ":")))
    out = ROOT / "dist/index.html"
    out.parent.mkdir(exist_ok=True)
    out.write_text(html, encoding="utf-8")
    logging.info("Лендинг собран: %s", out)

if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    main()
