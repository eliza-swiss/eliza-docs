---
title: "Zwei-Faktor-Anmeldung"
description: ""
weight: "14"
tags:
  - "zwei-faktor"
  - "2fa"
  - "mfa"
  - "authenticator"
  - "wiederherstellungscodes"
  - "e-mail-code"
  - "anmeldung"
  - "sicherheit"
---


# Zwei-Faktor-Anmeldung

Mit der **Zwei-Faktor-Anmeldung** braucht es für die Anmeldung in ELIZA neben dem Passwort einen zweiten Nachweis: einen 6-stelligen Code aus einer Authenticator-App oder aus einer E-Mail. Selbst wer dein Passwort kennt, kommt so nicht in dein Konto.

Dieses Kapitel richtet sich an alle Benutzerinnen und Benutzer (Einrichtung und Anmeldung) und an ELIZA-Admins, also alle, die Benutzer verwalten dürfen (Einschalten, Pflicht, Übersicht, Zurücksetzen).

> **💡 Tipp:** Die Zwei-Faktor-Anmeldung steht nur zur Verfügung, wenn deine Organisation sie eingeschaltet hat. Siehst du in deinem Profil keinen Knopf **Zwei-Faktor-Anmeldung**, ist sie bei euch nicht aktiv.

## Die drei Faktoren im Überblick

| Faktor | Wie es funktioniert | Wann verwenden |
|--------|---------------------|----------------|
| **Authenticator-App** | Die App auf deinem Handy zeigt alle 30 Sekunden einen neuen 6-stelligen Code | Empfohlen für alle |
| **Code per E-Mail** | ELIZA schickt dir bei der Anmeldung einen 6-stelligen Code, gültig 10 Minuten | Wenn du keine App verwenden kannst, oder als Ausweichmöglichkeit |
| **Wiederherstellungscodes** | Zehn Einmal-Codes im Format `abcd-efgh` | Im Notfall, wenn du weder Handy noch E-Mail zur Hand hast |

Geeignete Apps sind zum Beispiel Microsoft Authenticator, Google Authenticator oder 1Password. Jede App, die 6-stellige Codes nach dem gängigen Standard (TOTP) anzeigt, funktioniert.

> **⚠️ Wichtig:** Der Code per E-Mail ist weniger sicher als eine Authenticator-App. Wer dein E-Mail-Postfach übernimmt, kann damit auch dein Passwort zurücksetzen. Für ELIZA-Admins zählt der Code per E-Mail deshalb nicht; sie brauchen eine Authenticator-App. ELIZA-Admins sind alle, die Benutzer verwalten dürfen.

Wiederherstellungscodes erhältst du automatisch, sobald du eine App oder den Code per E-Mail eingerichtet hast. Sie gelten nur zusammen mit einem dieser beiden Faktoren.

## Die Einstellungsseite öffnen

1. Klicke oben rechts auf dein rundes Profilbild
2. Klicke in deinem Profil auf **Zwei-Faktor-Anmeldung**

Die Seite zeigt:

- die eingerichteten **Authenticator-Apps** mit Bezeichnung, Datum der Einrichtung und letzter Verwendung
- den Abschnitt **Code per E-Mail** mit der Adresse, an die ELIZA die Codes schickt
- die Anzahl der noch unbenutzten **Wiederherstellungscodes**
- den Abschnitt **Bestätigung für Änderungen**, falls deine Anmeldung schon länger zurückliegt

![Einstellungsseite «Zwei-Faktor-Anmeldung» mit einer Authenticator-App, dem Code per E-Mail und zehn unbenutzten Wiederherstellungscodes](/docs/core/images/mfa_einstellungen.webp)

In deinem Profil steht in der Zeile **Zwei-Faktor-Anmeldung**, ob sie eingerichtet ist und mit welchem Faktor, zum Beispiel «Eingerichtet (Authenticator-App, Wiederherstellungscodes)». Ist sie für dich Pflicht, steht dahinter «(Pflicht)».

