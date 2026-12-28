---
title: "Erste Schritte"
description: ""
weight: "1"
tags:
  - "getting-started"
  - "basics"
  - "navigation"
  - "dashboard"
---


# Erste Schritte im Meldungen-Modul

In diesem Kapitel lernst du die Grundlagen des Meldungen-Moduls kennen. Du erfährst, wie du zum Modul navigierst, das Dashboard verstehst und deine erste Meldung erstellst.

## Zugang zum Meldungen-Modul

### Navigation

Das Meldungen-Modul erreichst du über die Hauptnavigation:

1. Melde dich bei ELIZA an
2. Klicke in der linken Seitenleiste auf **"Meldungen"**
3. Du gelangst automatisch zum Meldungen-Dashboard

> **💡 Tipp:** Wenn du das Meldungen-Modul nicht siehst, fehlen dir möglicherweise die entsprechenden Berechtigungen. Wende dich an die Administration.

### Voraussetzungen

Um das Meldungen-Modul nutzen zu können, benötigst du:

- Einen aktiven ELIZA-Benutzeraccount
- Mindestens Lesezugriff auf das Meldungen-Modul (Gruppe **issue_users** oder höher)

## Das Dashboard verstehen

Nach dem Öffnen des Meldungen-Moduls siehst du das Dashboard mit einer Übersicht aller verfügbaren Meldekreise.

### Aufbau des Dashboards

Das Dashboard zeigt:

| Bereich | Beschreibung |
|---------|-------------|
| **Meldekreis-Kacheln** | Alle Meldekreise, zu denen du Zugang hast |
| **Offene Meldungen** | Anzahl der offenen Meldungen pro Meldekreis |
| **Schnellzugriffe** | Links zu «Eingereicht von mir» und «Mir zugewiesen» |

### Meldekreis-Übersicht

Über den Titel der Kachel öffnest du je nach Berechtigung das Kanban oder das freigegebene Portal. Wer das Kanban sieht, kann dort über **Portal** wechseln. Die Kachel allein gibt dir keinen Zugang zu den einzelnen Meldungen.

Im Portal findest du je nach Einrichtung eine Beschreibung, Ansprechpersonen und **Wissensartikel**. Suche nach einem Begriff und wähle **Lesen**. Für dich freigegebene Artikel findest du auch über die globale Suche. Mehr dazu unter [CIRS einrichten und betreiben]({{< ref "07-cirs" >}}).

> **💡 Tipp:** Meldekreise werden nach Reihenfolge sortiert, die von der Administration festgelegt wurde. Häufig genutzte Meldekreise erscheinen meist zuerst.

### Schnellzugriffe

Im oberen Bereich findest du praktische Schnellzugriffe:

- **Eingereicht von mir** zeigt deine eigenen Meldungen, soweit du sie lesen darfst.
- **Mir zugewiesen**: Alle Meldungen, für die du als zuständige Person eingetragen bist
- **Alle Meldungen**: Komplette Übersicht aller Meldungen (falls berechtigt)

## Deine erste Meldung erstellen

### Schritt-für-Schritt Anleitung

**Schritt 1: Meldekreis auswählen**

1. Navigiere zum Meldungen-Dashboard
2. Klicke auf den gewünschten Meldekreis
3. Wähle im Portal **Meldung erfassen** oder im Kanban **+ Meldung**. Bei mehreren Formularen wählst du den passenden Eintrag.

**Schritt 2: Meldungsformular ausfüllen**

Fülle die folgenden Felder aus:

| Feld | Pflicht | Beschreibung |
|------|---------|-------------|
| **Titel** | Ja | Kurze, prägnante Beschreibung (max. 255 Zeichen) |
| **Ereignisdatum** | Ja | Wann ist das Ereignis aufgetreten? |
| **Beschreibung** | Nein | Ausführliche Beschreibung des Anliegens |
| **Kategorien** | Nein | Wähle passende Labels zur Kategorisierung |
| **Mögliche Massnahmen** | Nein | Dein Lösungsvorschlag |
| **Referenznummer** | Nein | Externe Referenz (z.B. Ticketnummer) |
| **Dateien** | Nein | Screenshots, Dokumente als Beilagen |

**Schritt 3: Kontaktdaten angeben (optional)**

Wenn vom Meldekreis vorgesehen:

- Vorname und Nachname
- E-Mail-Adresse
- Telefonnummer
- Option für anonyme Meldung (falls aktiviert)

**Schritt 4: Meldung absenden**

