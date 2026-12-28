---
title: "CIRS einrichten und betreiben"
description: "Vom vertraulichen Meldekreis über die Testmeldung bis zur Wirksamkeitskontrolle und zum Wissensartikel."
weight: "7"
tags:
  - "cirs"
  - "beinaheereignisse"
  - "triage"
  - "portal"
  - "risikomatrix"
  - "massnahmen"
  - "wissensartikel"
---


# CIRS einrichten und betreiben

Ein Critical Incident Reporting System (CIRS) hilft deinem Team, aus kritischen Situationen zu lernen. Hier richtest du im Modul **Meldungen** einen Meldekreis für Beinaheereignisse ein. Du prüfst die Zugriffe und spielst einen Fall bis zur Rückmeldung an die Mitarbeitenden durch.

**Beispiel aus dem Akutspital** – Beim Drucken der Übergabeliste auf einer Bettenstation rutscht ein ausstehender Rückruf des Labors auf die zweite Seite. Die erste Seite wirkt vollständig. Erst beim Abgleich mit der digitalen Liste bemerkt der Spätdienst den offenen Punkt.

## 1. Den Pilotbetrieb vorbereiten

Lege mit deinem Team fest, welche Beobachtungen ins CIRS gehören und wie Mitarbeitende dringende Anliegen direkt melden. Vereinbare, wer den Eingang wann prüft, wer bei Abwesenheit übernimmt und wer Erkenntnisse zur Veröffentlichung gegenliest.

Du brauchst Zugang zu **Meldungen** und das Recht, Meldekreise anzulegen. Lass dir bei Bedarf von der ELIZA-Administration helfen. Bereite ein zweites Konto mit den üblichen Rechten der Mitarbeitenden vor. Verwende für den Probelauf ausschliesslich erfundene Angaben.

## 2. Die Vorlage CIRS verwenden

1. Öffne **Meldungen → Meldekreise → + Meldekreis**. Wähle die Vorlage **CIRS** und klicke auf **Weiter**.
2. Trage unter **Grundlagen** den Titel «CIRS Akutklinik», das **Nummern-Präfix** «AK» und den Zweck ein. Die Vorlage legt **Vertraulich** für den Meldekreis und **Geheim** für neue Meldungen fest.
3. Wähle unter **Meldeformular** die Option **Online-Formular in neuem vertraulichem Ordner**. Lass **Anonyme Meldungen erlauben** eingeschaltet und **Ohne Anmeldung ausfüllbar** für den internen Pilotbetrieb ausgeschaltet.
4. Verwende unter **Workflow** den **CIRS / Massnahmen-Workflow**, sofern eigene Status aktiviert sind. Sonst nutzt du den klassischen Workflow. Wähle **Risikomatrix** und lass **Massnahmen aktivieren** und **Beispielkategorien anlegen** eingeschaltet. In der Vorschau siehst du, wie du später zum Beispiel eine Meldung zur **Übergabe** mit `Bereich:Station` und `Ursache:Kommunikation` kennzeichnen kannst.
5. Lass unter **Portal** das Portal und die Wissensdatenbank aktiviert. Beschreibe den Meldeanlass und trage pro Zeile eine Ansprechperson mit optionaler Funktion ein, zum Beispiel «Fachstelle Qualität, Erstberatung».
6. Prüfe unter **Zugriff** die Zusammenfassung. Trage dich und deine Stellvertretung als **Meldekreis-Admins** ein. Wähle für den Test die beteiligte Organisationseinheit und lass die beiden Optionen für alle ausgeschaltet. Klicke auf **Meldekreis erstellen**.

![Schritt Meldeformular mit fünf Fragen und Zugang für angemeldete Personen.](/docs/issues/images/cirs_zugriff.png "Der Assistent erstellt und verknüpft den Fragebogen beim Abschluss.")

**Vertraulich** begrenzt das Kanban auf Admins und Team. Du kannst diesen Schutz später nicht zurücknehmen und den Meldekreis nur archivieren. Nutze zum Ausprobieren eine Testumgebung.

