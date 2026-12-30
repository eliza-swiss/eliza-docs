"""Die generierten Verzeichnisse und Metadaten für Vorschau und Release prüfen."""
import json
import re
import sys
from datetime import datetime
from pathlib import Path
from unicodedata import normalize
from urllib.parse import unquote
from urllib.robotparser import RobotFileParser
from xml.etree import ElementTree


def check(root, base):
    robots = RobotFileParser()
    robots.parse((root / "robots.txt").read_text(encoding="utf-8").splitlines())
    pages = {name: {} for name in ("docs", "whatsnew")}
    entries = {}
    for row in ElementTree.parse(root / "sitemap.xml").findall("{*}url"):
        url = row.findtext("{*}loc")
        if not url or not url.startswith(base) or url in entries:
            raise ValueError(f"Ungültige oder doppelte URL in der Sitemap {url}")
        date = row.findtext("{*}lastmod")
        entries[url] = date
        path = normalize("NFC", unquote(url[len(base):]))
        section = path.split("/")[0]
        if section in ("tags", "categories"):
            raise ValueError(f"Automatische Liste in der Sitemap {url}")
        if section in pages:
            pages[section][path] = url
        if section == "docs":
            if not date or not robots.can_fetch("OAI-SearchBot", url):
                raise ValueError(f"Fehlendes Änderungsdatum oder gesperrte Anleitung {url}")
            datetime.fromisoformat(date)

    for section, urls in pages.items():
        files = {normalize("NFC", p.parent.relative_to(root).as_posix()) + "/": p
                 for p in (root / section).rglob("index.html")}
        if not files or files.keys() != urls.keys():
            raise ValueError(f"Abweichung zur Sitemap bei {section} {files.keys() ^ urls.keys()}")
        if section != "docs":
            continue
        for path, file in files.items():
            html = file.read_text(encoding="utf-8")
            if "<article" not in html:
                continue
            match = re.search(r'<script type="?application/ld\+json"?>(.*?)</script>', html, re.S)
            data = json.loads(match.group(1)) if match else {}
            if (data.get("@type") != "TechArticle" or data.get("url") != urls[path]
                    or data.get("dateModified") != entries[urls[path]]):
                raise ValueError(f"Fehlerhafte Artikeldaten in {path}")

    llms = (root / "llms.txt").read_text(encoding="utf-8")
    links = set(re.findall(r'\]\(([^)]+)\)', llms))
    if not set(pages["docs"].values()) <= links <= entries.keys():
        raise ValueError("Fehlende oder ungültige Handbuch-Links in llms.txt")


if __name__ == "__main__":
    check(Path("public"), sys.argv[1])
