---
title: "Meldungen verwalten"
description: ""
weight: "2"
tags:
  - "meldungen"
  - "bearbeiten"
  - "status"
  - "workflow"
  - "kommentare"
  - "bewertung"
  - "verlauf"
---


# Meldungen verwalten

In diesem Kapitel lernst du alle Funktionen rund um die Verwaltung von Meldungen kennen. Du erfährst, wie du Meldungen erstellst, bearbeitest, kommentierst und durch den Workflow führst.

## Meldung erstellen

### Standard-Erfassung (angemeldete Benutzende)

**Schritt 1: Zum Meldekreis navigieren**

1. Öffne das Meldungen-Dashboard
2. Klicke auf den gewünschten Meldekreis
3. Wähle im Portal **Meldung erfassen** oder im Kanban **+ Meldung**. Wähle bei mehreren Formularen den passenden Eintrag.

**Schritt 2: Pflichtfelder ausfüllen**

| Feld | Beschreibung | Beispiel |
|------|-------------|----------|
| **Titel** | Kurze, prägnante Beschreibung | "Drucker im 2. OG druckt nicht" |
| **Ereignisdatum** | Wann ist es aufgetreten? | 15.01.2025 14:30 |

**Schritt 3: Optionale Felder ergänzen**

| Feld | Beschreibung |
|------|-------------|
| **Beschreibung** | Ausführliche Schilderung des Problems |
| **Kategorien** | Labels zur Klassifizierung |
| **Mögliche Massnahmen** | Dein Lösungsvorschlag |
| **Referenznummer** | Externe Referenz (z.B. Kundennummer) |
| **Dateien** | Screenshots, Dokumente |

**Schritt 4: Kontaktdaten (falls gewünscht)**

- Anrede, Vorname, Nachname
- E-Mail-Adresse
- Telefonnummer

**Schritt 5: Speichern**

Wähle je nach Formular **Speichern** oder **Hinzufügen**, um die Meldung zu erstellen.

### Anonyme Meldungen

Wenn der Meldekreis anonyme Meldungen erlaubt:

1. Aktiviere die Checkbox **"Anonyme Meldung"**
2. Dein Benutzerkonto wird nicht mit der Meldung verknüpft
3. Kontaktdaten können trotzdem optional angegeben werden

> Bei einer anonymen Meldung können Text, Dateien und freiwillige Kontaktangaben trotzdem Rückschlüsse auf dich erlauben. Eine E-Mail-Adresse allein verschafft dir keinen Zugriff auf eine geheime Meldung.

### Öffentliche Formulare (ohne Anmeldung)

Einige Meldekreise bieten öffentliche Formulare an, die ohne ELIZA-Anmeldung zugänglich sind:

1. Rufe den Link zum öffentlichen Formular auf
2. Fülle die Pflichtfelder aus
3. Gib eine E-Mail-Adresse an (falls erforderlich)
4. Prüfe die Bestätigung. Ob du einen Link zur Nachverfolgung erhältst, hängt von der Konfiguration ab.

> **💡 Tipp:** Öffentliche Formulare eignen sich besonders für Kundenreklamationen oder Feedback von externen Personen.

## Meldungsdetails verstehen

### Kopfbereich

Im Kopfbereich einer Meldung siehst du:

