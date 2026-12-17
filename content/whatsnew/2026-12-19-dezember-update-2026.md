---
title: "Dezember-Update"
emoji: "🚀"
date: "2026-12-19"
publishDate: "2026-12-17"
category: "Sammel-Updates"
modules: ["core", "dashboard", "timetracker", "organisation", "dms", "contracts", "streams", "forms", "issues", "help", "api"]
slug: "dezember-update-2026"
---



Die neue Navigation trennt offene Aufgaben von Mitteilungen. Auf einer Dokumentseite siehst du sofort, ob du unterschreiben musst. Neu kannst du News und Formulare in deiner Sprache lesen. Ausserdem bringt das Update die Zwei-Faktor-Anmeldung und regionale Feiertagskalender.

## Wo finde ich meine Aufgaben?

Öffne zum Beispiel eine Arbeitsanweisung, die du lesen und bestätigen sollst. Oben auf der Seite steht in der orangen Box **«Aufgaben für dich»**, was noch zu tun ist. Die blaue Zeile fasst Mitteilungen zur Kenntnisnahme zusammen. Mit «Alle … bestätigen» bestätigst du diese Hinweise. Eine verlangte Unterschrift oder Lesebestätigung erledigst du separat.

![Eine offene Lesebestätigung steht in der orangen Box, drei Mitteilungen stehen in der blauen Zeile.](/help/whatsnew/dezember_2026_aufgaben.svg "Schematische Ansicht – Offene Aufgaben und Mitteilungen zur Kenntnisnahme")

Auch die eingeklappte Seitenleiste zeigt unter jedem Symbol einen kurzen Namen. Der Klickpfad steht direkt über dem Inhalt. In der **Schnellsuche** wählst du links einen Bereich wie «Dokumente» und siehst rechts die passenden Treffer.

**Tipp:** Unter «Darstellung» in deinem Profil wählst du die Farben für deine Ansicht. Deine Wahl gilt nur für dich.

## Wie lese ich News und Formulare in meiner Sprache?

Dein Team veröffentlicht eine News auf Deutsch und du möchtest sie auf Französisch lesen? Öffne die News, klicke auf das Sprachsymbol **«Übersetzen»** und wähle «Französisch». ELIZA übersetzt Titel und Text. Mit **«Original anzeigen»** wechselst du zurück.

![Bei einer News öffnet das Sprachsymbol neben «Teilen» die Liste der verfügbaren Sprachen.](/help/whatsnew/dezember_2026_news.svg "Schematische Ansicht – Sprachwahl für eine News")

Beim Ausfüllen eines **Formulars** wählst du die Sprache oben rechts über «Sprache des Formulars». ELIZA übersetzt die Fragen, Hilfetexte und Antwortmöglichkeiten. Was du selbst eingibst, speichert ELIZA so, wie du es geschrieben hast.

![Eine Kursbewertung auf Französisch mit dem Link «Original anzeigen» über der Frage.](/help/whatsnew/dezember_2026_formular.svg "Schematische Ansicht – Formular in der gewählten Sprache")

Die Übersetzung wird mit KI erstellt. Massgeblich bleibt das Original. Welche Sprachen du wählen kannst, hängt von den Einstellungen deiner Organisation ab.

**Für die Einrichtung** braucht es ein aktives KI-Modell. Unter «Inhaltsübersetzung» in den ELIZA Einstellungen lassen sich News und Formulare getrennt freischalten. In der einzelnen Formularvorlage kannst du die Sprachwahl mit «Übersetzung beim Ausfüllen anbieten» ausschalten.

## Was ändert sich bei der Anmeldung?

**Dein aktuelles Passwort funktioniert weiter.** Für neue Passwörter gelten standardmässig mindestens zwölf Zeichen. Erfüllt dein Passwort die Regeln deiner Organisation nicht, erscheint nach der Anmeldung «Passwort erneuern». Wähle «Passwort jetzt ändern» oder gehe mit «Später» weiter. Im zweiten Fall erinnert dich ELIZA bei der nächsten Anmeldung erneut. Bei der Anmeldung mit Passkey oder Single Sign-on entfällt dieser Hinweis.