## Authenticator-App einrichten

1. Öffne die Einstellungsseite **Zwei-Faktor-Anmeldung**
2. Klicke auf **Authenticator-App hinzufügen**
3. Öffne deine Authenticator-App auf dem Handy und füge ein neues Konto hinzu
4. Scanne den QR-Code. Geht das nicht, gib den angezeigten **Schlüssel** von Hand in die App ein
5. Gib den 6-stelligen Code ein, den die App anzeigt, und bestätige
6. ELIZA zeigt dir deine **Wiederherstellungscodes**. Bewahre sie sicher auf (siehe unten)

![Seite «Authenticator-App hinzufügen» mit drei Schritten, QR-Code, Schlüssel zum Abtippen, Feld «Bezeichnung» und Feld «Code aus der App»](/docs/core/images/mfa_app_hinzufuegen.webp)

Du kannst mehrere Apps einrichten, zum Beispiel auf dem Handy und im Passwort-Manager. Jede gilt für sich.

> **💡 Tipp:** Stimmt der Code aus der App nicht, prüfe, ob die Uhrzeit auf deinem Handy automatisch gestellt wird. Eine falsch gehende Uhr erzeugt falsche Codes.

## Code per E-Mail einrichten

1. Öffne die Einstellungsseite **Zwei-Faktor-Anmeldung**
2. Klicke im Abschnitt **Code per E-Mail** auf **Code per E-Mail einrichten**
3. Die Seite nennt die E-Mail-Adresse deines Kontos. Klicke auf **Code senden**
4. Gib den Code aus der E-Mail ein und klicke auf **Bestätigen**
5. Hast du noch keine Wiederherstellungscodes, zeigt ELIZA sie dir jetzt

![Seite «Code per E-Mail einrichten» nach dem Versand: Hinweis «Wir haben dir einen Code an a***@example.com geschickt», Feld «Code aus der E-Mail», Knöpfe «Bestätigen» und «Neuen Code senden»](/docs/core/images/mfa_email_einrichten.webp)

Die Codes gehen immer an die Adresse, mit der du den Code per E-Mail eingerichtet hast. Ändert sich die E-Mail-Adresse deines Kontos, schickt ELIZA keine Codes mehr an die alte Adresse. Die Einstellungsseite weist darauf hin; richte den Code per E-Mail dann neu ein.

> **💡 Tipp:** Ist der Knopf **Code per E-Mail einrichten** nicht da, hat deine Organisation den Code per E-Mail ausgeschaltet, oder du bist ELIZA-Admin. Richte in diesem Fall eine Authenticator-App ein.

## Wiederherstellungscodes

Nach der ersten Einrichtung zeigt ELIZA **zehn Wiederherstellungscodes**. Jeder funktioniert genau einmal.

![Kasten «Deine Wiederherstellungscodes» mit zehn Codes im Format abcd-efgh und dem Hinweis, dass sie nur jetzt angezeigt werden](/docs/core/images/mfa_wiederherstellungscodes.webp)

- **Sicher aufbewahren**: zum Beispiel in deinem Passwort-Manager oder ausgedruckt an einem sicheren Ort
- **Nur einmal sichtbar**: ELIZA speichert die Codes wie Passwörter nur unkenntlich gemacht und kann sie dir kein zweites Mal zeigen
- **Verbrauch im Blick**: Die Einstellungsseite zeigt, wie viele Codes noch unbenutzt sind
- **Neue Codes**: Klicke auf **Neue Codes erstellen**. Die alten gelten danach nicht mehr

## Anmelden mit zweitem Faktor

1. Melde dich wie gewohnt mit Benutzername und Passwort an
2. ELIZA zeigt die Seite **Anmeldung bestätigen**
3. Gib den 6-stelligen Code aus deiner Authenticator-App ein und klicke auf **Bestätigen**

