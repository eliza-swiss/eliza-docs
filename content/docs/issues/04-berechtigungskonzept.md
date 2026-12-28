---
title: "Berechtigungskonzept"
description: ""
weight: "4"
tags:
  - "berechtigungen"
  - "rollen"
  - "sichtbarkeit"
  - "klassifikation"
  - "sicherheit"
  - "bewertung"
---


# Berechtigungskonzept

In diesem Kapitel lernst du das mehrstufige Berechtigungssystem des Meldungen-Moduls kennen. Das System kombiniert globale Systemgruppen mit lokalen Rollen und Sichtbarkeitsstufen.

## Übersicht

Das Berechtigungssystem basiert auf drei Ebenen:

<pre>
┌─────────────────────────────────────────────────────────────────────┐
│                    Berechtigungsebenen                              │
├─────────────────────────────────────────────────────────────────────┤
│                                                                     │
│  1. SYSTEMGRUPPEN (Basis-Berechtigungen)                            │
│     └── issue_users, issue_admin                                    │
│         ↓                                                           │
│  2. LOKALE ROLLEN (Meldekreis-spezifisch)                           │
│     └── Admins, Team, Beteiligte Orgunits                           │
│         ↓                                                           │
│  3. KLASSIFIKATION (Meldungs-spezifisch)                            │
│     └── Öffentlich, Vertraulich, Geheim                             │
│                                                                     │
└─────────────────────────────────────────────────────────────────────┘
</pre>

## 1. Systemgruppen

Systemgruppen werden von der ELIZA-Administration zugewiesen und bestimmen die Basis-Berechtigungen für das Meldungen-Modul.

### issue_users

**Beschreibung:** Standard-Benutzende für das Meldungen-Modul

**Berechtigungen:**

| Berechtigung | Beschreibung |
|--------------|-------------|
| `view_genericissue` | Meldungen in der Favoriten-Suche finden |
| `add_issue` | Neue Meldungen erstellen |
| `view_tracker` | Meldekreise anzeigen |

**Kann:**

- Eigene Meldungen erstellen
- Meldekreise mit Sichtbarkeit "normal" sehen
- Eigene Meldungen verfolgen und kommentieren

**Kann nicht:**

- Fremde Meldungen bearbeiten
- Meldekreise verwalten
- Meldungen löschen

### issue_admin

**Beschreibung:** Admins für das Meldungen-Modul

**Berechtigungen:**

| Berechtigung | Beschreibung |
|--------------|-------------|
| `view_genericissue` | Meldungen in der Favoriten-Suche finden |
| `add_issue` | Neue Meldungen erstellen |
| `change_issue` | Meldungen bearbeiten |
| `delete_issue` | Meldungen löschen |
| `view_issue` | Alle Meldungen anzeigen |
| `add_issuecategory` | Labels erstellen |
| `change_issuecategory` | Labels bearbeiten |
| `delete_issuecategory` | Labels löschen |
| `view_issuecategory` | Labels anzeigen |
| `add_tracker` | Meldekreise erstellen |
| `change_tracker` | Meldekreise bearbeiten |
| `delete_tracker` | Meldekreise löschen |
| `view_tracker` | Meldekreise anzeigen |

**Kann:**

- Alle Funktionen von issue_users
- Meldekreise erstellen, bearbeiten, löschen
- Alle Meldungen in "normalen" Meldekreisen bearbeiten
- Labels verwalten
- Einstellungen konfigurieren

## 2. Lokale Rollen (Meldekreis-spezifisch)

Jeder Meldekreis hat eigene Rollen, die die Systemgruppen ergänzen oder überschreiben.

### Meldekreis-Admins

**Definition:** Benutzende, die im Feld "Admins" eines Meldekreises eingetragen sind

**Rechte:**

- Voller Zugriff auf den Meldekreis
- Können alle Meldungen sehen und bearbeiten
- Können den Meldekreis konfigurieren
- Können den Meldekreis löschen, ausser er ist vertraulich: Vertrauliche Meldekreise kann niemand löschen
- Sehen auch "geheime" Meldungen
- Können als Zuständige zugewiesen werden
- Erhalten Benachrichtigungen bei neuen Meldungen

> **💡 Tipp:** Admin-Rechte auf Meldekreis-Ebene sind unabhängig von den Systemgruppen. Ein Benutzerkonto mit nur `issue_users` kann trotzdem Admin eines bestimmten Meldekreises sein.

### Team-Mitglieder

**Definition:** Benutzende, die im Feld "Team" eines Meldekreises eingetragen sind

**Rechte:**