Die Administration kann die **Zwei-Faktor-Anmeldung** in den ELIZA Einstellungen unter «Administration» einschalten und festlegen, für wen sie Pflicht ist. Sobald sie für dich verfügbar ist, kannst du sie in deinem Profil einrichten. Scanne den QR-Code mit deiner Authenticator-App und bestätige die Einrichtung mit dem sechsstelligen Code.

![Nach dem Passwort gibst du den Code aus der Authenticator-App ein und wählst «Bestätigen».](/help/whatsnew/dezember_2026_anmeldung.svg "Schematische Ansicht – Anmeldung mit einem zweiten Faktor")

**Tipp:** Bewahre deine Wiederherstellungscodes an einem sicheren Ort getrennt vom Handy auf. So kannst du dich auch anmelden, wenn du das Gerät verlierst.

## Welche Feiertage gelten an meinem Standort?

Hat dein Betrieb beispielsweise zwei Standorte mit unterschiedlichen Feiertagen, kannst du in der Zeiterfassung für jeden Standort einen Kalender anlegen. Ein Feiertag ohne Kalender gilt für alle. Ein Feiertag mit Kalender zählt für die Personen, denen dieser Kalender im Anstellungsverhältnis zugeordnet ist. Abgeschlossene Monate bleiben unverändert.

Wenn du die Feiertage verwaltest, öffne **Zeiterfassung → Einstellungen → Öffentliche Feiertage → Feiertagskalender**. Erfasse die regionalen Feiertage und ordne den Kalender den passenden Anstellungsverhältnissen zu. Hinterlegst du ihn auch bei der Organisationseinheit, schlägt ihn ELIZA bei neuen Anstellungsverhältnissen vor.

![Die Spalte «Gilt für» zeigt, ob ein Feiertag für alle oder nur für den Standort Bern gilt.](/help/whatsnew/dezember_2026_feiertage.svg "Schematische Ansicht – Feiertage pro Standort")

**Tipp:** Prüfe ab dem Datum «gilt ab», ob du regionale Feiertage bereits als Abwesenheit erfasst hast. Vermeide doppelte Einträge.

## Weitere Verbesserungen

- **Dokumente.** Ist «Versionsvergleich in Textform» eingeschaltet, zeigt dir der Workflow die Textänderungen seit der letzten Freigabe. Je nach Berechtigung siehst du Ergänzungen grün unterstrichen und Streichungen rot durchgestrichen. Auch PowerPoint-Vorlagen können jetzt Angaben wie die Dokumentnummer automatisch übernehmen.
- **Verträge.** Filtere zum Beispiel nach Verträgen, die in den nächsten 90 Tagen enden. Du kannst die gefilterte Ansicht als Link teilen oder die Treffer nach Excel exportieren.
- **Formulare.** Aktiviere bei «Mehrzeiliger Text» die Option «Formatierung erlauben». Wer einen Ereignisbericht ausfüllt, kann die einzelnen Schritte nummerieren, wichtige Stellen hervorheben und Links einfügen. Die Formatierung bleibt in der Auswertung sowie in Word und PDF erhalten.
- **Meldungen.** Die Statistik eines Meldekreises berücksichtigt die eigenen Status deines Teams. Im Diagramm stehen sie in derselben Reihenfolge wie auf dem Board.
- **ELIZA Mobile.** Ist die App bei euch freigeschaltet, kannst du unter «Meine Meldungen» den Verlauf lesen, antworten und mit der passenden Berechtigung den Status ändern. Handbücher und Artikel im Bereich «Wissen» laden schneller.
- **Hilfe.** Unter «Was gibt’s Neues» findest du Beiträge über die Suche oder den Bereichsfilter. Ein blauer Streifen markiert ungelesene Beiträge. Mit «Ungelesen» zeigst du gezielt diese Beiträge an.

## REST API

Wenn du Prozesse über die Schnittstelle pflegst, kannst du Formularvorlagen mit einem Prozess oder einem einzelnen Prozessschritt verknüpfen und die Verbindung wieder lösen.

*Dein ELIZA-Team* 🐢