![Seite «Anmeldung bestätigen» mit Feld für den Code, Knopf «Bestätigen», «Code per E-Mail senden» und Hinweis auf die Wiederherstellungscodes](/docs/core/images/mfa_anmeldung_bestaetigen.webp)

Je nach eingerichteten Faktoren gilt:

- **Nur Code per E-Mail eingerichtet**: ELIZA schickt dir den Code automatisch und nennt die Adresse verkürzt, zum Beispiel «a***@beispiel.ch»
- **App und E-Mail eingerichtet**: ELIZA fragt zuerst nach dem App-Code. Hast du dein Handy nicht dabei, klicke auf **Code per E-Mail senden**
- **Kein Zugriff auf Handy oder E-Mail-Postfach**: Gib einen deiner Wiederherstellungscodes in dasselbe Feld ein

![Anmeldung bestätigen, nachdem ELIZA einen Code per E-Mail geschickt hat: grüner Hinweis mit der verkürzten Adresse und Knopf «Neuen Code senden»](/docs/core/images/mfa_anmeldung_email_gesendet.webp)

Ein neuer Code per E-Mail lässt sich frühestens nach einer Minute anfordern. Zwischen Passwort und Code hast du 10 Minuten Zeit; danach meldet ELIZA dich ab, und du beginnst neu.

> **⚠️ Wichtig:** Nach zu vielen falschen Codes meldet ELIZA dich ab. Beim Code per E-Mail ist ein Code nach fünf falschen Versuchen ungültig; fordere dann einen neuen an.

Erscheint nach dem Code die Seite **Passwort erneuern**, entspricht dein Passwort nicht mehr den aktuellen Regeln. Mehr dazu unter [Benutzer verwalten]({{< ref "02-benutzer-verwalten" >}}), Abschnitt «Passwort-Regeln».

### Anmeldung über Microsoft, Google oder Passkey

Meldest du dich über Microsoft 365, Google oder eine andere zentrale Anmeldung deiner Organisation an, gilt der zweite Faktor in der Regel als erfüllt: Diese Dienste schützen die Anmeldung selbst. Deine Organisation kann das ausschalten; dann fragt ELIZA auch danach nach dem Code.

Meldest du dich mit einem **Passkey** an, ist der zweite Faktor ebenfalls erfüllt.

## Faktoren ändern und entfernen

- **Authenticator-App entfernen**: Klicke in der Zeile der App auf **Entfernen**
- **Code per E-Mail entfernen**: Klicke in der Zeile der E-Mail-Adresse auf **Entfernen**
- **Neue Wiederherstellungscodes**: Klicke auf **Neue Codes erstellen**

Liegt deine Anmeldung schon länger als 10 Minuten zurück, bestätigst du vorher dein Passwort im Abschnitt **Bestätigung für Änderungen**.

Bei jeder Änderung schickt dir ELIZA eine E-Mail: wenn eine App oder der Code per E-Mail eingerichtet oder entfernt wurde, wenn neue Wiederherstellungscodes erstellt wurden und wenn bei der Anmeldung ein Wiederherstellungscode verwendet wurde.

> **⚠️ Wichtig:** Erhältst du eine solche E-Mail, ohne selbst etwas geändert zu haben, ändere sofort dein Passwort und melde dich bei deiner ELIZA-Administration.

## Für ELIZA-Admins

### Zwei-Faktor-Anmeldung einschalten und Pflicht festlegen

Die Einstellungen ändern ELIZA-Admins, also alle, die Benutzer verwalten dürfen:

1. Öffne die **ELIZA Einstellungen**
2. Klicke im Abschnitt **Administration** auf der Karte **Zwei-Faktor-Anmeldung** auf **Konfigurieren**. Die Karte zeigt «Aktiv» oder «Inaktiv»
3. Setze die Einstellungen und klicke auf **Speichern**

