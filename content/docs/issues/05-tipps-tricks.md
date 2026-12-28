---
title: "Tipps und Tricks"
description: ""
weight: "5"
tags:
  - "tipps"
  - "tricks"
  - "faq"
  - "best-practices"
  - "effizienz"
  - "bewertung"
  - "cirs"
---


# Tipps und Tricks

In diesem Kapitel findest du bewährte Vorgehensweisen, praktische Tipps und Antworten auf häufig gestellte Fragen zum Meldungen-Modul.

## Effiziente Meldungsbearbeitung

### Schnelle Navigation

- Unter **Eingereicht von mir** findest du deine Einreichungen nach Status. Geheime Meldungen sind ausgenommen.
- Unter **Mir zugewiesen** findest du die Meldungen, für die du zuständig bist.
- Über **Neueste** gelangst du zu den jüngsten Meldungen.

> **💡 Tipp:** Setze dir den Link zu "Mir zugewiesen" als Browser-Lesezeichen für den schnellen Tageseinstieg.

### Priorisierung deiner Arbeit

**Empfohlener Workflow:**

1. **Morgens**: "Mir zugewiesen" öffnen
2. **Überfällige Fristen** zuerst bearbeiten (rot markiert)
3. **Neue Meldungen** prüfen und erste Reaktion geben
4. **Laufende Bearbeitung** fortführen

### Batch-Bearbeitung

Wenn du viele ähnliche Meldungen bearbeiten musst:

1. Nutze Labels zur Gruppierung
2. Filtere nach Status und Label
3. Bearbeite systematisch von oben nach unten
4. Nutze Vorlagen für wiederkehrende Antworten

## Welche Bewertung passt zu deinem Team?

### Hausdienst ohne Bewertung

Eine Tür klemmt. Weise die Meldung der zuständigen Person zu und setze eine Frist. Mit **Keine Bewertung** bleibt die Karte auf die Angaben zum Auftrag beschränkt.

### IT-Support mit einfacher Skala

Ein einzelner Drucker ist ausgefallen. Auf derselben Etage gibt es ein Ersatzgerät. Dein Team kann dafür die **Dringlichkeit** auf **Gering** setzen. Fällt später der gesamte Druckdienst aus, ändere die Stufe auf **Hoch**. Im Verlauf siehst du beide Einschätzungen.

### CIRS mit Risikomatrix

Für den Aufbau eines CIRS findest du unter [CIRS einrichten und betreiben]({{< ref "07-cirs" >}}) eine Schritt-für-Schritt-Anleitung mit Abnahmetest.

Zwei Proben tragen dasselbe Etikett. Dein Team schätzt die Wiederholung als **Möglich** und das Schadenspotenzial als **Hoch** ein. Die mitgelieferte Matrix ergibt **Hoch**. Der Status **Analyse** kann dabei bestehen bleiben, wenn ihr ihn im Meldekreis verwendet.

Beginne die Fallbesprechung mit dem Filter **Unbewertet**. Öffne danach die Meldungen mit hohem Risiko. Prüfe im Verlauf, welche Einschätzungen zu einer Änderung geführt haben.

Die [Bewertung im Meldekreis]({{< ref "03-meldekreise-verwalten" >}}) bestimmt, welche Auswahl dein Team sieht. Nutze Kategorien für das Thema, etwa **Labor**, und die Bewertung für das Risiko.

## Labels clever nutzen

### Scoped Labels für Struktur

Verwende das Format `Kategorie:Wert` für organisierte Labels:

**Beispiele:**

| Label | Beschreibung |
|-------|-------------|
| `Priorität:Kritisch` | Höchste Dringlichkeit |
| `Priorität:Hoch` | Dringend |
| `Priorität:Normal` | Standard |
| `Priorität:Niedrig` | Bei Gelegenheit |
| `Typ:Bug` | Fehler |
| `Typ:Feature` | Neue Funktion |
| `Typ:Frage` | Rückfrage |
| `Bereich:Frontend` | Benutzeroberfläche |
| `Bereich:Backend` | Server-Seite |
| `Bereich:Dokumentation` | Anleitungen |

### Label-Farben sinnvoll einsetzen

**Empfohlene Farbcodierung:**

| Farbe | Verwendung |
|-------|------------|
| 🔴 Rot | Kritisch, Dringend, Blocker |
| 🟠 Orange | Wichtig, Warnung |
| 🟡 Gelb | Mittel, In Bearbeitung |
| 🟢 Grün | Erledigt, Positiv |
| 🔵 Blau | Information, Neutral |
| 🟣 Violett | Spezial, Premium |

### Labels nicht überladen

