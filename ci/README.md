# Vorschau und Veröffentlichung des Handbuchs

## Interne Vorschau im Browser

Mit aktiviertem Tailscale und entsprechender Netzfreigabe die Umgebung `review-<PR-Nummer>` oder den Link in der Zusammenfassung des Vorschaujobs öffnen. Der Import läuft nach einem erfolgreichen Build für offene Pull Requests aus diesem Repository. Nach einem neuen Push bis zum nächsten Import warten. Nach dem Schliessen oder Mergen entfernt der Dienst die Vorschau.

Der Betrieb kann für den anklickbaren Link die Repository-Variable `WEB01_PREVIEW_HOST` auf den vollständigen MagicDNS-Namen setzen. Damit wird der Hostname im öffentlichen Workflow sichtbar. Der Netzwerkzugang bleibt auf das Tailnet beschränkt. Ohne diese Variable entfällt der Link-Job. Die interne URL ergibt sich aus HTTPS, dem MagicDNS-Namen und dem Port 30000 plus PR-Nummer. Das öffentliche Repository und die GitHub-Artefakte behalten ihre eigenen Leserechte.

## Lokale ZIP-Vorschau

Bei Pull Requests erzeugt GitHub Actions ein Vorschaupaket ohne Produktionszugang. Im Workflow-Lauf das Artefakt `handbuch-<Commit>` herunterladen, entpacken und im Ordner mit der Datei `index.html` starten.

```sh
python3 -m http.server 18082 --bind 127.0.0.1
```

[Lokale Vorschau öffnen](http://127.0.0.1:18082/). Nur vertrauenswürdige Vorschauen in einem eigenen Browserprofil öffnen. Absolute Links können externe Ziele aufrufen. Für einen eigenen Build in einem frischen Checkout mit Hugo Extended 0.147.0 `bash ci/build.sh vorschau` ausführen und anschliessend im Verzeichnis `public` den Server starten.

## Veröffentlichung

Ein Sync oder Push auf `main` baut und prüft das Handbuch. Die Veröffentlichung wird separat über **Actions → Handbuch für Exoscale → Run workflow** auf `main` mit der aktivierten Option zum Veröffentlichen gestartet. Nach Kontrolle des Commits die Umgebung freigeben. Der Upload verwendet das geprüfte Artefakt desselben Laufs. Bei einem Fehler nach dem Linkwechsel den Live-Stand prüfen.

## Sitemap und Suchdienste

Der Build braucht Python 3.10 oder neuer und die vollständige Git-Historie. Vor einem direkten Aufruf von `hugo server` einmal `python3 ci/handbuch_daten.py` ausführen. Nach einem Sync wiederholen. Für Handbuchseiten ohne explizites `lastmod` gilt die letzte Änderung der jeweiligen Datei im Handbuch-Repository. Das Datum beschreibt bei synchronisierten Artikeln den Sync der Änderung. Der Build prüft Sitemap, Änderungsdaten, Artikeldaten und die Links in `llms.txt`.

Passende Anleitungen stehen in `data/querverweise.yaml`. Quelle und Ziel sind Hugo-Seitenpfade ohne Dateiendung. Die synchronisierten Markdown-Dateien bleiben unverändert.

Vor dem ersten Wechsel auf die kleinere Sitemap die Überwachung auf den Wegfall der Tag- und Kategorienlisten vorbereiten. Nach der Veröffentlichung die [öffentliche Sitemap](https://docs.eliza.swiss/sitemap.xml) prüfen und einmalig mit einem Inhaberkonto in der [Google Search Console](https://search.google.com/search-console/sitemaps?resource_id=sc-domain%3Aeliza.swiss) erneut einreichen. Beim nächsten Abruf den Lesestatus und die Zahl der erkannten Seiten prüfen.

## Einrichtung durch den Betrieb

- Für die GitHub-Umgebung `production` ausschliesslich den Branch `main` zulassen und eine Freigabe einrichten. Den Branch gegen unkontrollierte Änderungen schützen.
- Eine kurzlebige [Tailscale-Anmeldung über OIDC](https://github.com/tailscale/github-action) nur für dieses Repository und das Subject `repo:eliza-swiss/eliza-docs:environment:production` einrichten. Der Tag `tag:docs-deploy` benötigt ausschliesslich TCP 22 zum Zielserver. Die Umgebungsvariablen `TS_CLIENT_ID` und `TS_AUDIENCE` müssen zur föderierten Identität passen.
- Als **Umgebungsgeheimnisse** `WEB01_IP` (Tailnet-IPv4), `WEB01_HOST_KEY` (verifizierter öffentlicher SSH-Hostschlüssel mit Typ ohne Kommentar) und `WEB01_PRIVATE_KEY` (eigenes Schlüsselpaar für das Handbuch, nur privater Teil) setzen. Der zugehörige öffentliche Schlüssel gehört ausschliesslich zum eingeschränkten Upload-Konto für das Handbuch.
- Vor der ersten Freigabe den Empfänger mit Ansible einrichten. GitHub Pages wird durch diesen Workflow nicht mehr aktualisiert. Die Veröffentlichung ändert weder DNS noch die Website der Hauptdomain.