- **Meldungsnummer**: Eindeutige Kennung (z.B. #42 oder BUG-042)
- **Titel**: Beschreibung der Meldung
- **Status**: Aktueller Bearbeitungsstand
- **Klassifikation**: Vertraulichkeitsstufe (öffentlich, vertraulich, geheim)

### Hauptbereich

Der Hauptbereich enthält:

- **Beschreibung**: Vollständiger Text der Meldung
- **Mögliche Massnahmen**: Vorgeschlagene Lösung
- **Kategorien**: Zugeordnete Labels
- **Betroffene Prozesse**: Verknüpfte Geschäftsprozesse

### Seitenbereich

Im Seitenbereich findest du:

| Information | Beschreibung |
|-------------|-------------|
| **Meldekreis** | Zugehöriger Meldekreis |
| **Erstellt am** | Erstellungsdatum |
| **Erstellt von** | Erstellende Person (falls nicht anonym) |
| **Zuständig** | Aktuell zuständige Person |
| **Frist** | Bearbeitungsfrist |
| **Ereignisdatum** | Wann das Ereignis stattfand |

### Kommentarbereich

Der Kommentarbereich zeigt den gesamten Verlauf:

- Alle Kommentare chronologisch
- Systemkommentare (Statusänderungen, Zuweisungen)
- Angehängte Dateien

## Eine Meldung bewerten

Öffne eine Meldung im Kanban-Board oder auf der Detailseite. Die Überschrift der Bewertung richtet sich nach dem Meldekreis. Sie kann zum Beispiel **Dringlichkeit** oder **Risiko** heissen. Daneben steht die gespeicherte Stufe oder **Unbewertet**.

Klappe den Abschnitt mit der Bewertung auf. Je nach Einstellung siehst du eine der beiden Varianten.

- Bei einer **einfachen Skala** wählst du eine Stufe, zum Beispiel **Mittel**.
- Bei einer **Matrix** wählst du je einen Wert für beide Fragen. Prüfe die Stufe, die ELIZA für diese Kombination anzeigt.

Klicke auf **Bewertung speichern**. Die neue Stufe erscheint im Kopf der Bewertung. Der Bearbeitungsstatus der Meldung bleibt gleich.

![Im Dialog ist die Dringlichkeit Mittel ausgewählt. Rechts speicherst du die Bewertung.](/docs/issues/images/bewertung_skala.svg "Dringlichkeit einer Meldung ändern")

### Frühere Bewertungen nachlesen

Öffne **Verlauf** unter der Auswahl. Die neueste Bewertung steht oben. Du siehst Zeitpunkt, Person, Stufe und Version der Bewertung. Bei einer Matrix siehst du auch beide gewählten Werte.

Ein Strich anstelle des Namens bedeutet, dass das Benutzerkonto nicht mehr verfügbar ist. Die Bewertung bleibt erhalten.

**Warum steht hier «Unbewertet», obwohl der Verlauf Einträge enthält?** Wenn der Meldekreis von einer Matrix zu einer Skala wechselt, bleiben die früheren Risikowerte im Verlauf. Wähle die Dringlichkeit neu. Dasselbe gilt beim Wechsel von der Skala zur Matrix.

### Meldungen nach Stufe filtern

Wähle im Kanban-Board oder unter **Liste** im Bewertungsfilter eine Stufe. Der Filter trägt denselben Namen wie die Bewertung, zum Beispiel **Risiko**.

- Mit **Unbewertet** findest du Meldungen, die noch eine Einstufung brauchen.
- Mit **Hoch** siehst du die entsprechend eingestuften Meldungen, sofern dein Meldekreis diese Stufe verwendet.
- Mit **Alle** hebst du den Bewertungsfilter auf. Andere Filter bleiben aktiv.

Ein gespeicherter Link findet auch nach einer Änderung von Namen oder Farben alle Meldungen der gewählten Stufe. Nach einer Änderung der Matrixzuordnung bleiben frühere Ergebnisse über die jeweilige Version auswählbar. Zeigt der Filter **Ungültige Auswahl**, wähle eine aktuelle Stufe oder **Alle**.

Fehlt die Bewertung? Prüfe, ob der Meldekreis eine [Bewertung verwendet]({{< ref "03-meldekreise-verwalten" >}}) und ob du die [Meldung bearbeiten darfst]({{< ref "04-berechtigungskonzept" >}}).

### Bewertungen im Meldekreis auswerten

Öffne im Meldekreis den Reiter **Bewertung**. Er erscheint bei einer aktiven Matrix oder Skala, wenn du den Meldekreis bearbeiten und Meldungen ansehen darfst. Die Auswertung zählt jede nicht archivierte Meldung, die du bearbeiten darfst, genau einmal. Im Kanban kannst du weiterhin nach Bewertung filtern.

- Bei einer **Matrix** zeigt die **Heatmap** die Anzahl Meldungen pro Wertepaar. Klicke zum Beispiel in der Zeile **Hoch** auf die Zahl in der Spalte **Möglich**. Die ausgewählte Zelle erhält einen Rahmen. Darunter siehst du die passenden Meldungen mit Status und Erfassungsdatum. Bei mehr als zehn Treffern blätterst du mit den Pfeilen weiter. Klicke auf einen Titel, um die Meldung im Dialog zu öffnen. Wenn du den Dialog schliesst, bleiben deine Filter und die ausgewählte Zelle erhalten. Hast du die Bewertung geändert, siehst du die aktualisierten Zahlen und Treffer.
- Bei einer **einfachen Skala** öffnest du mit einem Klick auf einen Balken die Meldungen dieser Stufe.
- **Unbewertet** führt zu den Meldungen, für die noch eine Bewertung fehlt.

Bei einer einfachen Skala siehst du die Verteilung zusätzlich im Kanban. Klicke auf die Überschrift, um sie einzuklappen. Dein Browser merkt sich die Einstellung für dein Konto und diesen Meldekreis.

Unter **Bewertung** kannst du die Auswertung nach Erfassungsdatum, Status und Kategorie eingrenzen. Wähle **Filtern** und klicke auf eine Zelle oder einen Balken. Bei der Heatmap öffnest du über **Liste** neben den Treffern die vollständige Meldungsliste. Die Meldungsliste und ihr Excel-Export übernehmen deine Auswahl. **Zurücksetzen** hebt die Filter in der Auswertung auf.

In der Liste kannst du die Treffer mit der Suche, der Zuständigkeit und der Frist weiter eingrenzen. Wählst du beim Status **Alle**, bleiben die Bewertung und die übrigen Filter erhalten. Du siehst dann alle passenden, nicht archivierten Meldungen. Beide Excel-Links exportieren alle gefilterten Treffer, auch wenn du erst die erste Seite geladen hast.

Eine neue Farbe oder Bezeichnung gilt auch für die Übersicht. Hat sich die Zuordnung der Stufen in der Matrix geändert, siehst du getrennte Auswertungen mit Versionsnummern. Die Zahl in einer Zelle ist die Anzahl der Meldungen. Die Wiederholungswahrscheinlichkeit schätzt dein Team bei der Bewertung selbst ein.

## Status-Workflow

> **Eigene Workflow-Status**: Du kannst pro Meldekreis eigene Workflow-Status mit Kanban-Board definieren — statt der klassischen sieben Status. Die Funktion ist standardmässig deaktiviert und wird von einem Meldungs-Admin unter **Meldungen → Einstellungen → Benutzerdefinierte Workflow-Status** aktiviert. Details siehe [Kapitel 3: Eigene Workflow-Status]({{< ref "03-meldekreise-verwalten#eigene-workflow-status" >}}).

### Übersicht der Status

Meldungen durchlaufen einen definierten Workflow:

<pre>
┌─────────────────────────────────────────────────────────────────────┐
│                        Status-Workflow                              │
├─────────────────────────────────────────────────────────────────────┤
│                                                                     │
│    ┌───────┐                                                        │
│    │  Neu  │ ─────────────────────────────────────┐                 │
│    └───┬───┘                                      │                 │
│        │                                          │                 │
│        ▼                                          ▼                 │
│  ┌────────────┐     ┌────────────┐     ┌──────────────────┐         │
│  │ In Prüfung │ ──► │ Akzeptiert │ ──► │  In Bearbeitung  │         │
│  └─────┬──────┘     └──────┬─────┘     └────────┬─────────┘         │
│        │                  │                     │                   │
│        ▼                  ▼                     ▼                   │
│  ┌──────────────┐   ┌──────────────────────────────────┐            │
│  │Zurückgewiesen│   │     Wirksamkeitsprüfung          │            │
│  └──────────────┘   └──────────────┬───────────────────┘            │
│                                   │                                 │
│                                   ▼                                 │
│                            ┌──────────┐                             │
│                            │ Erledigt │                             │
│                            └──────────┘                             │
│                                                                     │
└─────────────────────────────────────────────────────────────────────┘
</pre>

### Status-Beschreibungen

| Status | Bedeutung | Typische Aktion |
|--------|-----------|-----------------|
| **Neu** | Frisch erstellt, unbearbeitet | Erste Sichtung |
| **In Prüfung** | Wird auf Relevanz geprüft | Entscheiden: Akzeptieren oder Ablehnen |
| **Akzeptiert** | Angenommen, wartet auf Bearbeitung | Ressourcen zuweisen |
| **In Bearbeitung** | Aktiv bearbeitet | Lösung umsetzen |
| **Wirksamkeitsprüfung** | Lösung umgesetzt, wird geprüft | Erfolg bestätigen |
| **Erledigt** | Abgeschlossen | Archivierung |
| **Zurückgewiesen** | Abgelehnt | Begründung dokumentieren |

### Status ändern

Wenn du die Meldung bearbeitest, kannst du den Status ändern:

1. Öffne die Meldung
2. Im Bereich **"Aktion"** siehst du verfügbare Statusübergänge
3. Wähle die gewünschte Aktion
4. Optional: Füge einen Kommentar hinzu
5. Klicke auf **"Speichern"**

> **💡 Tipp:** Nicht alle Statusübergänge sind immer möglich. Das System zeigt nur die erlaubten Aktionen an.

### Meldung wieder öffnen

Eine abgeschlossene oder zurückgewiesene Meldung kann wieder geöffnet werden:

1. Öffne die geschlossene Meldung
2. Wähle die Aktion **"Wieder öffnen"**
3. Füge eine Begründung als Kommentar hinzu
4. Die Meldung wechselt zurück zu **"In Prüfung"**

## Meldungen bearbeiten

### Grunddaten ändern

Wenn du die Meldung bearbeitest, kannst du die Meldungsdetails anpassen:

1. Öffne die Meldung
2. Klicke auf **"Bearbeiten"** (Stift-Icon)
3. Ändere die gewünschten Felder
4. Klicke auf **"Speichern"**

### Änderbare Felder

| Feld | Beschreibung |
|------|-------------|
| Titel | Anpassung der Bezeichnung |
| Beschreibung | Ergänzung oder Korrektur |
| Ereignisdatum | Korrektur des Datums |
| Referenznummer | Externe Referenz ergänzen |
| Kosten | Entstandene Kosten dokumentieren |
| Mögliche Massnahmen | Lösungsvorschläge ergänzen |
| Kategorien | Labels hinzufügen oder entfernen |
| Klassifikation | Vertraulichkeit anpassen |
| Kontaktdaten | Anpassen der Kontaktinformationen |
| Erstellungsdatum | Korrektur (nur Admins) |
| Abschlussdatum | Manuell setzen |
| Archiviert | Meldung ausblenden |

## Kommentare und Kommunikation

### Kommentar hinzufügen

1. Öffne die Meldung
2. Scrolle zum Bereich **"Antworten"**
3. Gib deinen Kommentar ein
4. Optional: Aktiviere **"Interner Kommentar"**
5. Optional: Füge Dateien hinzu
6. Klicke auf **"Antworten"**

### Interne Kommentare

Interne Kommentare sind nur für Admins und Team-Mitglieder des Meldekreises sichtbar:

- Nutze sie für vertrauliche Notizen
- Wer die Meldung erstellt hat, sieht interne Kommentare nicht
- Externe Beteiligte erhalten keine Benachrichtigung

> **💡 Tipp:** Interne Kommentare eignen sich für Rücksprachen im Team, bevor eine offizielle Antwort erfolgt.

### Dateien anhängen

Du kannst Dateien sowohl bei der Erstellung als auch in Kommentaren anhängen:

**Unterstützte Dateitypen:**

- Bilder (JPG, PNG, GIF)
- Dokumente (PDF, Word, Excel)
- Archive (ZIP)
- Sonstige Dateien

**Vorgehensweise:**

1. Klicke auf **"Dateien auswählen"**
2. Wähle eine oder mehrere Dateien
3. Die Dateien werden beim Speichern hochgeladen

### Benachrichtigungen

Beim Kommentieren kannst du auswählen, wer benachrichtigt wird:

- **Interne Benutzende**: Admins, Team-Mitglieder, Beitragende
- **Externe Person**: Kontaktperson der Meldung (falls E-Mail vorhanden)

Die Checkbox-Liste zeigt:

- 👁️ = Benutzerkonto kann die Meldung aktuell einsehen
- 🚫 = Benutzerkonto kann die Meldung erst nach Statusänderung sehen

### Meldungen abonnieren (Favoriten-Stern)

Mit dem Stern oben rechts in der Meldung abonnierst du Benachrichtigungen für diese Meldung – der Stern ist auch im Meldungs-Modal des Kanban-Boards verfügbar:

1. Öffne die gewünschte Meldung
2. Klicke auf den **Stern** – die Meldung wird als Favorit markiert und du bist abonniert
3. Ab sofort erhältst du bei jeder neuen Antwort eine **Benachrichtigung im Dashboard**
4. Zum Abbestellen klickst du einfach erneut auf den Stern

Das Umschalten funktioniert ohne Neuladen der Seite. Die Meldung erscheint zusätzlich in deinen Favoriten auf dem Dashboard.

![Übersicht: Wer wird bei einer neuen Antwort benachrichtigt – die zwei Modi im Vergleich](/docs/issues/images/favoriten_benachrichtigungen.svg)

**Wer wird bei einer neuen Antwort benachrichtigt?**

Das hängt vom Modus des Meldekreises ab (Schalter «Automatische E-Mails an alle Beteiligten versenden», siehe [Meldekreise verwalten]({{< ref "03-meldekreise-verwalten" >}})):

| An | Schalter aktiviert | Schalter deaktiviert |
| --- | :---: | :---: |
| Zugewiesene Person | ✓ | ✓ |
| Bei der Antwort ausgewählte Personen | ✓ | ✓ |
| ⭐ Alle mit Favoriten-Abo | ✓ | ✓ |
| Admins des Meldekreises | ✓ | – |
| Alle Beitragenden | ✓ | – |
| Zentrale Benachrichtigungs-E-Mail | ✓ | – |

> **💡 Hinweis:** Mit einem ELIZA-Benutzerkonto erhältst du Benachrichtigungen direkt im Dashboard (Glocke). Direkte E-Mails gehen nur an externe Adressen. Ob du zusätzlich E-Mails erhältst, steuerst du in deinen persönlichen Einstellungen mit «Benachrichtigungen per E-Mail erhalten».

## Zuständigkeit und Fristen

### Zuständigkeit zuweisen

1. Öffne die Meldung
2. Im Feld **"Neue Zuständigkeit"** wähle eine Person
3. Nur Admins und Team-Mitglieder des Meldekreises stehen zur Auswahl
4. Speichere die Änderung

Die zuständige Person:

- Erhält eine Benachrichtigung
- Sieht die Meldung unter "Mir zugewiesen"
- Wird automatisch als Beitragender hinzugefügt

### Frist setzen

1. Öffne die Meldung
2. Im Feld **"Frist"** wähle ein Datum
3. Speichere die Änderung

Frist-Anzeige:

- Überfällige Fristen werden rot markiert
- Meldungen mit Frist erscheinen in der Übersicht priorisiert

## Meldungen verschieben

Du kannst Meldungen zwischen Meldekreisen verschieben:

### Voraussetzungen

- Du hast Bearbeitungsrechte an der Meldung
- Du hast Erstellungsrechte im Ziel-Meldekreis
- Der Ziel-Meldekreis hat gleiche oder höhere Sichtbarkeit

### Vorgehensweise

1. Öffne die Meldung
2. Klicke auf **"Verschieben"** (in den Aktionen)
3. Wähle den **Ziel-Meldekreis**
4. Wähle, welche **Labels übernommen** werden sollen
5. Optional: Wähle die Weiterleitung nach dem Verschieben
6. Klicke auf **"Verschieben"**

### Was passiert beim Verschieben?

- Die Meldung erhält eine **neue Laufnummer** im Ziel-Meldekreis
- Die bisherige Bewertung und ihr Verlauf sind im Ziel-Meldekreis verborgen. Wenn dort eine Bewertung aktiv ist, stufst du die Meldung neu ein.
- Der **Status wird auf "Neu" zurückgesetzt**
- Ein **Systemkommentar** dokumentiert die Verschiebung
- Labels werden bei Bedarf im Ziel-Meldekreis **neu erstellt**
- Falls die zuständige Person nicht im Ziel-Meldekreis berechtigt ist, wird die **Zuständigkeit entfernt**

> **⚠️ Wichtig:** Eine Verschiebung in einen Meldekreis mit niedrigerer Sichtbarkeit ist nicht möglich (z.B. von "geschützt" nach "normal").

## Zeiterfassung auf Meldungen

Wenn die Zeiterfassung für den Meldekreis aktiviert ist, kannst du Arbeitszeit erfassen:

### Arbeitszeit erfassen

1. Öffne die Meldung
2. Im Bereich **"Zeiterfassung"** siehst du:
   - Projektaufgabe
   - Arbeitszeit-Typ
   - Datum
   - Zeitaufwand (Format HH:MM)
3. Fülle die Felder aus
4. Speichere mit dem Kommentar

### Erfasste Zeiten einsehen

Die erfassten Arbeitszeiten werden:

- Im Timetracker-Modul angezeigt
- Mit der Meldung verknüpft
- Für Auswertungen verwendet

## Boards-Integration

Meldungen können mit Team-Boards verknüpft werden:

### Meldung zu Board hinzufügen

1. Öffne die Meldung
2. Klicke auf **"Zu Board hinzufügen"**
3. Wähle ein bestehendes Board **oder**
4. Erstelle ein neues Board (Titel + Space angeben)
5. Speichere

Die Meldung erscheint als Karte auf dem gewählten Board und kann dort im Kanban-Stil bearbeitet werden.

## Meldungen exportieren

Als Admin kannst du Meldungen eines Meldekreises exportieren:

### Export starten

1. Öffne den Meldekreis
2. Klicke auf **"Export"** (Excel-Icon)
3. Wähle die zu exportierenden Status
4. Wähle, ob archivierte Meldungen eingeschlossen werden
5. Wähle das Ziel:
   - **Datei als Nachricht senden**: Du erhältst eine Nachricht mit der Datei
   - **In DMS-Ordner speichern**: Die Datei wird im Dokumentenmanagement abgelegt

Der Export wird im Hintergrund erstellt und du erhältst eine Benachrichtigung, sobald er fertig ist.

## Best Practices

### ✅ Empfehlungen

- **Klare Titel** verwenden, die das Problem sofort erkennen lassen
- **Reproduktionsschritte** in der Beschreibung angeben
- **Screenshots** bei visuellen Problemen anhängen
- **Status zeitnah aktualisieren** für transparente Kommunikation
- **Fristen setzen** um Verbindlichkeit zu schaffen
- **Interne Kommentare** für Team-Abstimmungen nutzen

### ❌ Fehler vermeiden

- Meldungen ohne Rückmeldung im Status "Neu" belassen
- Mehrere Probleme in einer Meldung vermischen
- Vertrauliche Informationen in öffentlichen Meldungen teilen
- Zuständigkeiten unklar lassen

## Zusammenfassung

Du hast gelernt, wie du:

- ✅ Meldungen erstellst (auch anonym oder öffentlich)
- ✅ Meldungsdetails verstehst
- ✅ Den Status-Workflow nutzt
- ✅ Meldungen bearbeitest und kommentierst
- ✅ Zuständigkeiten und Fristen verwaltest
- ✅ Meldungen zwischen Meldekreisen verschiebst

## Nächste Schritte

- Erfahre, wie du [Meldekreise konfigurierst]({{< ref "03-meldekreise-verwalten" >}})
- Verstehe das [Berechtigungskonzept]({{< ref "04-berechtigungskonzept" >}})