**✅ Empfohlen:**
- 5-10 Labels pro Meldekreis
- Klare, eindeutige Bezeichnungen
- Konsistente Verwendung

**❌ Vermeiden:**
- Mehr als 20 Labels
- Überlappende Bedeutungen
- Labels, die niemand verwendet

## Benachrichtigungen optimieren

### E-Mail-Flut vermeiden

**Für Admins:**

1. **Favoriten-Modus aktivieren**: Schalter «Automatische E-Mails an alle Beteiligten versenden» im Meldekreis deaktivieren – dann abonniert jede Person per Stern selbst die relevanten Meldungen (siehe [Meldekreise verwalten]({{< ref "03-meldekreise-verwalten" >}}))
2. **Zentrale Benachrichtigungs-E-Mail** einrichten statt einzelner Admins
3. **E-Mail-Filter** oder Ordner für Meldungs-E-Mails erstellen

**Für Benutzende:**

1. **Meldungen gezielt abonnieren**: Den Stern nur bei Meldungen setzen, die dich wirklich interessieren
2. **Benachrichtigungs-Auswahl gezielt setzen** beim Kommentieren
3. **E-Mails persönlich abschalten**: In den Einstellungen «Benachrichtigungen per E-Mail erhalten» deaktivieren – die Benachrichtigungen bleiben im Dashboard sichtbar

### Wichtige Benachrichtigungen nicht verpassen

**Sicherstellen:**

- Relevante Meldungen mit dem **Stern** als Favorit abonnieren
- E-Mail-Adresse im Profil ist aktuell
- Meldungs-E-Mails landen nicht im Spam
- Regelmässig "Mir zugewiesen" prüfen

## Vorlagen nutzen

### Antwortvorlagen erstellen

Wenn du Meldungen bearbeitest, kannst du persönliche Antwortvorlagen für häufige Antworten erstellen, so viele du brauchst:

1. Öffne einen Meldekreis
2. Klicke auf **"Antwortvorlagen"**
3. Erstelle eine neue Vorlage mit:
   - Titel (z.B. "Erste Antwort Kundenreklamation")
   - Text mit Platzhaltern

**Verfügbare Platzhalter:**
- `{{ salutation }}` - Anrede
- `{{ firstname }}` - Vorname
- `{{ lastname }}` - Nachname

### Antwortvorlagen verwalten

Im Menü **"Standardvorlage auswählen"** siehst du alle deine Vorlagen dieses Meldekreises:

- Klicke auf einen Titel, um diese Vorlage als **Standardvorlage** zu setzen; mit **"Keine Antwortvorlage"** hebst du die Standardvorlage wieder auf
- Mit dem Stift-Symbol bearbeitest du Titel und Text in einem Dialog. Dort kannst du die Vorlage auch löschen
- Mit dem Papierkorb-Symbol löschst du eine Vorlage direkt

### Antwortvorlage beim Antworten wählen

1. Beim Öffnen einer Meldung ist das Antwortfeld mit deiner Standardvorlage vorbelegt
2. In der Leiste direkt unter dem Antwortfeld steht rechts **"Vorlage: …"** mit der aktuellen Vorlage. Ein Klick darauf öffnet deine Vorlagen; die Auswahl ersetzt den Text im Antwortfeld
3. Mit **"Leeren"** daneben leerst du das Antwortfeld
4. Passe den Text nach Bedarf an

Links in derselben Leiste schaltest du **"Interner Kommentar"** ein. Dann färben sich Antwortfeld und Leiste orange, und nur die Admins des Meldekreises sehen deinen Kommentar.

## Suche und Filter

### Effektive Suche

**In der Suchleiste:**
- Meldungsnummern: `#42` oder `BUG-42`
- Stichworte aus Titel oder Beschreibung
- Namen von Benutzenden

### Filter kombinieren

**Nützliche Kombinationen:**

| Ziel | Filter |
|------|--------|
| Überfällige Aufgaben | Status: "In Bearbeitung" + Frist überschritten |
| Eigene offene Meldungen | Erstellt von: Ich + Status: nicht "Erledigt" |
| Dringende neue Meldungen | Status: "Neu" + Label: "Priorität:Kritisch" |

## Zusammenarbeit im Team

### Übergaben dokumentieren

Bei Zuständigkeitswechsel:

1. **Kommentar mit Kontext** hinterlassen
2. Erklären, was bereits gemacht wurde
3. Nächste Schritte empfehlen
4. Dann erst **Zuständigkeit ändern**

### Interne vs. Externe Kommunikation

**Interne Kommentare nutzen für:**
- Rückfragen im Team
- Technische Details
- Zwischenstände
- Kritische Anmerkungen

