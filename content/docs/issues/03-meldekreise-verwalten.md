---
title: "Meldekreise verwalten"
description: ""
weight: "3"
tags:
  - "meldekreise"
  - "konfiguration"
  - "labels"
  - "admin"
  - "einrichtung"
  - "bewertung"
  - "matrix"
  - "skala"
---


# Meldekreise verwalten

In diesem Kapitel lernst du, wie du als Admin Meldekreise erstellst, konfigurierst und optimal für dein Team einrichtest. Meldekreise sind die Grundlage für strukturierte Meldungserfassung.

## Meldekreis erstellen

### Voraussetzungen

Um Meldekreise erstellen zu können, benötigst du:
- Die Berechtigung **issues.add_tracker** (Gruppe **issue_admin**)

### Den Assistenten verwenden

1. Öffne **Meldungen → Meldekreise** und klicke auf **+ Meldekreis**.
2. Wähle eine Vorlage. Mit **Ohne Vorlage** legst du Grundlagen, Workflow und Zugriff selbst fest.
3. Prüfe unter **Grundlagen** den Titel, das Nummern-Präfix und die Beschreibung. Bei Support, Sales und KVP kannst du auch Sichtbarkeit und Klassifizierung wählen. Die Vorgaben sind **Geschützt** und **Vertraulich**.
4. Wähle unter **Meldeformular** das Standardformular oder lass ELIZA ein Online-Formular mit fünf Fragen erstellen. Die ersten beiden Fragen sind Pflichtfelder. Die erste Antwort wird zum Titel, die übrigen Antworten bilden die Beschreibung der Meldung.
5. Prüfe unter **Workflow** den Ablauf, die Bewertung, die Massnahmen und die Beispielkategorien. Passe unter **Portal** den Begrüssungstext und die Ansprechpersonen an.
6. Lege unter **Zugriff** Admins, Team und beteiligte Organisationseinheiten fest. Prüfe die Zusammenfassung und klicke auf **Meldekreis erstellen**. Teste den Zugang mit einem zweiten Konto.

Mit **Zurück** kannst du deine Eingaben überprüfen und ergänzen. Wenn du eine andere Vorlage wählst, beginnst du mit deren Vorgaben. Erst beim Abschluss erstellt ELIZA den Meldekreis und das gewählte Online-Formular.

### Welche Vorlage passt?

| Vorlage | Zweck | Voreinstellung |
|---|---|---|
| **CIRS** | Beinaheereignisse auswerten | Vertraulicher Meldekreis, geheime Meldungen, Risikomatrix und Massnahmen |
| **Support mit Triage** | Probleme nachvollziehen und Anfragen verteilen | Support-Workflow, Dringlichkeit und Wissensdatenbank |
| **Sales-Pipeline** | Verkaufschancen vom ersten Kontakt bis zum Abschluss verfolgen | Sales-Workflow, ohne Bewertung und Wissensdatenbank |
| **KVP · Verbesserungsvorschläge** | Ideen sammeln, umsetzen und prüfen | Klassischer Workflow mit Massnahmen |
| **KVP · Abweichungen** | Abweichungen von Vorgaben erfassen und korrigieren | Klassischer Workflow mit Dringlichkeit und Massnahmen |

Die eigenen Status für CIRS, Support und Sales stehen zur Verfügung, wenn du sie unter **Meldungen → Einstellungen** aktiviert hast. Andernfalls verwendet ELIZA die klassischen Status. Den Ablauf für CIRS findest du unter [CIRS einrichten und betreiben]({{< ref "07-cirs" >}}).

Für ein Online-Formular brauchst du das Modul **Formulare** und das Recht, einen vertraulichen Ordner oder darin eine Vorlage anzulegen. ELIZA aktiviert das Formular und verknüpft es mit dem Meldekreis. Bei einem neuen Ordner übernimmt ELIZA die ausgewählten Meldekreis-Admins. Prüfe bei einem bestehenden Ordner, wer Zugriff hat. Der Zugang ohne Anmeldung ist standardmässig ausgeschaltet.

### Zwei Beispiele für den kontinuierlichen Verbesserungsprozess (KVP)

- **Verbesserungsvorschläge** passen, wenn eine Idee den Alltag erleichtert. Auf einer Station schlägt das Team vor, die Übergabeliste nach offenen Aufgaben zu sortieren. Halte den heutigen Ablauf, die Änderung und das Erfolgskriterium fest. Weise die Massnahme zu und prüfe nach der Einführung, ob offene Aufgaben schneller auffallen.
- **Abweichungen** passen, wenn eine Vorgabe nicht eingehalten wurde. Bei einer Kontrolle fehlt der vorgeschriebene Prüfvermerk. Erfasse die Vorgabe, die Folgen und die Sofortmassnahme. Kläre die Ursache und prüfe bei der nächsten Kontrolle, ob die Korrektur wirkt.

## Grundeinstellungen

### Titel und Beschreibung

- **Titel**: Wähle einen eindeutigen, beschreibenden Namen
- **Beschreibung**: Erkläre den Zweck des Meldekreises für Benutzende

> **💡 Tipp:** Ein guter Titel hilft Benutzenden, den richtigen Meldekreis zu finden. Beispiele: "IT-Support", "Verbesserungsvorschläge", "Kundenreklamationen"