- Sehen Meldungen gemäss Klassifizierung, Bearbeitungsstand und eigener Beteiligung
- Können Meldungen bearbeiten
- Können Kommentare hinzufügen
- Können als Zuständige zugewiesen werden
- Sehen interne Kommentare

### Beteiligte Organisationseinheiten

**Definition:** Organisationseinheiten, die dem Meldekreis zugeordnet sind

**Rechte (abhängig von Einstellung):**

| Einstellung | Rechte |
|-------------|--------|
| **"Können Übersicht sehen"** aktiviert | Können alle sichtbaren Meldungen einsehen |
| **"Können Übersicht sehen"** deaktiviert | Können nur neue Meldungen erstellen |

**Hinweis:** Benutzende müssen einer Gruppe zugeordnet sein, die zur Organisationseinheit gehört.

## 3. Sichtbarkeit (Meldekreis-Ebene)

Die Sichtbarkeit eines Meldekreises bestimmt, wer ihn grundsätzlich sehen kann.

### Normal

**Beschreibung:** Standard-Sichtbarkeit

**Wer sieht den Meldekreis?**

- Alle Benutzenden mit `view_tracker`-Berechtigung

**Wer kann Meldungen erstellen?**

- Alle Benutzenden mit `add_issue`-Berechtigung

**Wer kann Meldungen bearbeiten?**

- Admins und Team des Meldekreises
- Benutzende mit `delete_issue`-Berechtigung (für normale Meldungen)

### Geschützt

**Beschreibung:** Eingeschränkte Sichtbarkeit

**Wer sieht den Meldekreis?**

- Admins und Team des Meldekreises
- Benutzende mit `delete_tracker`-Berechtigung
- Benutzende aus beteiligten Organisationseinheiten (wenn "Können Übersicht sehen" aktiviert)

**Wer kann Meldungen erstellen?**

- Admins und Team des Meldekreises
- Benutzende aus beteiligten Organisationseinheiten
- Alle Benutzenden (wenn "Alle können Meldungen erstellen" aktiviert)

### Vertraulich

**Beschreibung:** Höchste Einschränkung auf Meldekreis-Ebene

**Wer sieht den Meldekreis?**

- Nur Admins und Team des Meldekreises

**Wer kann Meldungen erstellen?**

- Admins und Team des Meldekreises
- Benutzende aus beteiligten Organisationseinheiten
- Personen mit Melderecht, wenn **Alle Benutzenden können neue Meldungen erstellen** aktiviert ist
- Bei aktiviertem öffentlichem Formular auch Personen mit dem Link ohne Anmeldung

Die Kachel kann auch für weitere Personen mit Modulzugang sichtbar sein. Sie können je nach Konfiguration über das Portal melden. Der Zugang zum internen Kanban und zu den einzelnen Fällen bleibt separat geregelt.

> Geschützte und vertrauliche Meldekreise brauchen mindestens einen aktiven Admin. Nur eingetragene Meldekreis-Admins können die Admin-Liste ändern oder den Schutz eines geschützten Meldekreises aufheben. Bei vertraulichen Meldekreisen bleibt der Schutz dauerhaft bestehen.

### Wer darf ein Meldeformular verwalten und auswerten?

Erstellt ein Online-Formular Meldungen in geschützten oder vertraulichen Meldekreisen, brauchst du zusätzlich zu den Bearbeitungsrechten an der Formularvorlage einen Admin-Eintrag in **jedem** dieser Meldekreise. Das gilt auch für ELIZA-Superadmins. Eine pausierte Formularaktion zählt weiterhin.

Du kannst ein freigegebenes Formular ausfüllen, ohne die Antworten anderer Personen einsehen zu dürfen. Wie du diese Trennung mit einem zweiten Konto prüfst, zeigt [CIRS einrichten und betreiben]({{< ref "07-cirs" >}}).

## 4. Klassifikation (Meldungs-Ebene)

Jede Meldung hat eine eigene Klassifikation, die die Sichtbarkeit innerhalb des Meldekreises steuert.

### Öffentlich

**Symbol:** 🟢

**Wer sieht die Meldung?**

- Alle Benutzenden, die den Meldekreis sehen können
- Nach Statusänderung zu "akzeptiert" oder höher: Auch allgemeine Benutzende mit `view_issue`

**Einschränkung:** Nur bei Meldekreisen mit Sichtbarkeit "normal" verfügbar.

### Vertraulich

**Symbol:** 🟡

**Wer sieht die Meldung?**

- Admins des Meldekreises
- Beitragende der Meldung
- Team-Mitglieder je nach Meldekreis, Status und Beteiligung

**Besonderheiten:**

- Wer die Meldung erstellt hat, sieht sie
- Beitragende werden automatisch hinzugefügt, wenn sie kommentieren