**Öffentliche Kommentare für:**
- Kommunikation mit Meldenden
- Offizielle Stellungnahmen
- Lösungsmitteilungen

### Eskalation

Bei Problemen mit Meldungen:

1. **Label setzen** (z.B. "Eskaliert")
2. **Internen Kommentar** mit Begründung
3. **Admin informieren** per Benachrichtigung
4. **Frist anpassen** falls nötig

## Auswertung und Reporting

### Export für Analyse

**Excel-Export nutzen:**

1. Öffne den Meldekreis
2. Klicke auf **"Export"**
3. Wähle Status und Optionen
4. Analysiere in Excel

**Auswertungsmöglichkeiten:**
- Anzahl Meldungen pro Zeitraum
- Durchschnittliche Bearbeitungszeit
- Häufigste Labels/Kategorien
- Meldungen pro Meldekreis

### Regelmässige Reviews

**Empfohlener Rhythmus:**

| Frequenz | Aktivität |
|----------|-----------|
| Täglich | "Mir zugewiesen" prüfen |
| Wöchentlich | Status offener Meldungen |
| Monatlich | Überblick alle Meldekreise |
| Quartalsweise | Trend-Analyse, Kennzahlen |

## Häufige Probleme und Lösungen

### Problem: Meldung nicht sichtbar

**Symptom:** Eine Meldung, die existieren sollte, wird nicht angezeigt.

**Mögliche Ursachen:**

1. **Klassifikation**: Meldung ist vertraulich oder geheim
2. **Status**: Meldung ist noch "neu" und du bist kein Team-Mitglied
3. **Meldekreis-Sichtbarkeit**: Geschützt oder vertraulich
4. **Archiviert**: Meldung wurde ausgeblendet

**Lösung:**
- Prüfe deine Berechtigungen
- Frage einen Admin des Meldekreises
- Prüfe mit einem Admin, ob die Meldung existiert

### Problem: Kann keine Meldung erstellen

**Symptom:** Der Button "Neue Meldung" fehlt oder ist deaktiviert.

**Mögliche Ursachen:**

1. **Keine Berechtigung**: Du hast nicht `add_issue`
2. **Geschützter Meldekreis**: Nur bestimmte Benutzende dürfen erstellen
3. **Meldekreis nicht sichtbar**: Du siehst den Meldekreis gar nicht

**Lösung:**
- Wende dich an die Administration
- Prüfe, ob du im richtigen Meldekreis bist
- Nutze ggf. ein öffentliches Formular

### Problem: Benachrichtigungen fehlen

**Symptom:** Du erhältst keine Benachrichtigungen zu Meldungsänderungen.

**Mögliche Ursachen:**

1. **Benachrichtigungen kommen im Dashboard an**: Mit einem ELIZA-Benutzerkonto erhältst du Benachrichtigungen über die Glocke im Dashboard, nicht als direkte E-Mail
2. **Meldung nicht abonniert**: Im Favoriten-Modus musst du die Meldung mit dem Stern abonnieren
3. **E-Mails persönlich deaktiviert**: Einstellung «Benachrichtigungen per E-Mail erhalten» ist ausgeschaltet
4. **Spam-Filter**: E-Mails landen im Spam
5. **E-Mail-Adresse**: Im Profil fehlt oder ist falsch

**Lösung:**

- Prüfe die Glocke im Dashboard
- Setze den Stern auf der Meldung, die du verfolgen willst
- Prüfe deinen Spam-Ordner und deine E-Mail-Adresse im Profil
- Frage den Meldekreis-Admin nach dem Benachrichtigungs-Modus

### Problem: Status kann nicht geändert werden

**Symptom:** Die gewünschte Status-Aktion ist nicht verfügbar.

**Mögliche Ursachen:**

1. **Workflow-Einschränkung**: Dieser Übergang ist nicht erlaubt
2. **Keine Berechtigung**: Du kannst den Status nicht ändern
3. **Meldung ist archiviert**: Archivierte Meldungen sind gesperrt

**Lösung:**
- Prüfe das Workflow-Diagramm (Kapitel 2)
- Wende dich an einen Admin
- Prüfe, ob die Meldung archiviert ist

## FAQ - Häufig gestellte Fragen

### Allgemein

**Frage: Kann ich eine Meldung löschen?**

Nur Benutzende mit `delete_issue`-Berechtigung oder Meldekreis-Admins können Meldungen löschen. Aus Nachvollziehbarkeit empfehlen wir stattdessen das Archivieren.

---

**Frage: Wie finde ich meine alten Meldungen?**

Öffne **Eingereicht von mir** und wähle den passenden Status oder **Archiviert**. Anonyme Meldungen aus dem Standardformular sind keinem Konto zugeordnet und fehlen deshalb in der Liste.