### Titelbild

Du kannst ein optionales Titelbild hochladen:

1. Klicke im Abschnitt **"Titelbild"** auf **"Datei auswählen"**
2. Wähle ein Bild (empfohlen: 400x200px)
3. Das Bild erscheint auf der Dashboard-Kachel und auf grösseren Bildschirmen auch im Portal.

### Massnahmen aktivieren

Öffne **Meldekreis bearbeiten**, wähle im Abschnitt **Massnahmen** die Option **Massnahmen aktivieren** und speichere. Die Option ist standardmässig ausgeschaltet. Du kannst sie unabhängig vom Portal und von der Bewertung verwenden.

1. Öffne eine Meldung im Kanban oder in der Detailansicht und wähle **Massnahme erfassen**.
2. Beschreibe den Auftrag so, dass die zuständige Person ihn ohne vertrauliche Angaben zur Meldung versteht. Wer eine Massnahme bearbeitet oder kontrolliert, kann sie im IKS auch ohne Zugriff auf die Meldung sehen.
3. Lege die Verantwortung, die Frist und die kontrollierende Person fest. Unter **Weitere Angaben** findest du unter anderem die zuständigen Funktionen.
4. Speichere die Massnahme. Die Karte im Kanban zeigt die Anzahl offener und überfälliger Massnahmen. Über **Massnahmen** im Meldekreis kannst du nach Aufträgen suchen und beispielsweise nach **Überfällig** filtern.

In der Meldung und im Kanban kannst du den Abschnitt **Massnahmen** über die Überschrift ein- und ausklappen. Das geht auch beim Bearbeiten einer Massnahme oder beim Erfassen einer Kontrolle. Deine Eingaben bleiben beim Einklappen erhalten. Klicke auf **Speichern**, bevor du die Meldung verlässt.

Wenn du eine Meldung mit offenen Massnahmen abschliesst, siehst du einen Hinweis. Du kannst die Massnahmen weiterhin bearbeiten. Das gilt auch für eigene Status, die als abgeschlossen gekennzeichnet sind.

Im Reiter **Massnahmen** kannst du nach Titel, Beschreibung, verantwortlicher Person oder Meldungsnummer suchen. Wähle **Alle**, **Offen**, **Überfällig** oder **Abgeschlossen**. Klicke auf den Titel, um die Massnahme zu öffnen. Mit **Bearbeiten** kannst du sie direkt im Dialog ändern. Nach dem Speichern aktualisieren sich die Treffer und Zähler. Deine Suche und der gewählte Filter bleiben erhalten. Über die Meldungsnummer gelangst du zur zugehörigen Meldung.

Die Spalte **Letzte Kontrolle** zeigt den Status und das Datum der jüngsten Kontrolle. Bei mehreren Kontrollen steht die Anzahl in Klammern. Klicke auf den Eintrag, um direkt zum Verlauf zu gelangen. Ein Strich bedeutet, dass noch keine Kontrolle vorliegt. Der Status der Massnahme steht separat in der Spalte **Status**.

#### Eine Kontrolle hinzufügen

1. Öffne die Massnahme über ihren Titel in der Übersicht oder in der Meldung. Unter **Kontrollen** findest du die bisherigen Einträge, den neuesten zuoberst.
2. Wähle **Kontrolle hinzufügen**. Trage das Datum und deinen Kommentar ein, wähle den Status und füge bei Bedarf Dateien hinzu. Verzichte auch in den Beilagen auf vertrauliche Falldetails. Wer die Massnahme im IKS sehen darf, kann auch ihre Kontrollen lesen.
3. Prüfe bei wiederkehrenden Massnahmen das Datum der nächsten Kontrolle. Wenn du die Kontrolle als **erledigt** speicherst, kann sich dadurch die Frist der Massnahme ändern.
4. Wähle **Speichern**. Die Kontrolle erscheint im Verlauf. **Abbrechen** verwirft die Eingaben.

Für die Erfassung brauchst du Zugriff auf die Meldung und die Massnahme. Du musst für die Umsetzung oder die Kontrolle zuständig sein, direkt oder über eine Funktion, oder im IKS Kontrollen hinzufügen dürfen. Archivierte Meldungen sind schreibgeschützt. Mit **Im IKS öffnen** kannst du bei entsprechender Berechtigung in einem neuen Tab zur Massnahme wechseln.

Wenn du die Option **Massnahmen aktivieren** ausschaltest, verschwinden die zusätzlichen Anzeigen im Meldekreis. Bestehende Massnahmen und Kontrollen bleiben im IKS erhalten.

### Portal für Mitarbeitende

Das Portal ist für bestehende und neue Meldekreise standardmässig ausgeschaltet. Ohne Portal bleibt die Wissensdatenbank intern.

Wenn das Portal aktiviert ist und du die Kachel eines freigegebenen Meldekreises siehst, öffnest du über den Titel das Portal. Hast du Zugriff auf das Kanban, öffnet sich wie gewohnt die Meldungsübersicht. Wähle dort **Portal**, um zur Ansicht für Mitarbeitende zu wechseln.