![Seite «Zwei-Faktor-Anmeldung» in den ELIZA Einstellungen: Übersicht der eingerichteten Konten, darunter die Abschnitte «Einschalten», «Pflicht» und «Faktoren»](/docs/core/images/mfa_config.webp)

| Einstellung | Bedeutung | Standard |
|-------------|-----------|----------|
| Zwei-Faktor-Anmeldung aktivieren | Schaltet die Funktion für die ganze Installation ein | Aus |
| Pflicht für | Nur ELIZA-Admins, ELIZA-Admins und bestimmte Gruppen, oder alle Benutzer | Nur ELIZA-Admins |
| Gruppen mit Pflicht | Auswahl der Gruppen, nur bei «ELIZA-Admins und bestimmte Gruppen» | leer |
| Übergangsfrist in Tagen | So lange darf jemand nach Beginn der Pflicht ohne zweiten Faktor weiterarbeiten | 14 |
| Zentrale Anmeldung gilt als zweiter Faktor | Anmeldungen über Microsoft, Google, OIDC, CAS und Teams brauchen keinen zusätzlichen Code | Ein |
| Code per E-Mail erlauben | Code per E-Mail als Faktor zulassen (zählt nie für ELIZA-Admins) | Ein |

ELIZA-Admins müssen die Zwei-Faktor-Anmeldung immer einrichten, sobald sie eingeschaltet ist, du also auch. Hast du selbst noch keinen zweiten Faktor, weist dich die Seite darauf hin und führt dich zur Einrichtung.

Ist die Zwei-Faktor-Anmeldung eingeschaltet, zeigt die Seite oben, wie viele Personen mit Pflicht sie schon eingerichtet haben, zum Beispiel «12 / 15», und wie viele aktive Konten insgesamt einen zweiten Faktor haben. So siehst du, wann ihr die Pflicht ausweiten könnt.

> **💡 Tipp:** Fällt jemand aus der Pflicht, etwa weil du eine Gruppe entfernst, beginnt die Übergangsfrist neu, sobald die Pflicht für diese Person wieder gilt.

### Ablauf für Personen mit Pflicht

1. **Übergangsfrist**: Nach der Anmeldung zeigt ELIZA einmal pro Sitzung den Hinweis «Richte bis … die Zwei-Faktor-Anmeldung ein». Die Person kann normal weiterarbeiten
2. **Nach Ablauf der Frist**: ELIZA führt direkt nach der Anmeldung zur Einstellungsseite. Andere Seiten öffnen sich erst, wenn ein Faktor eingerichtet ist
3. **Danach**: Bei jeder Anmeldung mit Passwort fragt ELIZA nach dem Code

Nutzt jemand freiwillig die Zwei-Faktor-Anmeldung, ohne unter die Pflicht zu fallen, fragt ELIZA ebenfalls bei jeder Anmeldung nach dem Code.

### Übersicht im Benutzerprofil

Mit der Berechtigung, Benutzer zu bearbeiten, siehst du im Profil jeder Person die Zeile **Zwei-Faktor-Anmeldung**: «Nicht eingerichtet» oder «Eingerichtet» mit den Faktoren, und «(Pflicht)», falls sie für diese Person gilt.

### Zwei-Faktor-Anmeldung zurücksetzen

Hat jemand das Handy verloren und keine Wiederherstellungscodes mehr, setzt du die Zwei-Faktor-Anmeldung zurück:

1. Öffne das Profil der Person
2. Klicke in der Zeile **Zwei-Faktor-Anmeldung** auf **Zurücksetzen**
3. ELIZA entfernt alle Faktoren der Person und informiert sie per E-Mail
4. Bei der nächsten Anmeldung richtet die Person die Zwei-Faktor-Anmeldung neu ein

> **⚠️ Wichtig:** Prüfe vor dem Zurücksetzen, dass die Anfrage wirklich von der Person selbst kommt, zum Beispiel mit einem Rückruf auf eine bekannte Nummer. Das Zurücksetzen ist genau der Weg, den ein Angreifer sonst ausnutzen würde.