### Geheim

**Symbol:** 🔴

**Wer sieht die Meldung?**

- Nur Admins des Meldekreises
- Beitragende, die explizit hinzugefügt wurden

**Besonderheiten:**

- Wer meldet, wird dadurch nicht automatisch als beitragende Person eingetragen.
- Die Teamrolle allein reicht nicht zum Lesen. Nur Meldekreis-Admins können die geheime Meldung bearbeiten.
- Bei einer Zuweisung über **Antworten** wird die zuständige Person als Beitragende hinzugefügt und kann die Meldung lesen.

> **⚠️ Wichtig:** Geheime Meldungen sind für sensible Inhalte gedacht, bei denen auch die erstellende Person keinen Zugriff haben soll (z.B. Whistleblowing).

## Wer darf Bewertungen sehen und ändern?

Für die [Einstellungen der Bewertung]({{< ref "03-meldekreise-verwalten" >}}) und die [Einstufung einer Meldung]({{< ref "02-meldungen-verwalten" >}}) gelten unterschiedliche Rechte.

| Was möchtest du tun? | Welche Berechtigung brauchst du? |
|---|---|
| Bewertungsart, Stufen und Farben festlegen | Du darfst den Meldekreis bearbeiten. |
| Heatmap oder Verteilung ansehen | Du darfst den Meldekreis bearbeiten und Meldungen ansehen. Die Auswertung zählt nur bearbeitbare, nicht archivierte Meldungen. |
| Stufe und Verlauf einer Meldung ansehen | Du darfst diese Meldung bearbeiten. |
| Eine Bewertung speichern | Du darfst diese Meldung bearbeiten und sie ist nicht archiviert. |
| Nach einer Stufe oder **Unbewertet** filtern | Der Filter berücksichtigt nur Meldungen, die du bearbeiten darfst. |

Mit reinem Leserecht kannst du eine Meldung öffnen. Die Bewertung und der Verlauf bleiben für dich verborgen. Das gilt auch für Kanban-Karten, Listen und den Zugriff über die API.

**Beispiel aus dem CIRS-Team**

Du darfst fünf Meldungen lesen und zwei davon bearbeiten. Mit **Alle** kannst du alle fünf sehen. Wählst du eine Risikostufe, kommen nur die beiden bearbeitbaren Meldungen als Treffer infrage.

## Berechtigungsmatrix

### Meldekreis sehen

| Benutzertyp | Normal | Geschützt | Vertraulich |
|-------------|--------|-----------|-------------|
| issue_users | ✅ | ❌ | ❌ |
| issue_admin | ✅ | ✅ | ❌ |
| Meldekreis-Admin | ✅ | ✅ | ✅ |
| Team-Mitglied | ✅ | ✅ | ✅ |
| Beteiligte Orgunit | ✅ | ✅* | ❌ |

*Nur wenn "Können Übersicht sehen" aktiviert

### Meldung erstellen

| Benutzertyp | Normal | Geschützt | Vertraulich |
|-------------|--------|-----------|-------------|
| issue_users | ✅ | ❌* | ❌* |
| issue_admin | ✅ | ❌* | ❌* |
| Meldekreis-Admin | ✅ | ✅ | ✅ |
| Team-Mitglied | ✅ | ✅ | ✅ |
| Beteiligte Orgunit | ✅ | ✅ | ✅ |

\* Mit der Option **Alle Benutzenden können neue Meldungen erstellen** können auch Personen mit allgemeinem Melderecht hier melden.

### Meldung bearbeiten

Die folgenden Tabellen zeigen den klassischen Ablauf im normalen Meldekreis. Bearbeiten setzt immer Leserecht voraus. Im vertraulichen Meldekreis gibt die Teamrolle allein keinen Zugang zum einzelnen Fall. Eigene Status können die Sichtbarkeit weiter einschränken.

| Benutzertyp | Öffentlich | Vertraulich | Geheim |
|-------------|------------|-------------|--------|
| issue_users | ❌ | ❌ | ❌ |
| issue_admin | ✅* | ❌ | ❌ |
| Meldekreis-Admin | ✅ | ✅ | ✅ |
| Team-Mitglied | ✅* | Nur mit Leserecht | ❌ |
| Erstellende Person | ❌ | ❌ | ❌ |
| Beitragende | ❌ | ❌ | ❌ |

\* Im klassischen Ablauf braucht das Team bei öffentlichen Meldungen in der Triage zusätzlich das entsprechende Bearbeitungsrecht.

### Meldung sehen (nach Status)

#### Status: Neu oder In Prüfung

