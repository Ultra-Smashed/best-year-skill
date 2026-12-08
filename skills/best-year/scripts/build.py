#!/usr/bin/env python3
"""Baut die Best-Year-App (Ziele-Journal): prüft plan.json und schreibt eine einzelne HTML-Datei.

    python3 build.py plan.json best-year.html [--demo] [--no-fonts]

--demo     füllt die App mit Beispiel-Verlauf (nur für Vorschauen/Screenshots)
--no-fonts lässt die eingebetteten Schriften weg (Datei ~140 KB kleiner)
"""
import base64
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ASSETS = HERE.parent / "assets"

FONTS = [
    ("Caveat", 500, "normal", "caveat-latin-500-normal.woff2"),
    ("Caveat", 700, "normal", "caveat-latin-700-normal.woff2"),
    ("Inter", 400, "normal", "inter-latin-400-normal.woff2"),
    ("Inter", 500, "normal", "inter-latin-500-normal.woff2"),
    ("Inter", 600, "normal", "inter-latin-600-normal.woff2"),
    ("Inter", 700, "normal", "inter-latin-700-normal.woff2"),
]

ID_RE = re.compile(r"^[A-Za-z0-9_-]{1,40}$")


def fail(msg):
    print("FEHLER: " + msg, file=sys.stderr)
    sys.exit(1)


def check(plan):
    warn = []
    if not isinstance(plan, dict):
        fail("plan.json muss ein Objekt sein")
    goals = plan.get("goals")
    if not isinstance(goals, list) or not goals:
        fail("goals fehlt oder ist leer")
    if len(goals) > 6:
        warn.append(f"{len(goals)} Ziele – mehr als 5 werden selten durchgehalten")
    ids = set()
    n_habits = 0
    for i, g in enumerate(goals):
        where = f"goals[{i}]"
        for key in ("id", "title"):
            if not g.get(key):
                fail(f"{where}.{key} fehlt")
        if not ID_RE.match(str(g["id"])):
            fail(f"{where}.id nur Buchstaben, Ziffern, - und _")
        if g["id"] in ids:
            fail(f"id doppelt: {g['id']}")
        ids.add(g["id"])
        m = g.get("metric")
        if m is not None:
            for key in ("start", "target"):
                if not isinstance(m.get(key), (int, float)):
                    fail(f"{where}.metric.{key} muss eine Zahl sein")
        ms = g.get("milestones", [])
        if len(ms) > 4:
            fail(f"{where}.milestones: höchstens 4 (Q1–Q4)")
        for j, x in enumerate(ms):
            if not x.get("text"):
                fail(f"{where}.milestones[{j}].text fehlt")
            if x.get("q") not in (None, 1, 2, 3, 4):
                fail(f"{where}.milestones[{j}].q muss 1–4 sein")
        habits = g.get("habits") or []
        if not habits:
            fail(f"{where}.habits leer – jedes Ziel braucht mindestens eine wöchentliche Gewohnheit")
        for j, hb in enumerate(habits):
            if not hb.get("id") or not hb.get("text"):
                fail(f"{where}.habits[{j}] braucht id und text")
            if not ID_RE.match(str(hb["id"])):
                fail(f"{where}.habits[{j}].id nur Buchstaben, Ziffern, - und _")
            if hb["id"] in ids:
                fail(f"id doppelt: {hb['id']}")
            ids.add(hb["id"])
            days = hb.get("days", [1, 2, 3, 4, 5, 6, 7])
            if not isinstance(days, list) or not days or any(d not in range(1, 8) for d in days):
                fail(f"{where}.habits[{j}].days: Liste aus 1 (Mo) bis 7 (So)")
            n_habits += len(days)
        for j, x in enumerate(g.get("ifthen", [])):
            if not x.get("wenn") or not x.get("dann"):
                fail(f"{where}.ifthen[{j}] braucht wenn und dann")
    if n_habits > 35:
        warn.append(f"{n_habits} Aufgaben pro Woche – das ist viel, lieber weniger und dafür durchziehen")
    st = plan.get("stake")
    if st:
        if not isinstance(st.get("amount"), (int, float)) or st["amount"] < 0:
            fail("stake.amount muss eine Zahl ≥ 0 sein")
        th = st.get("threshold", 80)
        if not isinstance(th, (int, float)) or not 1 <= th <= 100:
            fail("stake.threshold muss 1–100 sein")
    ton = (plan.get("coach") or {}).get("ton", "direkt")
    if ton not in ("freundlich", "direkt", "brutal"):
        fail("coach.ton: freundlich, direkt oder brutal")
    return warn, n_habits


def font_css():
    out = []
    for fam, weight, style, fn in FONTS:
        p = ASSETS / "fonts" / fn
        if not p.exists():
            continue
        b64 = base64.b64encode(p.read_bytes()).decode()
        out.append(
            f'@font-face{{font-family:"{fam}";font-style:{style};font-weight:{weight};font-display:swap;'
            f'src:url(data:font/woff2;base64,{b64}) format("woff2")}}'
        )
    return "\n".join(out)


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    flags = {a for a in sys.argv[1:] if a.startswith("--")}
    if len(args) != 2:
        print(__doc__)
        sys.exit(2)
    plan = json.loads(Path(args[0]).read_text(encoding="utf-8"))
    warn, n = check(plan)
    if "--demo" in flags:
        plan["demo"] = True
        plan.setdefault("id", "demo")
    plan.setdefault("id", re.sub(r"[^a-z0-9]+", "-", (str(plan.get("name", "")) + "-" + str(plan.get("year", ""))).lower()).strip("-") or "standard")

    html = (ASSETS / "app.html").read_text(encoding="utf-8")
    data = json.dumps(plan, ensure_ascii=False).replace("<", "\\u003c")
    title = plan.get("title") or f"Ziele {plan.get('year', '')}".strip()
    title = title.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    html = html.replace("__PLAN__", data).replace("__TITLE__", title)
    html = html.replace("/*__FONTS__*/", "" if "--no-fonts" in flags else font_css())
    Path(args[1]).write_text(html, encoding="utf-8")
    print(f"OK: {args[1]} · {len(plan['goals'])} Ziele · {n} Aufgaben pro Woche · {len(html)//1024} KB")
    for w in warn:
        print("Hinweis: " + w)


if __name__ == "__main__":
    main()
