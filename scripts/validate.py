#!/usr/bin/env python3
"""Valida le schede in content/works/*.json."""
import json
import re
import sys
from datetime import date
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parent.parent
REQUIRED = ["id", "title", "authors", "type", "themes", "published", "added", "source_url",
            "description_it", "description_en", "why_it", "why_en", "evidence_it", "evidence_en"]
THEMES = {"migrazione-legacy", "software-factory", "ingegneria-ai"}
TYPES = {"paper", "ricerca", "caso-aziendale", "post-tecnico", "studio-indipendente", "libro"}


def main():
    errors = []
    seen_ids, seen_urls, seen_titles = set(), set(), set()
    files = [p for p in sorted((ROOT / "content" / "works").glob("*.json")) if not p.name.startswith("_")]
    for path in files:
        try:
            work = json.loads(path.read_text(encoding="utf-8"))
        except Exception as exc:
            errors.append(f"{path.name}: JSON non valido: {exc}")
            continue
        for field in REQUIRED:
            if not work.get(field):
                errors.append(f"{path.name}: campo obbligatorio mancante: {field}")
        if work.get("id") in seen_ids:
            errors.append(f"{path.name}: id duplicato")
        seen_ids.add(work.get("id"))
        url = work.get("source_url", "")
        if url in seen_urls:
            errors.append(f"{path.name}: URL duplicato")
        seen_urls.add(url)
        parsed = urlparse(url)
        if parsed.scheme not in {"http", "https"} or not parsed.netloc:
            errors.append(f"{path.name}: source_url non valido")
        title_key = re.sub(r"\W+", " ", work.get("title", "").lower()).strip()
        if title_key in seen_titles:
            errors.append(f"{path.name}: titolo duplicato")
        seen_titles.add(title_key)
        if not set(work.get("themes", [])) <= THEMES:
            errors.append(f"{path.name}: tema non ammesso")
        if work.get("type") not in TYPES:
            errors.append(f"{path.name}: tipo non ammesso")
        published = str(work.get("published", ""))
        try:
            pub_date = date.fromisoformat(published) if len(published) > 4 else date(int(published[:4]), 1, 1)
            added_raw = str(work.get("added", ""))
            added = date.fromisoformat(added_raw[:10]) if added_raw else date.today()
            earliest = date(added.year - 2, 1, 1)
            # Le schede non vengono mai rimosse per età: la finestra di 2 anni
            # vale al momento del caricamento, rispetto alla data added.
            if pub_date < earliest or pub_date > added:
                errors.append(f"{path.name}: published fuori dagli ultimi 2 anni al caricamento ({earliest} - {added})")
        except Exception:
            errors.append(f"{path.name}: published non valido, usare YYYY o YYYY-MM-DD")
        for field in ("description_it", "why_it"):
            if "—" in str(work.get(field, "")):
                errors.append(f"{path.name}: em dash in {field}")
        for field in ("title", "authors", "description_it", "description_en", "why_it",
                      "why_en", "evidence_it", "evidence_en", "limits_it", "limits_en"):
            text = str(work.get(field, "")).lower()
            if "http://" in text or "https://" in text or "www." in text:
                errors.append(f"{path.name}: URL scritto per esteso in {field}")
    if errors:
        print("\n".join(errors))
        return 1
    print(f"Valide {len(files)} schede.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