**Warum fehlt meine CIRS-Meldung?**

Die CIRS-Vorlage legt Meldungen als **Geheim** an. Solche Fälle erscheinen nie unter **Eingereicht von mir**, auch wenn du beim Melden angemeldet warst. Wenn du im Meldekreis als Admin oder beim Fall als beitragende Person eingetragen bist, kannst du die Meldung über ihren direkten Link öffnen.

---

**Frage: Kann ich eine anonyme Meldung nachträglich "enttarnen"?**

Bei der Auswahl **Anonyme Meldung** im Standardformular wird kein Benutzerkonto mit der Meldung verknüpft. Kontaktangaben, Freitext und Dateien können die Person trotzdem erkennbar machen.

### Meldekreise

**Frage: Wie viele Meldekreise sollte man haben?**

So wenige wie möglich, so viele wie nötig. Typisch sind 3-8 Meldekreise für ein mittelgrosses Unternehmen. Zu viele Meldekreise verwirren die Benutzenden.

---

**Frage: Kann ich einen Meldekreis umbenennen?**

Ja. Öffne den Meldekreis, klicke auf "Bearbeiten" und ändere den Titel. Bestehende Meldungen bleiben erhalten.

---

**Frage: Was passiert beim Löschen eines Meldekreises?**

Alle Meldungen in diesem Meldekreis werden gelöscht. Diese Aktion kann nicht rückgängig gemacht werden!

### Berechtigungen

**Frage: Warum sehe ich manche Meldungen nicht?**

Die Sichtbarkeit hängt ab von: Klassifikation der Meldung, Sichtbarkeit des Meldekreises, deiner Rolle und dem Status der Meldung. Details findest du im Kapitel "Berechtigungskonzept".

---

**Frage: Kann eine externe Person ohne ELIZA-Account Meldungen erstellen?**

Ja, wenn ein öffentliches Formular für den Meldekreis aktiviert ist. Die externe Person erhält per E-Mail einen Link zum Nachverfolgen.

### Sonstiges

**Frage: Gibt es eine mobile App?**

ELIZA ist als responsive Webanwendung gestaltet und funktioniert auf mobilen Geräten im Browser. Eine dedizierte App gibt es derzeit nicht.

---

**Frage: Kann ich Meldungen per E-Mail erstellen?**

Standardmässig nicht. Es gibt jedoch Integrationsmöglichkeiten. Wende dich an die Administration.

---

**Frage: Werden Änderungen protokolliert?**

Ja. Alle Änderungen werden im Audit-Log festgehalten. Admins können die Historie einsehen.

## Checklisten

### Checkliste: Neue Meldung

- [ ] Richtigen Meldekreis gewählt?
- [ ] Aussagekräftiger Titel?
- [ ] Beschreibung mit allen wichtigen Details?
- [ ] Ereignisdatum korrekt?
- [ ] Passende Kategorien/Labels?
- [ ] Screenshots oder Dateien angehängt (falls nützlich)?
- [ ] Kontaktdaten angegeben (falls gewünscht)?

### Checkliste: Meldung bearbeiten

- [ ] Meldung vollständig gelesen?
- [ ] Alle Kommentare durchgesehen?
- [ ] Rückfragen geklärt?
- [ ] Zuständigkeit korrekt?
- [ ] Frist gesetzt/aktualisiert?
- [ ] Status aktuell?
- [ ] Beteiligte informiert?

### Checkliste: Meldekreis einrichten

- [ ] Eindeutiger, beschreibender Name?
- [ ] Beschreibung für Benutzende?
- [ ] Sichtbarkeit passend gewählt?
- [ ] Mindestens 2 Admins zugewiesen?
- [ ] Team-Mitglieder definiert?
- [ ] Labels/Kategorien vorbereitet?
- [ ] Benachrichtigungen konfiguriert?
- [ ] Öffentliches Formular (falls nötig)?
- [ ] Test-Meldung erstellt und geprüft?

## Zusammenfassung

Die wichtigsten Tipps auf einen Blick:

- ✅ **Klare Strukturen**: Wenige, gut organisierte Meldekreise
- ✅ **Konsistente Labels**: Scoped Labels mit Farbcodierung
- ✅ **Schnelle Reaktion**: Erste Rückmeldung innerhalb von 24h
- ✅ **Transparente Kommunikation**: Status aktuell halten
- ✅ **Dokumentation**: Alles Wichtige in Kommentaren festhalten
- ✅ **Regelmässige Reviews**: Überfällige Meldungen nicht vergessen

---

**Du hast weitere Fragen?** Wende dich an die Administration oder das Support-Team.

**Zurück zur [Übersicht](./)**
