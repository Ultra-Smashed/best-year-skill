---
name: best-year
description: "Best Year: Aus Zielen (gern als unsortierte Sprachnachricht) baut Claude eine schöne, persönliche App fürs Handy, die dich zur Rechenschaft zieht: Jahresziele mit Quartals-Meilensteinen, tägliche Aufgaben zum Abhaken, ein Claude-Coach, der bei Ausreden nachhakt, Wochen-Review mit Score und ein Geld-Einsatz bei einer Vertrauensperson. Benutze diesen Skill immer, wenn jemand Ziele, Vorsätze, Neujahrsvorsätze, Jahresziele, Ziele für 2027, Accountability, „halte mich zur Rechenschaft“, Habit-Tracker, Gewohnheiten tracken, Zielplanung oder eine App für seine Ziele erwähnt – auch wenn er nur seine Ziele aufzählt und fragt, wie er sie dieses Mal wirklich schafft."
---

# Best Year

Macht aus den Zielen einer Person eine fertige App (eine HTML-Seite, fürs Handy gebaut), die jeden Tag nachfragt. Die Oberfläche liegt fertig in `assets/app.html`. Deine Arbeit (Claude) ist der Plan: aus einem Gedankenstrom echte, messbare Ziele mit Meilensteinen, Wochen-Gewohnheiten und Wenn-dann-Plänen machen. `scripts/build.py` prüft den Plan und baut die App.

## Ablauf

### 1. Ziele aufnehmen

Nimm, was kommt: eine Liste, ein Absatz, eine diktierte Sprachnachricht voller „und dann will ich noch …“. Nicht korrigieren, nicht bewerten.

Fehlen Ziele ganz, frag nur: „Erzähl mir einfach, was du nächstes Jahr schaffen willst. Gern unsortiert.“

### 2. Rückfragen (eine Nachricht, höchstens sechs Fragen)

Frag nur, was du nicht schon weißt, nummeriert, damit man kurz antworten kann:

1. **Warum** ist dir jedes Ziel wichtig? (ein Satz pro Ziel, wird in der App angezeigt)
2. **Wo stehst du heute?** Bei messbaren Zielen der Startwert (z. B. 42.000 Follower, 5 km pro Woche).
3. **Wie viel Zeit** hast du realistisch pro Woche, und an welchen Tagen?
4. **Was hat dich bisher gestoppt?** (wird zu Wenn-dann-Plänen)
5. **Einsatz:** Wie viel Geld setzt du pro Woche, und wer bekommt es, wenn du unter deinem Wochen-Score bleibst? (Standard: 80 %. „Kein Einsatz“ ist erlaubt.)
6. **Coach-Ton:** freundlich, direkt oder brutal ehrlich?

Sagt die Person „mach einfach“ oder antwortet nur teilweise: sinnvolle Annahmen treffen, Ton `direkt`, kein Einsatz, und am Ende in einem Satz sagen, was du angenommen hast.

### 3. Plan bauen

Regeln für einen Plan, der durchgehalten wird:

- **Höchstens fünf Ziele**, besser drei. Sind es mehr, frag, welche drei zählen, oder fasse zusammen. Wer zehn Ziele hat, hat keins.
- **Jedes Ziel messbar** formulieren („Halbmarathon unter 1:50“ statt „fitter werden“). Gibt es eine Zahl, kommt sie in `metric` (Start, Ziel, Einheit). Geht es nicht in Zahlen (Sprache, Beziehung), lass `metric` weg.
- **Vier Quartals-Meilensteine** pro Ziel, die aufeinander aufbauen. Q4 ist das Jahresziel.
- **Gewohnheiten sind das Herz:** 1–3 pro Ziel, jede eine konkrete Handlung, die man heute abhaken kann („1 Reel drehen und posten“, nicht „an Instagram arbeiten“), mit festen Wochentagen (`days`: 1 = Montag … 7 = Sonntag). Klein genug für einen schlechten Tag.
- **Wochenlast prüfen:** Summe aller Aufgaben pro Woche bei etwa 15–25 halten und mit der genannten Zeit abgleichen. Lieber zu leicht starten; steigern kann man im Review.
- **Wenn-dann-Pläne** aus den genannten Hindernissen („Wenn es regnet, dann laufe ich trotzdem 20 Minuten“), 1–2 pro Ziel. Sie sind auch die Rückfallebene des Coaches.
- **Gesundheit:** Bei Gewicht, Ernährung oder Training keine Crash-Ziele und keine Zahlen unter ärztlich üblichen Empfehlungen; im Zweifel das Ziel über Verhalten formulieren (z. B. „3x pro Woche Sport“) statt über Kilos.
- **Einsatz:** freiwillig, ein Betrag, der spürbar ist, aber niemandem schadet. Die App bewegt kein Geld; sie rechnet live aus, ob die Woche gehalten ist, und schreibt den Bericht an die Vertrauensperson.
- **Ehrlich bleiben:** Ist ein Ziel in einem Jahr unrealistisch, sag es einmal freundlich und schlag die nächstbeste Version vor. Entscheiden tut die Person.

### 4. plan.json schreiben