Über **Meldung erfassen** gelangst du zum passenden Formular. Stehen mehrere Formulare zur Verfügung, kannst du eines auswählen. Ohne passenden Erfassungsweg entfällt der Button. Der Zugriff auf das Portal gibt dir keine zusätzlichen Rechte an Meldungen.

Wenn du den Meldekreis bearbeiten darfst, kannst du seine Startseite einrichten.

1. Öffne **Meldekreis bearbeiten** und aktiviere im Abschnitt **Portal** die Option **Portal aktivieren**.
2. Erkläre unter **Beschreibung im Portal**, wann und wofür Mitarbeitende diesen Meldekreis nutzen können. Die interne Beschreibung bleibt separat.
3. Trage unter **Ansprechpersonen im Portal** je eine Person pro Zeile ein. Ergänze bei Bedarf die Funktion nach einem Komma, zum Beispiel «Nora Keller, Leitung CIRS».
4. Speichere und prüfe die Ansicht über **Portal**.

Für beide Portaltexte hast du dieselben Formatierungen wie für die Beschreibung des Meldekreises. Du kannst unter anderem Listen, Links, Bilder und Tabellen einfügen. Prüfe auch verlinkte Inhalte mit einem Mitarbeitendenkonto.

Wenn du **Portal aktivieren** ausschaltest und speicherst, funktionieren auch direkte Links zum Portal und zu seinen Artikeln nicht mehr. Beschreibung, Ansprechpersonen und bisherige Portalfreigaben bleiben gespeichert. Beim erneuten Aktivieren werden diese Freigaben wieder wirksam. Intern freigegebene Artikel bleiben intern.

Bei einem vertraulichen Meldekreis mit aktivierter Anzeige für alle sehen alle Personen mit Zugang zum Meldungsmodul diese Portalangaben. Wähle deshalb nur Informationen, die für diesen Kreis bestimmt sind.

### Formular-Beschreibung

Die Formular-Beschreibung wird im Meldungsformular angezeigt:

- Nutze sie für Hinweise zum Ausfüllen
- Erkläre, welche Informationen benötigt werden
- Formatierung mit einfachem Text

## Nummernkreise und Präfixe

### Nummern-Präfix

Definiere ein optionales Kürzel für Meldungsnummern:

| Einstellung | Beispiel-Meldungsnummer |
|-------------|------------------------|
| Kein Präfix | #1, #2, #3, ... |
| Präfix "BUG" | BUG-1, BUG-2, BUG-3, ... |
| Präfix "REK" | REK-1, REK-2, REK-3, ... |

**Vorteile von Präfixen:**
- Sofort erkennbar, zu welchem Meldekreis eine Meldung gehört
- Einfacher in E-Mails und Kommunikation zu referenzieren
- Professionelle Erscheinung

### Beginn des Nummernkreises

Du kannst festlegen, mit welcher Nummer die Meldungen beginnen sollen:

- **Standard**: 1 (erste Meldung = #1)
- **Benutzerdefiniert**: z.B. 1000 (erste Meldung = #1001)

> **💡 Tipp:** Ein hoher Startwert kann nützlich sein, wenn du von einem anderen System migrierst und die Nummerierung fortführen möchtest.

## Zugriffsrechte konfigurieren

### Sichtbarkeit

Die Sichtbarkeit bestimmt, wer den Meldekreis sehen kann:

| Sichtbarkeit | Beschreibung |
|--------------|-------------|
| **Normal** | Alle Benutzenden mit Meldungsmodul-Zugriff |
| **Geschützt** | Nur Admins, Team und beteiligte Organisationseinheiten |
| **Vertraulich** | Nur Admins und Team-Mitglieder |

> Geschützte und vertrauliche Meldekreise brauchen mindestens einen aktiven Admin. Nur eingetragene Admins können dort die Admin-Liste ändern. Regle die Nachfolge vor der Deaktivierung des letzten Admin-Kontos.

### Admins

Admins haben volle Kontrolle über den Meldekreis:

- Können den Meldekreis bearbeiten. Vertrauliche Meldekreise lassen sich nur archivieren
- Sehen alle Meldungen unabhängig von Klassifikation
- Können alle Meldungen bearbeiten
- Erhalten Benachrichtigungen bei neuen Meldungen

**Admins zuweisen:**
1. Im Feld **"Admins"** Benutzende auswählen
2. Mehrfachauswahl möglich
3. Nur Benutzende mit Meldungsmodul-Zugriff werden angezeigt

### Team

Team-Mitglieder können Meldungen bearbeiten:

- Können Meldungen einsehen und bearbeiten
- Können Kommentare hinzufügen
- Können als zuständige Person zugewiesen werden
- Brauchen bei vertraulichen Meldekreisen weitere Rechte für den einzelnen Fall. Die Teamrolle allein gewährt keinen Zugriff auf geheime Meldungen

**Team zuweisen:**
1. Im Feld **"Team"** Benutzende auswählen
2. Mehrfachauswahl möglich

### Beteiligte Organisationseinheiten

Bei geschützten Meldekreisen kannst du Organisationseinheiten zuweisen:

1. Im Feld **"Beteiligte Organisationseinheiten"** auswählen
2. Alle Benutzenden dieser Einheiten erhalten Zugriff
3. Option: **"Beteiligte Organisationseinheiten können Meldekreis-Übersicht sehen"**
   - Aktiviert: Können alle sichtbaren Meldungen einsehen
   - Deaktiviert: Können nur neue Meldungen erstellen

## Konfigurationsoptionen

### Dashboard-Anzeige

**Meldekreis auf der Startseite anzeigen**:
- Aktiviert: Für alle berechtigten Benutzenden im Dashboard sichtbar
- Deaktiviert: Die Kachel kann über andere Rechte wie die Zugehörigkeit zum Team, die Organisationseinheit oder das Melderecht weiterhin sichtbar sein

### Reihenfolge

Im Feld **"Reihenfolge"** kannst du eine Zahl eingeben:
- Niedrigere Zahlen erscheinen zuerst
- Gleiche Zahlen werden alphabetisch sortiert
- Leeres Feld = am Ende

### Öffentliches Formular

Aktiviere diese Option, um ein Formular ohne Anmeldung anzubieten:

1. Checkbox **"Öffentliches Formular"** aktivieren
2. Der Meldekreis erhält eine öffentliche URL
3. Externe Personen können Meldungen erstellen

**Zusätzliche Optionen bei öffentlichem Formular:**

- **Externe Beitragende erlauben**: Externe erhalten Link zum Nachverfolgen
- **Anonyme Meldungen erlauben**: Keine Kontaktdaten erforderlich

Im Kanban findest du unter **QR-Codes → QR-Code für das öffentliche Formular** die Web-Adresse. Prüfe den Link vor der Weitergabe ohne Anmeldung.

### Alle Benutzenden können neue Meldungen erstellen

Diese Option überschreibt die Sichtbarkeits-Einschränkungen:

- Aktiviert: Alle Benutzenden mit **add_issue**-Berechtigung können Meldungen erstellen
- Deaktiviert: Nur gemäss Sichtbarkeitseinstellung

> **💡 Tipp:** Nützlich für geschützte Meldekreise, bei denen alle melden können sollen, aber nur bestimmte Personen die Meldungen sehen dürfen.

### Initiale Klassifizierung

Bestimme die Standard-Vertraulichkeitsstufe für neue Meldungen:

| Klassifizierung | Beschreibung |
|-----------------|-------------|
| **Öffentlich** | Nach Prüfung für alle sichtbar (nur bei normaler Sichtbarkeit) |
| **Vertraulich** | Der Zugriff hängt auch von Meldekreis, Bearbeitungsstand und Beteiligung ab. |
| **Geheim** | Nur Meldekreis-Admins und Beitragende der Meldung können sie lesen. Das Erstellen allein gibt kein Leserecht. |

### Anonyme Meldungen erlauben

Im **Standardformular** können Meldende die Option **Anonyme Meldung** wählen. Dann verknüpft ELIZA das Benutzerkonto nicht mit der Meldung. Freiwillige Kontaktdaten und Angaben im Text können trotzdem Rückschlüsse auf Personen zulassen.

Beim **Online-Formular** aus dem Assistenten gilt die Einstellung der Formularvorlage. Bei anonymer Ausfüllung bleibt der Name verborgen. Wenn eine angemeldete Person den Fragebogen ausfüllt, bleibt ihr Konto technisch mit der Einreichung verknüpft.

## E-Mail-Benachrichtigungen

### Benachrichtigungs-E-Mail

Gib eine E-Mail-Adresse an, die bei allen Änderungen benachrichtigt wird:

- Feld: **"Benachrichtigungs E-Mail"**
- Diese Adresse erhält E-Mails bei:
  - Neuen Meldungen
  - Neuen Kommentaren (nur im Modus «Automatische E-Mails aktiviert»)
  - Statusänderungen

### Automatische Benachrichtigungen: Die zwei Modi

Der Schalter **«Alle Beteiligten automatisch benachrichtigen»** steuert, wer bei neuen Antworten automatisch benachrichtigt wird:

![Übersicht: Wer wird bei einer neuen Antwort benachrichtigt – die zwei Modi im Vergleich](/docs/issues/images/favoriten_benachrichtigungen.svg)

**Aktiviert (Standard):**

- Admins, alle Beitragenden und die Benachrichtigungs-E-Mail werden bei jeder Antwort informiert
- Zusätzlich werden alle mit Favoriten-Abo benachrichtigt

**Deaktiviert (Favoriten-Modus):**

- Bei Antworten werden nur noch die zugewiesene Person, explizit ausgewählte Personen und alle mit Favoriten-Abo benachrichtigt
- Admins und Beitragende erhalten keine automatischen Benachrichtigungen mehr – wer eine Meldung verfolgen will, markiert sie mit dem **Stern** als Favorit
- Admins werden weiterhin über **neue Meldungen** informiert

In beiden Modi gilt:

- Interne ELIZA-Benutzende erhalten Benachrichtigungen direkt im Dashboard (Glocke); direkte E-Mails gehen nur an externe Adressen
- Wer eine Antwort verfasst, wird nie selbst benachrichtigt
- Benutzende mit deaktivierter Einstellung «Benachrichtigungen per E-Mail erhalten» bekommen keine E-Mails, sehen die Benachrichtigungen aber im Dashboard

> **💡 Tipp:** Bei hohem Meldungsaufkommen lohnt sich der Favoriten-Modus: Deaktiviere den Schalter, damit sich jede Person per Stern selbst für die relevanten Meldungen anmeldet.

## Labels (Kategorien) verwalten

Mit Labels kannst du Meldungen nach Themen filtern. Im Schritt **Workflow** siehst du, welche Labels zur gewählten Vorlage gehören. Lässt du **Beispielkategorien anlegen** aktiviert, erhält der neue Meldekreis vier einzelne Labels und zwei Gruppen mit je drei Werten. Deaktiviere die Option, wenn du mit einer leeren Liste starten möchtest.

### Labels erstellen

1. Öffne im Meldekreis den Tab **Kategorien**.
2. Klicke auf **+ Kategorie**.
3. Gib einen Titel ein, zum Beispiel `Hardware`.
4. Wähle eine Farbe und speichere die Kategorie.

### Labels gruppieren

Trenne im Titel die Gruppe und den Wert mit einem Doppelpunkt. Im Support gehören etwa `Priorität:Hoch`, `Priorität:Mittel` und `Priorität:Niedrig` zur gleichen Gruppe. Mit `Bereich:IT` gibst du zusätzlich an, welches Team zuständig ist.

Möchtest du einen weiteren Bereich ergänzen? Erstelle eine Kategorie mit dem Titel `Bereich:Logistik`. Verwende für alle Werte dieselbe Schreibweise vor dem Doppelpunkt.

### Labels bearbeiten

1. Klicke auf das Label in der Übersicht
2. Ändere Titel oder Farbe
3. Speichere

### Labels löschen

1. Klicke auf das Label in der Übersicht
2. Klicke auf **"Löschen"**
3. Bestätige die Löschung

> **⚠️ Wichtig:** Wenn du ein Label löschst, wird es von allen Meldungen entfernt, die dieses Label hatten.

## Wissensdatenbank

Die Wissensdatenbank ermöglicht es, Wissen aus gelösten Meldungen zu dokumentieren.

### Wissensdatenbank aktivieren

1. Checkbox **"Wissensdatenbank aktivieren"** setzen
2. Speichere den Meldekreis

### Wissensartikel erstellen

Wenn du den Meldekreis bearbeiten und Meldungen hinzufügen darfst, wähle **Wissensdatenbank → + Wissensartikel**. Du kannst dort folgende Schritte ausführen.

1. Wissensartikel manuell erstellen
2. Frage und Antwort formulieren
3. Mit gelösten Meldungen verknüpfen

**Automatische Erstellung:**
Wenn aktiviert, kann das System beim Abschliessen einer Meldung automatisch einen Wissensartikel-Entwurf erstellen.

### Wissensartikel-Workflow

| Status | Bedeutung |
|--------|-----------|
| **Entwurf** | Noch in Bearbeitung |
| **Zur Prüfung** | Wartet auf Review |
| **Geprüft** | Review abgeschlossen |
| **Freigegeben** | Im Meldekreis lesbar. Das zusätzliche Kennzeichen **Portal** zeigt, ob der Beitrag auch für die Personen mit Zugriff auf die Kachel freigegeben ist. |

### Wissensartikel im Portal lesen

Wenn Portal und Wissensdatenbank aktiv sind und mindestens ein Beitrag für das Portal freigegeben ist, siehst du die drei neuesten Beiträge. Über **Alle anzeigen** findest du die weiteren Beiträge. Du kannst nach einem Begriff suchen und gleichzeitig nach einer Kategorie filtern. Öffne eine Karte, um den ganzen Artikel zu lesen. **Zurück zur Übersicht** behält deine Filter bei.

Mit der globalen Schnellsuche und der erweiterten Suche findest du ebenfalls die für dich im Portal freigegebenen Artikel. Klicke auf den Treffer, um den ganzen Beitrag im zugehörigen Meldekreis zu lesen. Die Suche unter **Wissensartikel** im Portal beschränkt sich auf diesen Meldekreis.

### Wissensartikel im Portal freigeben

Wenn du den Meldekreis bearbeiten darfst und das Portal aktiviert ist, kannst du einen Artikel veröffentlichen.

1. Öffne den Entwurf, wähle passende Kategorien aus dem Meldekreis und speichere ihn.
2. Prüfe Frage, Antwort und Kategorien. Entferne vertrauliche Angaben und alle Hinweise, die Rückschlüsse auf beteiligte Personen erlauben.
3. Wähle in der Wissensdatenbank **Im Portal freigeben** und bestätige die Freigabe. Alle Personen mit Zugriff auf die Kachel können nun den Artikel und die gewählten Kategorien lesen. Die verknüpften Meldungen bleiben geschützt.

Mit **Artikel auf Entwurf setzen** ziehst du einen Beitrag zurück. Auch ein gespeicherter Link öffnet ihn dann nicht mehr. Bereits vor Einführung des Portals intern freigegebene Artikel bleiben intern. Um einen solchen Beitrag im Portal zu veröffentlichen, setze ihn auf Entwurf, prüfe ihn und gib ihn ausdrücklich für das Portal frei.

## Zeiterfassung

Wenn das Zeiterfassungsmodul aktiviert ist, kannst du Zeiterfassung für Meldungen einrichten:

### Zeiterfassung aktivieren

1. Checkbox **"Zeiterfassung aktivieren"** setzen
2. Optional: Standard-Projektaufgabe auswählen
3. Optional: Standard-Arbeitszeit-Typ auswählen
4. Speichere

Benutzende können dann beim Bearbeiten von Meldungen Arbeitszeit erfassen.

## Bewertung einrichten

Wenn du den Meldekreis bearbeiten darfst, kannst du eine Bewertung einrichten. Die Einstellung gilt nur für diesen Meldekreis.

- **Erstmals einrichten oder wieder aktivieren** – Öffne im Kanban das Drei-Punkte-Menü beim Namen des Meldekreises und wähle **Bewertung**.
- **Bestehende Bewertung ändern** – Öffne den Reiter **Bewertung** und klicke rechts neben der Auswertung auf das Zahnrad.

Der Reiter erscheint, sobald eine Skala oder Matrix aktiv ist und du Meldungen ansehen darfst. Das Drei-Punkte-Menü bleibt auch ohne aktive Bewertung verfügbar.

| Bewertungsart | Wann passt sie? |
|---|---|
| **Keine Bewertung** | Dein Team arbeitet ohne Einstufung. Das ist die Voreinstellung. |
| **Einfache Skala** | Dein Team beantwortet eine Frage, etwa «Wie dringend ist die Anfrage?» |
| **Matrix** | Dein Team kombiniert zwei Einschätzungen. Du legst für jede Kombination die resultierende Stufe fest. |

### Stufen und Farben festlegen

1. Wähle unter **Bewertungsart** die einfache Skala oder die Matrix.
2. Gib unter **Bezeichnung** den Namen ein, der später auf den Karten und im Filter erscheint.
3. Ordne unter **Stufen** zwei bis zehn Stufen von der niedrigsten zur höchsten. Gib jeder Stufe einen eindeutigen Namen und eine Farbe.
4. Mit **Stufe hinzufügen** und **Letzte Stufe entfernen** passt du die Anzahl an.
5. Bei einer Skala prüfst du die Vorschau und klickst auf **Speichern**. Bei einer Matrix legst du zuerst die beiden Achsen fest.

### Eine Matrix für Risiken einrichten

Unter **Spalten** und **Zeilen** gibst du jeweils eine Bezeichnung ein. Wähle bei **Anzahl Werte** je Achse zwei bis fünf Werte. Benenne jeden Wert innerhalb der Achse eindeutig.

In der Vorlage **Risiko** stehen die Spalten für die Wiederholungswahrscheinlichkeit und die Zeilen für das Schadenspotenzial. Wähle in der **Vorschau** für jedes Feld die passende Stufe. Klicke anschliessend auf **Speichern**.

![In der Risikomatrix ergibt die Spalte Möglich zusammen mit der Zeile Hoch die Stufe Hoch.](/docs/issues/images/bewertung_matrix.svg "Stufen in der Matrix zuordnen")

Teste die Zuordnung an einer Meldung. In der Vorlage ergeben **Möglich** und **Hoch** die Stufe **Hoch**. Bei **Selten** und demselben Schadenspotenzial ergibt sich **Mittel**.

### Was passiert mit bestehenden Bewertungen?

- **Namen oder Farben ändern** aktualisiert bei gleicher Einteilung auch die Anzeige bestehender Bewertungen. Im Verlauf bleiben die ursprünglichen Angaben erhalten.
- **Eine Matrix neu zuordnen** ändert frühere Ergebnisse nicht rückwirkend. Du kannst eine Meldung mit der neuen Zuordnung erneut bewerten.
- **Zwischen Skala und Matrix wechseln** setzt alle Meldungen auf **Unbewertet**. Bisherige Einträge bleiben im Verlauf. Bestätige den Wechsel im Kontrollkästchen und klicke auf **Speichern**. Auch beim Zurückwechseln musst du neu bewerten.
- **Keine Bewertung** blendet die Bewertung und den Filter aus. Aktivierst du dieselbe Art wieder, bleiben die bisherigen Einstufungen erhalten.

## Eigene Workflow-Status

> **Standardmässig deaktiviert**: Diese Funktion ist standardmässig ausgeschaltet. Ein Meldungs-Admin aktiviert sie unter **Meldungen → Einstellungen → Benutzerdefinierte Workflow-Status**. Bestehende Meldekreise mit klassischen Status bleiben unverändert.

Statt der klassischen sieben Status (Neu, In Prüfung, Akzeptiert, …) kannst du **pro Meldekreis** eigene Workflow-Status definieren — mit eigener Bezeichnung, Farbe, Icon und gestufter Sichtbarkeit. Sobald mindestens ein Custom-Status angelegt ist, zeigt die **Meldekreis-Übersicht** die Meldungen automatisch als Kanban mit Drag & Drop zwischen den Status-Spalten — eine separate Board-Ansicht ist nicht nötig.

![Kanban-Ansicht der Meldekreis-Übersicht mit Custom Workflow-Status](/docs/issues/images/kanban_custom_states.svg)

### Status anlegen

1. Öffne den Meldekreis und klicke in der Tab-Navigation auf **Workflow** (Zeitleiste-Icon)
2. Klicke auf **Status hinzufügen**
3. Felder ausfüllen:
   - **Bezeichnung**: Anzeigename, z. B. "Anfrage erhalten"
   - **Slug**: interner Bezeichner, z. B. "anfrage" (eindeutig pro Meldekreis)
   - **Farbe**: MaterializeCSS-Farbklasse (z. B. blue lighten-2, green)
   - **Icon** (optional): Material-Icon zur visuellen Unterscheidung
   - **Startstatus**: wird neuen Meldungen automatisch zugewiesen (genau ein Status pro Meldekreis)
   - **Abgeschlossen**: Meldungen in diesem Status zählen nicht mehr als offen
   - **Sichtbarkeit**: siehe Tabelle unten
4. **Speichern**

Die Reihenfolge passt du anschliessend per Drag & Drop am Punktraster-Symbol an — sie bestimmt die Spalten auf dem Kanban-Board.

![Workflow-Editor mit Custom Workflow-Status](/docs/issues/images/workflow_editor.svg)

### Sichtbarkeitsstufen

Jeder Status hat eine eigene Sichtbarkeitsstufe — ideal für Triage-Phasen:

| Stufe | Wer sieht Meldungen in diesem Status? |
|-------|---------------------------------------|
| **Alle Teammitglieder** | Jede berechtigte Person sieht die Meldung (Standard) |
| **Nur Tracker-Admins** | Nur Admins — perfekt für Triage, bevor das Team eingebunden wird |
| **Admins + zuständige Person** | Nur die zugewiesene Person und Admins sehen die Meldung |

### Kanban-Ansicht nutzen

Sobald mindestens ein Custom-Status existiert, zeigt die **Meldekreis-Übersicht** die Meldungen automatisch als Kanban mit den Status als Spalten — kein separates Board und keine zusätzliche Tab-Navigation:

1. Jede Meldung erscheint als Karte in der Spalte ihres aktuellen Status
2. Ziehe eine Karte in eine andere Spalte, um den Status zu wechseln
3. Ein Modal bestätigt den Statuswechsel und erlaubt einen optionalen Kommentar — auch als interner Kommentar
4. Die Änderung wird gespeichert und als System-Kommentar (`Status geändert: X → Y`) im Verlauf der Meldung dokumentiert

### Vorlagen im Assistenten

Mit **Support mit Triage** oder **Sales-Pipeline** ist der passende Workflow im Schritt **Workflow** vorausgewählt, wenn eigene Status aktiviert sind. Du kannst auch den klassischen Ablauf wählen. Eigene Status kannst du anschliessend im Workflow-Editor anpassen.

### Beispiel: Sales-Pipeline

| Position | Status | Farbe | Markierung |
|----------|--------|-------|------------|
| 1 | Anfrage | Grau | Startstatus |
| 2 | Qualifiziert | Hellblau | |
| 3 | Präsentation | Blau | |
| 4 | Angebot gesendet | Hellorange | |
| 5 | Verhandlung | Orange | |
| 6 | Mündliche Zusage | Hellgrün | |
| 7 | Auftrag gewonnen | Grün | abgeschlossen |
| 8 | Verloren | Rot | abgeschlossen |

### Beispiel: Support mit Triage

| Position | Status | Sichtbarkeit | Beschreibung |
|----------|--------|--------------|--------------|
| 1 | Eingegangen | Nur Admins | Triage-Phase |
| 2 | Triagiert | Admins + zuständige Person | |
| 3 | In Bearbeitung | Alle | Team sieht es ab hier |
| 4 | Warte auf Kunde | Alle | |
| 5 | Gelöst | Alle | abgeschlossen |
| 6 | Abgelehnt | Alle | abgeschlossen |

### Status löschen

Wenn du einen Status löschst, wirst du gefragt, in welchen anderen Status die zugehörigen Meldungen umgeordnet werden sollen — keine Meldung geht verloren.

> **💡 Tipp:** Solange du keine eigenen Status anlegst, läuft alles wie bisher mit den klassischen Status weiter. Bestehende Meldekreise sind also nicht betroffen, wenn die Funktion freigeschaltet wird.

## Chatbot-Integration

Du kannst einen Chatbot-Template für den Meldekreis hinterlegen:

1. Im Abschnitt **"Chatbot"** ein Bot-Template auswählen
2. Der Bot kann bei der Meldungserfassung unterstützen
3. Speichere

## Meldekreis bearbeiten

### Grunddaten ändern

1. Öffne den Meldekreis
2. Klicke auf **"Bearbeiten"** (Stift-Icon)
3. Ändere die gewünschten Einstellungen
4. Speichere

### Sichtbarkeit ändern

**Achtung bei Sichtbarkeitsänderungen:**

- Von **normal** zu **geschützt**: Meldungen werden für allgemeine Benutzende unsichtbar
- Von **normal/geschützt** zu **vertraulich**: Nur noch Admins und Team sehen den Meldekreis
- **Vertraulich** kann nicht mehr geändert werden (Sicherheitsmassnahme)

> **⚠️ Wichtig:** Prüfe vor einer Sichtbarkeitsänderung, ob alle relevanten Personen als Admin oder Team eingetragen sind.

## Meldekreis archivieren

Wird ein Meldekreis nicht mehr gebraucht, archivierst du ihn, statt ihn zu löschen. Meldungen, Historien, Kommentare und Anhänge bleiben erhalten.

### Voraussetzungen

- Du bist Admin des Meldekreises oder hast die Berechtigung **issues.change_tracker**

### Vorgehensweise

1. Öffne den Meldekreis
2. Klicke im Drei-Punkte-Menü auf **"Meldekreis archivieren"**. Denselben Button findest du auch oben rechts auf der Seite **"Meldekreis bearbeiten"**
3. Prüfe die Angaben: Die Seite zeigt, wie viele abgeschlossene und wie viele offene Meldungen mitarchiviert werden
4. Sind noch Meldungen offen, bestätige mit dem Häkchen, dass sie ebenfalls archiviert werden
5. Klicke auf **"Meldekreis archivieren"**

### Was beim Archivieren passiert

- Der Meldekreis nimmt keine neuen Meldungen mehr an, auch nicht über öffentliche Formulare
- Er verschwindet aus der Übersicht der Meldekreise
- Alle Meldungen des Meldekreises werden mitarchiviert und fallen damit aus Listen, Fristen und Benachrichtigungen
- Wer eine Meldung nur erfasst hat, sieht sie danach nicht mehr

> **💡 Tipp:** Archivierte Meldekreise findest du in der Übersicht unter **"Archiviert"**. Der Filter erscheint, sobald es einen archivierten Meldekreis gibt, den du sehen darfst.

### Meldekreis reaktivieren

1. Öffne den archivierten Meldekreis über den Filter **"Archiviert"**
2. Klicke im Hinweis oben auf **"Meldekreis reaktivieren"** oder oben rechts auf der Seite **"Meldekreis bearbeiten"**

Beim Reaktivieren kommen genau die Meldungen zurück, die mit dem Meldekreis archiviert wurden. Meldungen, die schon vorher einzeln archiviert waren, bleiben archiviert.

## Meldekreis löschen

### Voraussetzungen

- Du siehst den Meldekreis und hast die Berechtigung **issues.delete_tracker** oder bist Admin dieses Meldekreises
- Vertrauliche Meldekreise können von niemandem gelöscht werden

### Vorgehensweise

1. Öffne den Meldekreis
2. Klicke auf **"Löschen"**
3. Die Seite bietet zuerst **Archivieren** an: Meldungen, Kommentare und Anhänge bleiben erhalten, und du kannst den Meldekreis später reaktivieren
4. Willst du endgültig löschen, klappe unter **Endgültig löschen** auf, was mitgelöscht wird (Meldungen, Kommentare, Kategorien, Wissensartikel …), setze das Häkchen und klicke auf **"Endgültig löschen"**

Meldungen, die du nicht öffnen darfst, erscheinen nur als Anzahl und werden ebenfalls gelöscht. Personen und Organisationseinheiten bleiben erhalten, nur ihre Zuweisung zum Meldekreis fällt weg.

> **⚠️ Wichtig:** Beim Löschen eines Meldekreises werden **alle Meldungen** in diesem Meldekreis ebenfalls gelöscht! Diese Aktion kann nicht rückgängig gemacht werden.

## QR-Codes für Meldekreise

Für Meldekreise mit öffentlichem Formular können QR-Codes erstellt werden:

1. Öffne den Meldekreis
2. Klicke auf **"QR-Codes"**
3. Wähle **QR-Code für das öffentliche Formular** und prüfe die Web-Adresse ohne Anmeldung. Der interne QR-Code führt zu einem anderen Zugang.
4. Drucke den QR-Code für Flyer, Aushänge oder Visitenkarten

## Best Practices

### ✅ Empfehlungen

- **Klare Benennung**: Eindeutige, beschreibende Namen wählen
- **Beschreibungen nutzen**: Erkläre den Zweck des Meldekreises
- **Sichtbarkeit passend wählen**: Nicht alles muss "normal" sein
- **Labels vorbereiten**: Definiere Labels vor dem Start
- **Admins definieren**: Mindestens 2 Admins für Vertretung
- **Benachrichtigungen konfigurieren**: E-Mail-Adresse für zentrale Überwachung

### ❌ Fehler vermeiden

- Vertrauliche Meldekreise ohne Admin erstellen
- Zu viele Meldekreise für ähnliche Zwecke
- Labels nachträglich ohne System einführen
- Öffentliche Formulare ohne Prüfung der Zugangs- und Benachrichtigungseinstellungen

## Zusammenfassung

Du hast gelernt, wie du:

- ✅ Meldekreise erstellst und konfigurierst
- ✅ Sichtbarkeit und Zugriffsrechte einstellst
- ✅ Labels für Kategorisierung verwaltest
- ✅ Öffentliche Formulare einrichtest
- ✅ E-Mail-Benachrichtigungen konfigurierst
- ✅ Wissensdatenbank und Zeiterfassung aktivierst

## Nächste Schritte

- Verstehe das detaillierte [Berechtigungskonzept]({{< ref "04-berechtigungskonzept" >}})
- Lerne [Tipps und Tricks]({{< ref "05-tipps-tricks" >}}) für effizientes Arbeiten