**Geheim** schützt den einzelnen Fall. Nur Meldekreis-Admins und die Beitragenden dieses Falls können ihn lesen. Nur die Admins können ihn bearbeiten. Die Teammitgliedschaft oder das Erstellen allein gewährt keinen Einblick.

## 3. Den Meldeweg prüfen

Öffne **Formulare → CIRS Akutklinik** und dort die gleichnamige aktive Vorlage. Unter **Formularaktionen** findest du bereits **Meldung erstellen**. Prüfe den Auslöser **Abgeschlossen** und das Ziel **CIRS Akutklinik**. Lege keine zweite Aktion für denselben Fall an. Der Kurztitel wird zum Titel der Meldung. Die übrigen Antworten bilden die Beschreibung. Prüfe diese Zuordnung erneut, wenn du Fragen umbenennst.

- **Berechtigungen.** Für den Fragebogen brauchst du das aktive Modul **Formulare**, ein als Meldekreis-Admin wählbares Konto und das Recht, einen vertraulichen Ordner oder darin eine Vorlage anzulegen. Im neuen Ordner sind die Meldekreis-Admins als Ordner-Admins eingetragen. Bei einem bestehenden Ordner bleiben die bisherigen Rechte erhalten. Prüfe die Rechte der Stellvertretung separat.
- **Auswertung.** Bitte deine Stellvertretung, die Auswertung mit ihrem eigenen Konto zu öffnen. Ihr braucht beide Bearbeitungsrechte an der Vorlage und einen Admin-Eintrag im CIRS-Meldekreis. Prüft bei mehreren Ziel-Meldekreisen die [Berechtigungen für Meldeformulare]({{< ref "04-berechtigungskonzept" >}}).
- **Anonyme Eingabe.** Im anonymen Online-Formular bleibt der Name verborgen. Bei angemeldeten Personen bleibt das Konto technisch mit der Einreichung verknüpft. Erkläre diesen Unterschied vor dem Start.
- **Zugang.** Der Assistent aktiviert im Meldekreis **Nur Formulare zum Hinzufügen**. Das öffentliche Standardformular bleibt ausgeschaltet. Wenn du **Ohne Anmeldung ausfüllbar** wählst, kann jede Person mit dem Link den Fragebogen einreichen. Prüfe an der Vorlage **Öffentlich ausfüllbar** und **Anonyme Ausfüllung erlauben**. Für die automatische Meldung ohne Anmeldung braucht ELIZA ein aktives Superuser-Konto als technischen Autor. Teste den Link in einem privaten Browserfenster.
- **Standardformular als Alternative.** Wähle in Schritt 3 **Standardformular des Meldekreises**. ELIZA legt dann keine Vorlage an. Bei aktivierter anonymer Eingabe wählen Meldende im Standardformular **Anonyme Meldung**. Den Link für den öffentlichen Zugang findest du nach der Freigabe unter **QR-Codes**.

Prüfe unter **Meldekreis bearbeiten** die **Benachrichtigungs-E-Mail** und **Alle Beteiligten automatisch benachrichtigen**. Auch bei geheimen Fällen können Antworten im Volltext an die hinterlegte Adresse gehen. Vermeide breite Verteiler. Prüfe auch den Zugriff auf die Formularantworten. Mehr dazu unter [Formularaktionen]({{< ref "09-formular-actions" >}}).

## 4. Portal und Lernprozess prüfen

1. Öffne im Kanban **Portal**. Für Anpassungen findest du unter **Meldekreis bearbeiten** die **Beschreibung im Portal** und die **Ansprechpersonen im Portal**. Beide Felder unterstützen Formatierungen, Bilder, Links und Tabellen. Lass interne Falldetails weg.
2. Prüfe die Kachel mit einem Testkonto aus der beteiligten Organisationseinheit. Die Anzeige für alle mit Modulzugang und das Melderecht sind getrennte Einstellungen. Prüfe beide, bevor du den Pilotbetrieb ausweitest.
3. Öffne im Meldekreis **Bewertung** und klicke rechts neben der Heatmap auf das Zahnrad. Prüfe Stufen, beide Achsen und die Zuordnungen der vorbereiteten Matrix. Speichere allfällige Änderungen.