Bei Konten des ELIZA-Supports setzt nur der ELIZA-Support zurück. Dein eigenes Konto setzt du nicht über das Profil zurück, sondern entfernst die Faktoren auf deiner Einstellungsseite.

## Best Practices

- ✅ **Authenticator-App zuerst**: Sie ist der sicherste Faktor und funktioniert auch ohne Internetverbindung auf dem Handy
- ✅ **Zwei Wege einrichten**: App und Code per E-Mail zusammen verhindern, dass du dich ohne Handy aussperrst
- ✅ **Wiederherstellungscodes getrennt aufbewahren**: Nicht nur auf demselben Handy wie die App
- ✅ **Pflicht schrittweise einführen**: Zuerst die ELIZA-Admins, dann bestimmte Gruppen, zum Schluss alle. Kündige die Pflicht vorher an und beobachte die Übersicht oben auf der Einstellungsseite
- ❌ **Vermeide geteilte Konten**: Ein Konto, das mehrere Personen nutzen, passt nicht zur Zwei-Faktor-Anmeldung. Jede Person braucht ein eigenes Konto

## Häufige Fragen (FAQ)

### Ich habe ein neues Handy. Was muss ich tun?

Richte die Authenticator-App auf dem neuen Handy ein, solange du noch Zugriff auf das alte hast. Melde dich dazu an, öffne die Einstellungsseite und klicke auf **Authenticator-App hinzufügen**. Entferne danach den Eintrag des alten Handys. Viele Apps können ihre Konten auch selbst auf ein neues Handy übertragen.

### Ich habe mein Handy verloren. Wie komme ich in mein Konto?

Melde dich mit einem Wiederherstellungscode an oder lass dir einen Code per E-Mail schicken, falls eingerichtet. Entferne danach auf der Einstellungsseite die App des verlorenen Handys und richte eine neue ein. Hast du weder Codes noch E-Mail, bitte deine ELIZA-Administration, die Zwei-Faktor-Anmeldung zurückzusetzen.

### Die E-Mail mit dem Code kommt nicht an.

Schau im Spam-Ordner nach. Nach einer Minute kannst du mit **Neuen Code senden** einen neuen Code anfordern. Pro Stunde verschickt ELIZA höchstens fünf Codes an dich. Klappt der Versand nicht, zeigt ELIZA eine Meldung; verwende dann deine Authenticator-App oder einen Wiederherstellungscode.

### Warum kann ich als ELIZA-Admin keinen Code per E-Mail einrichten?

ELIZA-Admins verwalten Benutzer und haben damit weitreichende Rechte. Für sie zählt nur die Authenticator-App, weil ein übernommenes E-Mail-Postfach sonst für beide Faktoren reichen würde.

### Gilt die Zwei-Faktor-Anmeldung auch für ELIZA Mobile und Schnittstellen?

Ja. Verbindest du ELIZA Mobile oder eine andere Anwendung mit deinem Konto, meldest du dich dabei mit dem zweiten Faktor an.

## Zusammenfassung

- Die Zwei-Faktor-Anmeldung richtest du in deinem Profil unter **Zwei-Faktor-Anmeldung** ein
- Empfohlen ist die Authenticator-App, der Code per E-Mail dient als Ausweichmöglichkeit
- Wiederherstellungscodes helfen im Notfall und werden nur einmal angezeigt
- Jede Änderung meldet ELIZA dir per E-Mail
- ELIZA-Admins schalten die Zwei-Faktor-Anmeldung in den ELIZA Einstellungen ein und legen die Pflicht fest
- ELIZA-Admins setzen die Zwei-Faktor-Anmeldung bei Verlust zurück

## Nächste Schritte

- [Kapitel 11: Single Sign-On (SSO) mit Microsoft 365]({{< ref "11-sso-login" >}})
- [Kapitel 2: Benutzer verwalten]({{< ref "02-benutzer-verwalten" >}})
