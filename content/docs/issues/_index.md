---
title: "Meldungen"
description: "Meldungen, Reklamationen und Verbesserungsvorschläge erfassen"
weight: 35
tags:
  - "overview"
  - "manual"
  - "meldungen"
  - "meldekreise"
  - "reklamationen"
  - "cirs"
icon: "report_problem"
---


# Meldungen Benutzerhandbuch

Willkommen zum umfassenden Benutzerhandbuch für das Meldungen-Modul in ELIZA. Mit dem Meldungen-Modul kannst du strukturierte Meldungen erfassen, verwalten und bearbeiten – sei es für Verbesserungsvorschläge, Fehlerberichte, Reklamationen oder andere standardisierte Erfassungsprozesse.

## Über dieses Handbuch

Dieses Handbuch führt dich durch alle Funktionen des Meldungen-Moduls. Du lernst, wie du:

- Meldungen erstellst und verfolgst
- Meldekreise für verschiedene Zwecke einrichtest
- Status-Workflows effektiv nutzt
- Mit deinem Team zusammenarbeitest

## Kernkonzepte

Das Meldungen-Modul basiert auf zwei Hauptelementen:

### Meldekreise

Ein **Meldekreis** ist ein Container für zusammengehörige Meldungen. Er definiert:

- Wer Meldungen erstellen darf
- Wer Meldungen bearbeiten kann
- Welche Kategorien verfügbar sind
- Ob Meldungen anonym oder öffentlich erfasst werden können

**Beispiele für Meldekreise:**
- "Verbesserungsvorschläge" für interne Optimierungsideen
- "Kundenreklamationen" für externe Beschwerden
- "IT-Support" für technische Anfragen
- "Qualitätsmeldungen" für Qualitätsprobleme

### Meldungen

Eine **Meldung** ist ein einzelner Eintrag innerhalb eines Meldekreises. Sie enthält:

- Titel und Beschreibung des Anliegens
- Optionale Kategorisierung mit Labels
- Status zur Nachverfolgung (neu, in Prüfung, in Bearbeitung, erledigt)
- Kommentare und Dateien zur Dokumentation

---

## Kapitel-Übersicht

### [1. Erste Schritte](erste-schritte/)

**Einführung ins Meldungen-Modul**

Lerne die Grundlagen: Navigation, Dashboard-Übersicht und das Erstellen deiner ersten Meldung.

**Inhalte:**
- Zugang zum Meldungen-Modul
- Das Dashboard verstehen
- Deine erste Meldung erstellen
- Eigene Meldungen einsehen

**Zielgruppe:** Alle Benutzenden
**Lesezeit:** ~10 Minuten

---

### [2. Meldungen verwalten](meldungen-verwalten/)

**Meldungen erstellen, bearbeiten und abschliessen**

Detaillierte Anleitungen für alle Funktionen rund um Meldungen: von der Erstellung über die Bearbeitung bis zum Abschluss.

**Inhalte:**
- Meldung erstellen (mit/ohne Anmeldung)
- Meldungsdetails und Felder
- Meldungen bewerten, nach Stufe filtern und den Verlauf prüfen
- Status-Workflow verstehen
- Kommentare und Dateien hinzufügen
- Meldungen abonnieren (Favoriten-Stern)
- Meldungen zuweisen und mit Fristen versehen
- Meldungen zwischen Meldekreisen verschieben

**Zielgruppe:** Alle Benutzenden, Bearbeitende
**Lesezeit:** ~20 Minuten

---

### [3. Meldekreise verwalten](meldekreise-verwalten/)

**Meldekreise einrichten und konfigurieren**

Erfahre, wie du als Admin Meldekreise erstellst, konfigurierst und optimal für dein Team einrichtest.

**Inhalte:**
- Meldekreis erstellen
- Sichtbarkeit und Zugriffsrechte
- Kategorien (Labels) verwalten
- Eine Skala oder Matrix einrichten und die Bewertungsart wechseln
- Nummernkreise und Präfixe
- Öffentliche Formulare einrichten
- E-Mail-Benachrichtigungen konfigurieren (zwei Modi: alle Beteiligten oder Favoriten-Abo)
- Wissensdatenbank aktivieren
- Eigene Workflow-Status mit Kanban-Ansicht in der Meldekreis-Übersicht (von einem Meldungs-Admin in den Einstellungen aktivierbar)

