#!/usr/bin/env python3
"""Validate ohqs-validator-studio bundled OHQS v1.6.0 snapshots, zero-storage/XSS invariants, and link hygiene."""
import json
import re
import sys
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parent.parent
HELD_STATES = {"UT", "NJ", "CT", "RI", "ID"}
EXCLUDED_OVERLAYS = {
    "in-greenwood__residential-roof-hvac-fence-deck-window-siding",
    "ky-paducah__residential-building-and-trade-permits",
    "vt-burlington__short-form-exterior-and-trade-permits",
    "dc-washington__permitting-process-plats-solar-and-interior",
}


def main() -> int:
    forms_path = ROOT / "site/forms.json"
    five_path = ROOT / "site/five-module-packs.v1.json"
    ov_path = ROOT / "site/city-overlays.v1.json"
    html_path = ROOT / "site/index.html"
    assert forms_path.is_file() and five_path.is_file() and ov_path.is_file() and html_path.is_file()

    forms_raw = forms_path.read_text(encoding="utf-8")
    five_raw = five_path.read_text(encoding="utf-8")
    ov_raw = ov_path.read_text(encoding="utf-8")
    html = html_path.read_text(encoding="utf-8")

    forms = json.loads(forms_raw)
    five = json.loads(five_raw)
    ov_doc = json.loads(ov_raw)
    overlays = ov_doc["overlays"]

    assert len(forms) == 47, f"Expected 47 OHQS forms, got {len(forms)}"
    assert five["total_packs"] == 45 and len(five["packs"]) == 45, f"Expected 45 5-module packs, got {len(five['packs'])}"
    assert ov_doc["total_overlays"] == 53 and len(overlays) == 53, f"Expected 53 overlays, got {len(overlays)}"

    states = {o["state"] for o in overlays}
    cities = {(o["city"], o["state"]) for o in overlays}
    assert len(states) == 32 and not (states & HELD_STATES), f"Unexpected states: {states}"
    assert len(cities) == 39, f"Expected 39 cities, got {len(cities)}"
    assert not ({o["overlay_id"] for o in overlays} & EXCLUDED_OVERLAYS), "Wave 9 in_audit overlay leaked"

    for o in overlays:
        assert o["license"] == "CC-BY-4.0"
        assert "not legal advice" in o["public_disclaimer"]
        assert "InstaBids does not check, verify, or require contractor licenses or insurance." in o["public_disclaimer"]
        for u in o["source_urls"]:
            p = urlparse(u)
            host = (p.hostname or "").lower()
            assert p.scheme == "https" and (
                host.endswith(".gov") or host.endswith(".fl.us") or host == "flrules.org"
            ), f"Non-official source URL: {u}"

    assert "localStorage" not in html and "sessionStorage" not in html and "document.cookie" not in html
    assert "innerHTML" not in html, "index.html must not use innerHTML"
    assert "ohqs-validate-action@v1" in html
    assert "yes_no" in html and "measurement" in html
    assert "https://instabids.ai/us/scope-checklists" in html
    assert "https://instabids.ai/us/scope-checklists/coverage" in html

    for m in re.finditer(r"<a\b[^>]*href=[\"']https://instabids\.ai[^\"']*[\"'][^>]*>", html, flags=re.I):
        tag = m.group(0)
        assert 'rel="nofollow noopener noreferrer"' in tag, f"Missing rel=nofollow noopener noreferrer on: {tag}"

    for label, text in [
        ("forms.json", forms_raw),
        ("five-module-packs.v1.json", five_raw),
        ("city-overlays.v1.json", ov_raw),
        ("index.html", html),
    ]:
        assert not re.findall(r"\$\d[\d,\.]*", text), f"Dollar figure found in {label}"
        assert "cornell" not in text.lower(), f"Cornell found in {label}"

    scrubbed = html.replace("InstaBids does not check, verify, or require contractor licenses or insurance.", "")
    assert not re.search(
        r"\b(verified|approved|vetted|screened|licensed|guaranteed|backed by|pilot)\b",
        scrubbed,
        flags=re.I,
    ), "Prohibited lexical word in index.html"

    print(
        f"VALIDATOR_STUDIO_OK forms={len(forms)} five_module_packs={len(five['packs'])} "
        f"overlays={len(overlays)} states={len(states)} cities={len(cities)}"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