```json
{
  "name": "Chris",
  "year": 2027,
  "title": "Ziele 2027",
  "motto": "Nicht perfekt. Aber jeden Tag.",
  "coach": {"ton": "direkt"},
  "stake": {"amount": 50, "currency": "€", "referee": "Max", "threshold": 80,
            "rule": "Unter 80 % in einer Woche überweise ich Max 50 €."},
  "goals": [
    {
      "id": "insta", "emoji": "📈", "title": "100.000 Follower auf Instagram",
      "why": "Damit meine Workshops ohne Werbung voll werden.",
      "metric": {"label": "Follower", "start": 42000, "target": 100000},
      "milestones": [
        {"q": 1, "text": "55.000 Follower, 60 Reels online"},
        {"q": 2, "text": "70.000 und ein Reel über 500.000 Views"},
        {"q": 3, "text": "85.000 und eigenes Format"},
        {"q": 4, "text": "100.000 Follower"}
      ],
      "habits": [
        {"id": "reel", "text": "1 Reel drehen und posten", "days": [1, 2, 3, 4, 5]},
        {"id": "hooks", "text": "10 Hooks sammeln", "days": [1, 4]}
      ],
      "ifthen": [
        {"wenn": "ich keine Idee habe", "dann": "nehme ich das erste Thema aus meiner Ideenliste"}
      ]
    }
  ]
}
```

- `id` von Zielen und Gewohnheiten: kurz, nur Buchstaben, Ziffern, `-`, `_`, alle eindeutig. **Bei späteren Änderungen nie umbenennen**, sonst verliert die App den Verlauf dazu.
- `ifthen`: `wenn` klein geschrieben ohne „Wenn“, `dann` ohne „dann“ (die App setzt beides davor).
- `year`: das Jahr, um das es geht. Vor dem 1. Januar zeigt die App einen Countdown und man kann schon „warmlaufen“.
- `name`: Vorname, wenn bekannt, sonst weglassen.
- `stake` weglassen, wenn kein Einsatz.

### 5. Bauen

```bash
python3 <skill>/scripts/build.py plan.json best-year.html
```

`<skill>` ist der Ordner dieser SKILL.md. Das Skript prüft den Plan, meldet Fehler mit Ort und warnt bei zu viel Wochenlast. Fehler beheben und neu bauen. `--demo` füllt die App mit erfundenem Verlauf, nur für Vorschauen; nie für die echte App der Person.

### 6. Ausliefern

**Claude-App (Web, Desktop, Handy) mit Artifact-Werkzeug:** Veröffentliche `best-year.html` unverändert als Seite (handgebaute Seite, kein Typ), Titel wie `title` im Plan. Gib der Seite dann diese Fähigkeiten, in der Reihenfolge, die dein Artifact-Werkzeug für neue Seiten vorgibt:

```
capabilities: { db: {}, user: {}, sample: {} }
```

- `db` + `user`: Einträge liegen privat im Claude-Konto der Person (`data/users/<id>/ziele`) und sind auf Handy und Rechner gleich.
- `sample`: der Coach. Er liest die letzten Tage und hakt bei Ausreden nach. Beim ersten Mal fragt Claude einmal um Erlaubnis.
- Fehlt eine Fähigkeit, läuft die App trotzdem: Einträge bleiben im Browser, der Coach antwortet mit den Wenn-dann-Plänen.

**Ohne Artifact-Werkzeug (z. B. Claude Code):** Die Datei an einen sinnvollen Ort schreiben (z. B. `~/Ziele/best-year.html`) und sagen, wie man sie im Browser öffnet. Einträge liegen dann nur in diesem Browser, der Coach antwortet ohne KI. In den Einstellungen (Zahnrad) lässt sich eine Sicherung kopieren.

### 7. Übergeben

Kurz, höchstens fünf Zeilen:

- was gebaut wurde (Ziele, Aufgaben pro Woche, Einsatz) und welche Annahmen du getroffen hast,
- „Öffne die App am Handy (in der Claude-App unter Artefakte) und hak heute das Erste ab.“
- falls Einsatz: „Schick [Vertrauensperson] jetzt deine Regel, sonst zählt sie nicht.“
- dass du Ziele, Tage oder den Einsatz jederzeit ändern kannst.

## Später ändern

Wünscht die Person Änderungen („Laufen nur noch zweimal“, „neues Ziel“), `plan.json` anpassen (ids behalten), neu bauen und **dieselbe Seite** neu veröffentlichen, damit der Verlauf erhalten bleibt. Neue Gewohnheiten bekommen neue ids.

## Was die App kann

Optik: ein Bullet Journal fürs Handy. Gepunktetes Papier, Handschrift (Caveat), Washi-Tape, Sticker, Klebezettel, Rotstift. Die Schriften sind eingebettet, die App braucht kein Internet.

- **Heute:** Monat als Washi-Tape, Serie als Sticker, „Tag X von 365“ oder Countdown, Status des Einsatzes als Stempel, Habit-Tracker der letzten 14 Tage, Aufgaben mit handgezeichneter Checkbox (✓) und ✕ für „nicht geschafft“, offene Vortage (nichts verschwindet einfach), Motto als Klebezettel.
- **Nicht geschafft (✕):** fragt nach dem Grund (Schnellwahl oder eigener Text). Der Coach antwortet wie eine Randnotiz mit Rotstift, dazu ein gelber Klebezettel „Plan für morgen“; man kann antworten.
- **Ziele:** pro Ziel eine Seite mit Sticker, Warum in Handschrift, handgezeichnetem Fortschrittsbalken, Q1–Q4 als Klebezettel zum Abhaken, Trefferquote je Gewohnheit (28 Tage), Stand eintragen, Wenn-dann-Pläne.
- **Woche:** Score rot eingekreist, Tage Mo–So, die letzten 12 Wochen als Punkte, Fortschritt pro Ziel, Sonntags-Review auf linierten Zeilen mit Coach-Einordnung und einem Fokus.
- **Einsatz:** ein unterschriebener **Schuldschein** mit Stempel (GEHALTEN, NOCH OFFEN, FÄLLIG), Strichliste bis zur Grenze, Bericht per WhatsApp oder zum Kopieren, bisherige Wochen mit „bezahlt“.