![Portal des Meldekreises mit Erfassung und Ansprechpersonen.](/docs/issues/images/cirs_portal.png "Ansicht für Mitarbeitende")

## 5. Die erste Meldung prüfen und bewerten

1. Wähle im Portal als Testperson **Meldung erfassen**. Trage als **Kurztitel** «Rückruf des Labors auf Seite zwei übersehen» ein. Beschreibe unter **Was ist passiert?** den Beispielfall. Ergänze den Ausgang, den hilfreichen Abgleich und die Idee, alle Seiten zu nummerieren. Wähle **Formular abschliessen**.
2. Prüfe als Admin im Kanban unter **Meldung eingegangen** (klassisch **Neu**), ob genau eine geheime Meldung eingegangen ist. Vergleiche Titel, Antworten, Anzeige der meldenden Person und Empfänger der Benachrichtigungen. Notiere die angezeigte Nummer für den Test.
3. Öffne **Antworten** und wähle unter **Aktion** den nächsten Status. Kläre mit dem Pflegeteam, warum es die zweite Seite übersehen hat. Im Beispiel endet die erste Seite mit einer vollständigen Zeile. Die Gesamtseitenzahl fehlt. Prüfe vor einer Zuweisung über **Antworten → Neue Zuständigkeit**, wer den Fall lesen darf. Beim Speichern wird die zugewiesene Person als Beitragende hinzugefügt.
4. Öffne in der Meldung **Risiko**. Wähle in der Beispielmatrix **Möglich** und **Hoch**, dann **Bewertung speichern**. Das ergibt **Hoch**. Vereinbart eure tatsächliche Einstufung im Team. Der Bearbeitungsstatus bleibt separat. Frühere Einschätzungen findest du im **Verlauf**.

Wenn du den Meldekreis bearbeiten und Meldungen ansehen darfst, findest du die Heatmap unter **Bewertung**. Fehlt der Reiter, prüfe, ob die [Matrix eingerichtet ist]({{< ref "03-meldekreise-verwalten" >}}). Klicke auf eine Zahl. Die zugehörigen Meldungen erscheinen direkt unter der Heatmap. Klicke auf den Titel einer Meldung, um sie im Dialog zu prüfen. Prüfe im Kanban mit dem Filter **Unbewertet**, welche Fälle noch eine Bewertung brauchen. Weitere Einzelheiten findest du unter [Meldungen verwalten]({{< ref "02-meldungen-verwalten" >}}).

## 6. Eine Änderung umsetzen und kontrollieren

1. Wähle in der Meldung **Massnahme erfassen**. Vergib den Auftrag «Seitenzahl auf der Übergabeliste ergänzen». Lege Verantwortung, Frist und kontrollierende Person fest. Speichere die Massnahme.
2. Vereinbart ein überprüfbares Ziel. Die Fusszeile soll auf jedem Blatt die aktuelle Seite und die Gesamtseitenzahl zeigen, etwa «Seite 1 von 2». Prüfe bei fünf Übergaben mit mehrseitigen Listen, ob alle Blätter nummeriert sind und das Team alle offenen Punkte der digitalen Liste bespricht.
3. Öffne **Massnahmen**, klicke auf den Auftrag und wähle **Kontrolle hinzufügen**. Trage Datum, Ergebnis und Kommentar ein. Zeigt die Vorschau «Seite 1 von 2», der Stationsdrucker aber nur «Seite 1», wähle **erledigt mit Mangel** und speichere. Lass die Fusszeile in den Druckbereich verschieben.
4. Erfasse die Nachprüfung als neue Kontrolle. Halte fest, wie viele Übergaben die Vorgabe erfüllten. Prüfe **Letzte Kontrolle** und den Status der Massnahme getrennt. Schliesse den Auftrag und die Meldung gemäss eurem Ablauf ab. Offene Massnahmen bleiben auch nach Abschluss der Meldung bestehen.