**Zielgruppe:** Admins, Teamleitungen
**Lesezeit:** ~25 Minuten

---

### [4. Berechtigungskonzept](berechtigungskonzept/)

**Rollen, Rechte und Zugriffssteuerung**

Verstehe das mehrstufige Berechtigungssystem im Meldungen-Modul.

**Inhalte:**
- Systemgruppen (issue_users, issue_admin)
- Lokale Rollen (Admins, Team)
- Sichtbarkeitsstufen (normal, geschützt, vertraulich)
- Klassifizierung von Meldungen (öffentlich, vertraulich, geheim)
- Organisations-basierte Berechtigungen
- Zugriffsrechte für Bewertungen und deren Verlauf

**Zielgruppe:** Admins, Teamleitungen
**Lesezeit:** ~15 Minuten

---

### [5. Tipps und Tricks](tipps-und-tricks/)

**Best Practices und häufige Fragen**

Optimiere deine Arbeit mit dem Meldungen-Modul durch bewährte Vorgehensweisen und Lösungen für häufige Fragen.

**Inhalte:**
- Effiziente Meldungsbearbeitung
- Labels clever nutzen
- Beispiele für Hausdienst, IT-Support und CIRS
- Benachrichtigungen optimieren
- Häufige Probleme und Lösungen
- FAQ

**Zielgruppe:** Alle Benutzenden
**Lesezeit:** ~10 Minuten

---

### [6. REST API](rest-api/)

**Programmier-Schnittstelle für Automatisierung**

Integriere das Meldungen-Modul mit externen Systemen oder automatisiere Workflows über die REST API.

**Inhalte:**
- API-Endpunkte für Meldekreise, Kategorien und Meldungen
- Bewertungen abrufen und Änderungen sicher speichern
- Authentifizierung mit API-Token
- Kategorie-Farben (MaterializeCSS)
- Berechtigungen und Fehlerbehandlung
- Beispiel-Workflows

**Zielgruppe:** Entwicklung und Integration
**Lesezeit:** ~15 Minuten

---

### [7. CIRS einrichten und betreiben](cirs-einrichten-und-betreiben/)

Richte einen vertraulichen Meldekreis ein. Spiele eine anonyme Testmeldung von der ersten Prüfung bis zur Wirksamkeitskontrolle durch und gib die Erkenntnis als Wissensartikel frei.

**Zielgruppe:** CIRS-Verantwortliche und Stellvertretungen

---

## Zielgruppen

Je nach deiner Rolle empfehlen wir unterschiedliche Leseschwerpunkte:

| Rolle | Empfohlene Kapitel |
|-------|-------------------|
| **Neu in ELIZA** | Kapitel 1, 2, 5 |
| **Bearbeitung** | Kapitel 1-5 |
| **CIRS-Verantwortliche** | [Kapitel 7]({{< ref "07-cirs" >}}), danach Kapitel 3 und 4 |
| **Teamleitung** | Kapitel 1-5, besonders 3 und 4 |
| **Admin** | Alle Kapitel, besonders 3 und 4 |
| **Entwicklung und Integration** | Kapitel 6 (REST API) |

## Verwendete Konventionen

In diesem Handbuch verwenden wir folgende Konventionen:

- **Fett**: UI-Elemente und wichtige Begriffe
- `Code`: Technische Begriffe und Einstellungen
- > Blockquote: Tipps, Warnungen und wichtige Hinweise
- → : Navigation (z.B. Dashboard → Meldungen → Meldekreise)

## Feedback und Verbesserungen

Dieses Handbuch wird kontinuierlich verbessert. Wenn du Fehler findest oder Verbesserungsvorschläge hast, wende dich bitte an die Administration.

---

Letzte Aktualisierung am 28. Dezember 2026

**Viel Erfolg beim Arbeiten mit dem Meldungen-Modul!**
