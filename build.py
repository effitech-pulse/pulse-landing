"""Независимая сборка самодостаточного лендинга «Пульс скважины»."""
from __future__ import annotations

import base64
import html
import json
import logging
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def render() -> str:
    """Встроить знак, прототип и форму связи без внешних зависимостей."""
    template = (ROOT / "template.html").read_text(encoding="utf-8")
    logo = base64.b64encode((ROOT / "assets/pulse-symbol.svg").read_bytes()).decode("ascii")
    fund = base64.b64encode((ROOT / "assets/innovation-fund.svg").read_bytes()).decode("ascii")
    platform = base64.b64encode((ROOT / "assets/university-entrepreneurship.svg").read_bytes()).decode("ascii")
    demo = (ROOT / "assets/app-demo.html").read_text(encoding="utf-8")
    signal = (ROOT / "assets/contact-signal.svg").read_text(encoding="utf-8")
    contact = json.loads((ROOT / "contact-config.json").read_text(encoding="utf-8"))
    email = str(contact.get("email", "")).strip()
    if email and not re.fullmatch(r"[^\s@<>]+@[^\s@<>]+\.[^\s@<>]+", email):
        raise ValueError("В contact-config.json нужен корректный адрес email")
    config = json.dumps({"email": email}, ensure_ascii=False).replace("<", "\\u003c")
    return (template.replace("__PULSE_LOGO__", "data:image/svg+xml;base64," + logo)
            .replace("__INNOVATION_FUND__", "data:image/svg+xml;base64," + fund)
            .replace("__UNIVERSITY_PLATFORM__", "data:image/svg+xml;base64," + platform)
            .replace("__APP_DEMO__", html.escape(demo, quote=True))
            .replace("__CONTACT_SIGNAL__", signal)
            .replace("__CONTACT_CONFIG__", config))


def main() -> None:
    """Собрать статическую страницу в dist/index.html."""
    out = ROOT / "dist/index.html"
    out.parent.mkdir(exist_ok=True)
    out.write_text(render(), encoding="utf-8")
    logging.info("Лендинг собран: %s", out)


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    main()
