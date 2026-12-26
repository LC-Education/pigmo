#!/usr/bin/env python3
"""Builds the Pigmo website (support, privacy, legal notice in German and English) into _site.

usage: build.py [--preview]

Personal details never live in this repository. They come from environment variables (on GitHub:
Actions secrets) named like FIELDS below. A normal build stops when one is missing, so a page with
gaps can't go online. --preview marks the gaps in yellow instead.
"""
import datetime
import html
import os
import re
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).parent
OUT = HERE / "_site"

# name: what the preview shows (German, English)
FIELDS = {
    "STREET": ("Straße und Hausnummer", "Street and number"),
    "CITY": ("PLZ und Ort", "Postal code and city"),
    "PHONE": ("Telefonnummer", "Phone number"),
    "EMAIL": ("E-Mail-Adresse", "Email address"),
    "MAIL_PROVIDER": ("EU-Vertreterin von Proton, Anschrift", "Proton's EU representative, address"),
}
OPTIONAL = {"VAT_ID"}  # its paragraph disappears when empty

# The same page in both languages: (path, menu label, title, description)
PAGES = {
    "index": {
        "de": ("", "Hilfe", "Pigmo – Hilfe und Kontakt", "Hilfe zum Puzzlespiel Pigmo: Spielregeln, Kauf wiederherstellen und Kontakt."),
        "en": ("", "Support", "Pigmo – Help and contact", "Help for the puzzle game Pigmo: how to play, restoring your purchase and contact."),
    },
    "privacy": {
        "de": ("datenschutz/", "Datenschutz", "Datenschutzerklärung – Pigmo", "Welche Daten Pigmo und diese Website verarbeiten."),
        "en": ("privacy/", "Privacy", "Privacy policy – Pigmo", "What data Pigmo and this website process."),
    },
    "legal": {
        "de": ("impressum/", "Impressum", "Impressum – Pigmo", "Anbieterkennzeichnung für Pigmo."),
        "en": ("legal/", "Legal notice", "Legal notice – Pigmo", "Provider information for Pigmo."),
    },
}
NAMES = {"de": "Deutsch", "en": "English"}
# Date of the last change to the privacy policy. Change it together with the text.
POLICY_DATE = {"de": "26. Dezember 2026", "en": "December 26, 2026"}


def fill(template, values):
    return re.sub(r"\{\{(\w+)\}\}", lambda m: values[m[1]], template)


def personal(lang, preview):
    values, missing = {}, []
    for name, labels in FIELDS.items():
        value = os.environ.get(name, "").strip()
        if not value:
            missing.append(name)
        label = labels[lang == "en"]
        values[name] = html.escape(value) or f'<span class="missing">{label}</span>'
        values[name + "_LINK"] = html.escape(value.replace(" ", ""))
    if missing and not preview:
        sys.exit("Missing: " + ", ".join(missing))
    values["VAT_ID"] = html.escape(os.environ.get("VAT_ID", "").strip())
    return values


def main():
    preview = "--preview" in sys.argv[1:]
    shutil.rmtree(OUT, ignore_errors=True)
    OUT.mkdir()
    layout = (HERE / "layout.html").read_text(encoding="utf-8")
    mascot = (HERE / "content/mascot.svg").read_text(encoding="utf-8").strip()

    for lang, other in (("de", "en"), ("en", "de")):
        values = personal(lang, preview) | {"MASCOT": mascot, "POLICY_DATE": POLICY_DATE[lang]}
        for key, page in PAGES.items():
            path, _, title, description = page[lang]
            home = "../" if path else "./"
            root = "../" + ("../" if path else "")
            content = (HERE / "content" / lang / f"{key}.html").read_text(encoding="utf-8")
            if not values["VAT_ID"]:
                content = re.sub(r"<!-- VAT -->.*?<!-- /VAT -->\n?", "", content, flags=re.S)
            nav = "".join(
                f'<a href="{home}{p[lang][0]}"{" aria-current=page" if k == key else ""}>{p[lang][1]}</a>'
                for k, p in PAGES.items())
            out = OUT / lang / path / "index.html"
            out.parent.mkdir(parents=True, exist_ok=True)
            out.write_text(fill(layout, {
                "lang": lang, "title": title, "description": description, "root": root, "home": home,
                "other_lang": other, "other_name": NAMES[other], "other_url": f"{root}{other}/{page[other][0]}",
                "kind": "legal" if path else "support", "nav": nav, "year": str(datetime.date.today().year),
                "content": fill(content, values),
            }), encoding="utf-8")

    for name in ("style.css", "icon.png"):
        shutil.copy(HERE / name, OUT)
    shutil.copy(HERE / "start.html", OUT / "index.html")
    print(f"Built {OUT}" + (" (preview)" if preview else ""))


if __name__ == "__main__":
    main()