| Benutzertyp | Öffentlich | Vertraulich | Geheim |
|-------------|------------|-------------|--------|
| issue_users | ❌ | ❌ | ❌ |
| issue_admin (normal) | ✅ | ✅ | ❌ |
| Meldekreis-Admin | ✅ | ✅ | ✅ |
| Team-Mitglied | ✅ | ✅ | ❌ |
| Erstellende Person | ✅ | ✅ | ❌ |
| Beitragende | ✅ | ✅ | ✅ |

#### Status: Akzeptiert oder höher

| Benutzertyp | Öffentlich | Vertraulich | Geheim |
|-------------|------------|-------------|--------|
| issue_users | ✅ | ❌ | ❌ |
| issue_admin | ✅ | ❌ | ❌ |
| Meldekreis-Admin | ✅ | ✅ | ✅ |
| Team-Mitglied | ✅ | ❌ | ❌ |
| Erstellende Person | ✅ | ✅ | ❌ |
| Beitragende | ✅ | ✅ | ✅ |

## Beitragende (Contributors)

Beitragende sind Benutzende, die aktiv an einer Meldung mitgearbeitet haben.

### Automatisches Hinzufügen

Benutzende werden automatisch als Beitragende hinzugefügt, wenn sie:

- Die Meldung erstellen (ausser bei geheimen Meldungen)
- Einen Kommentar hinzufügen
- Als zuständige Person zugewiesen werden

### Rechte von Beitragenden

- Können die Meldung grundsätzlich lesen. Eigene Status können den Zugriff weiter einschränken.
- Erhalten Benachrichtigungen bei Änderungen
- Bei geheimen Meldungen: Nur wenn explizit hinzugefügt

## Praktische Szenarien

### Szenario 1: Internes Verbesserungsvorschläge

**Anforderung:** Alle Mitarbeitenden können Vorschläge einreichen, alle können genehmigte sehen.

**Konfiguration:**

- Meldekreis-Sichtbarkeit: **Normal**
- Initiale Klassifikation: **Öffentlich**
- Admins: Qualitätsmanagement-Team
- Team: Abteilungsleitungen

### Szenario 2: Kundenreklamationen

**Anforderung:** Nur Service-Team sieht Reklamationen, Kunden können melden.

**Konfiguration:**

- Meldekreis-Sichtbarkeit: **Geschützt**
- Öffentliches Formular: **Aktiviert**
- Externe Beitragende: **Aktiviert**
- Admins: Service-Leitung
- Team: Mitarbeitende im Service

### Szenario 3: Whistleblowing-Kanal

**Anforderung:** Anonyme Meldungen, nur Compliance-Beauftragte sehen Meldungen.

**Konfiguration:**

- Meldekreis-Sichtbarkeit: **Vertraulich**
- Anonyme Meldungen: **Aktiviert**
- Initiale Klassifikation: **Geheim**
- Admins: Compliance-Beauftragte (nur diese!)
- Team: Leer lassen

### Szenario 4: Abteilungs-Support

**Anforderung:** IT-Support für bestimmte Abteilungen, andere sollen nicht sehen.

**Konfiguration:**

- Meldekreis-Sichtbarkeit: **Geschützt**
- Beteiligte Orgunits: Betroffene Abteilungen
- "Können Übersicht sehen": **Deaktiviert**
- Admins: IT-Leitung
- Team: Mitarbeitende im IT-Support

## Best Practices

### ✅ Empfehlungen

- **Mindestens 2 Admins** für jeden Meldekreis (Vertretungsregelung)
- **Sichtbarkeit bewusst wählen** - nicht alles muss "normal" sein
- **Geheime Klassifikation sparsam nutzen** - nur wenn wirklich nötig
- **Regelmässig Berechtigungen prüfen** - insbesondere bei Personalwechsel
- **Dokumentation der Zugriffskonzepte** für Audits

### ❌ Fehler vermeiden

- Vertrauliche Meldekreise ohne Admin
- Zu viele Admins (verwässert Verantwortung)
- Geheime Klassifikation für normale Meldungen
- Beteiligte Orgunits ohne klaren Nutzen

## Zusammenfassung

Das Berechtigungssystem des Meldungen-Moduls ist hierarchisch aufgebaut:

1. **Systemgruppen** definieren die Basis-Berechtigungen
2. **Lokale Rollen** (Admins, Team) erweitern Rechte auf Meldekreis-Ebene
3. **Sichtbarkeit** des Meldekreises bestimmt den Grundzugang
4. **Klassifikation** der Meldung steuert die Fein-Sichtbarkeit

## Nächste Schritte

- Erfahre [Tipps und Tricks]({{< ref "05-tipps-tricks" >}}) für effizientes Arbeiten
- Zurück zur [Übersicht](./)