1. Prüfe deine Eingaben
2. Wähle je nach Formular **Hinzufügen** oder **Speichern**.
3. Prüfe die Bestätigung. Bei einer anonymen oder geheimen Meldung kannst du eine Dankesseite sehen, ohne anschliessend Zugriff auf den Fall zu haben.

### Schnellerfassung

Für einfache Meldungen reichen oft nur diese Felder:

1. **Titel** - Worum geht es?
2. **Beschreibung** - Was genau ist passiert?
3. Prüfe alle Pflichtfelder und sende das Formular ab.

## Eigene Meldungen einsehen

### Meine Meldungen finden

Es gibt mehrere Wege, deine eigenen Meldungen zu finden:

**Weg 1: Über den Schnellzugriff**
1. Wähle **Eingereicht von mir**.
2. Wähle den passenden Status oder **Archiviert**. Geheime Meldungen erscheinen hier nie. Auch anonyme Meldungen aus dem Standardformular fehlen, weil sie keinem Konto zugeordnet sind.

**Weg 2: Über den Meldekreis**
1. Öffne den entsprechenden Meldekreis
2. Wenn du Zugriff auf das Kanban hast, findest du dort die für dich sichtbaren Fälle.

### Meldungsdetails anzeigen

1. Klicke auf eine Meldung in der Liste
2. Du siehst die Detail-Ansicht mit:
   - Vollständiger Titel und Beschreibung
   - Aktueller Status
   - Alle Kommentare und Aktivitäten
   - Angehängte Dateien

### Status deiner Meldungen

Meldungen durchlaufen verschiedene Status:

| Status | Bedeutung |
|--------|-----------|
| **Neu** | Meldung wurde erstellt, aber noch nicht bearbeitet |
| **In Prüfung** | Meldung wird geprüft |
| **Akzeptiert** | Meldung wurde angenommen |
| **In Bearbeitung** | Aktiv an der Lösung wird gearbeitet |
| **Wirksamkeitsprüfung** | Lösung wird auf Wirksamkeit geprüft |
| **Erledigt** | Meldung wurde abgeschlossen |
| **Zurückgewiesen** | Meldung wurde abgelehnt |

> **💡 Tipp:** Du erhältst Benachrichtigungen, wenn sich der Status deiner Meldung ändert (sofern Benachrichtigungen aktiviert sind).

## Auf Meldungen antworten

Auch wenn du die Meldung erstellt hast, kannst du darauf antworten:

1. Öffne die Meldung
2. Scrolle zum Kommentarbereich
3. Gib deinen Kommentar ein
4. Optional: Füge Dateien hinzu
5. Klicke auf **"Antworten"**

> **⚠️ Wichtig:** Kommentare können nicht gelöscht werden. Überprüfe deinen Text vor dem Absenden.

## Meine zugewiesenen Meldungen

Wenn du als **zuständige Person** für Meldungen eingetragen bist:

1. Klicke im Dashboard auf **"Mir zugewiesen"**
2. Du siehst alle Meldungen, die dir zugewiesen wurden
3. Farbige Badges zeigen überfällige Fristen an

### Frist-Anzeige

- 🟢 **Grün**: Frist noch nicht erreicht
- 🟡 **Orange**: Frist nähert sich
- 🔴 **Rot**: Frist überschritten

## Best Practices für den Einstieg

### ✅ Empfehlungen

- **Prägnante Titel** verwenden - Der Titel sollte das Problem klar beschreiben
- **Screenshots anhängen** - Ein Bild sagt mehr als tausend Worte
- **Kategorien nutzen** - Hilft bei der Priorisierung und Auswertung
- **Kontaktdaten angeben** - Ermöglicht Rückfragen bei Unklarheiten

### ❌ Häufige Fehler

- Zu vage Beschreibungen ("Funktioniert nicht")
- Fehlende Schritte zur Reproduktion
- Mehrere Themen in einer Meldung vermischen
- Vergessen, den richtigen Meldekreis auszuwählen

## Zusammenfassung

Du hast gelernt, wie du:

- ✅ Zum Meldungen-Modul navigierst
- ✅ Das Dashboard verstehst
- ✅ Deine erste Meldung erstellst
- ✅ Eigene Meldungen einsehen kannst
- ✅ Auf Meldungen antwortest

## Nächste Schritte

- Erfahre mehr über die [Verwaltung von Meldungen]({{< ref "02-meldungen-verwalten" >}})
- Lerne, wie [Meldekreise konfiguriert]({{< ref "03-meldekreise-verwalten" >}}) werden
- Verstehe das [Berechtigungskonzept]({{< ref "04-berechtigungskonzept" >}})