> Wer im IKS auf die Massnahme zugreifen kann, kann auch die Kontrollen lesen. Formuliere Auftrag, Kommentare und Beilagen ohne vertrauliche Angaben zum Fall.

## 7. Die Erkenntnis weitergeben

1. Öffne **Wissensdatenbank → + Wissensartikel**. Schreibe unter **Frage** «Beim Schichtwechsel zählt auch die zweite Seite».
2. Formuliere die neue Arbeitsweise unter **Antwort**. Zum Beispiel «Prüfe bei der Übergabe die Seitenangabe «Seite 1 von 2». Geht alle Seiten durch und gleicht die offenen Punkte mit der digitalen Liste ab.» Speichere den Entwurf.
3. Lass Frage, Antwort, Links, Bilder und Kategorien gegenlesen. Entferne auch indirekte Hinweise auf Personen. Wähle **Im Portal freigeben** und bestätige. Die Kennzeichnung **Portal** erscheint beim Artikel.
4. Öffne mit dem Mitarbeitendenkonto **Wissensartikel**, suche nach «Schichtwechsel» und wähle **Lesen**. Prüfe den Treffer auch in der globalen Schnellsuche und der erweiterten Suche. Der direkte Link zur geheimen Meldung muss diesem Konto ohne Fallrechte verschlossen bleiben.

Mit **Artikel auf Entwurf setzen** ziehst du den Artikel zurück. Prüfe den gespeicherten Link erneut. Für eine neue Veröffentlichung ist eine erneute Freigabe nötig.

## 8. Vor dem Start abnehmen

| Testrolle | Erwartetes Ergebnis beim beschriebenen Pilotbetrieb |
|---|---|
| Ohne Anmeldung | Der interne Fragebogen und das Kanban bleiben gesperrt. Nur ein ausdrücklich freigegebener öffentlicher Link erlaubt das Melden. |
| Mitarbeitende mit sichtbarer Kachel | Die Person kann melden und den Portalartikel lesen. Der geheime Fall fehlt unter **Eingereicht von mir**. Der direkte Link und die Formularauswertung bleiben gesperrt. |
| Teammitglied ohne Fallbeteiligung | Das Kanban öffnet sich. Der geheime Fall bleibt auch über seinen direkten Link gesperrt. |
| Meldekreis-Admin und Stellvertretung | Beide können den Eingang bearbeiten und kennen den nächsten Prüftermin. |
| Beauftragte Person ohne Fallrechte | Prüfe die Massnahme im IKS auf vertrauliche Inhalte. Die Meldung bleibt geschützt. |

Verteile den geprüften Link oder QR-Code erst nach erfolgreicher Abnahme. Lege einen festen Termin für neue Fälle, überfällige Massnahmen und Nachkontrollen fest. Prüfe die Zugriffe nach jedem Rollenwechsel erneut.

## Wenn etwas fehlt

- **Die Kachel fehlt.** Prüfe Modulzugang, Zuordnung, Freigabe des Meldekreises und Anzeige auf der Startseite.
- **«Meldung erfassen» fehlt.** Prüfe mit dem betroffenen Konto Melderecht, anonymen Zugang, aktive Vorlagen und **Nur Formulare zum Hinzufügen**.
- **Die Suche findet keinen Artikel.** Prüfe im richtigen Konto Portalzugriff, Wissensdatenbank, Kennzeichen **Portal** und aktive Filter. Findest du den Artikel lokal, aber auch nach der Indexierung nicht global, lass den Suchindex prüfen.

Weitere Hinweise findest du unter [Meldekreise verwalten]({{< ref "03-meldekreise-verwalten" >}}) und [Berechtigungen]({{< ref "04-berechtigungskonzept" >}}).
