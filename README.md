# Best Year

Erzähl Claude deine Ziele, gern als unsortierte Sprachnachricht, und bekomm eine schöne App fürs Handy, die dich zur Rechenschaft zieht. Sie sieht aus wie ein Bullet Journal: gepunktetes Papier, Handschrift, Washi-Tape und Klebezettel. Kostenlos, MIT-Lizenz.

| Bereich | Was du bekommst |
| --- | --- |
| **Heute** | Deine Aufgaben für heute zum Abhaken, Habit-Tracker der letzten 14 Tage, Countdown bis zum neuen Jahr bzw. „Tag X von 365“ und deine Serie als Sticker. Offene Vortage verschwinden nicht einfach. |
| **Coach** | Hakst du etwas als „nicht geschafft“ ab, fragt die App nach dem Grund. Claude liest deine letzten Tage mit, schreibt dir wie mit Rotstift an den Rand, benennt Ausreden und klebt dir einen Plan für morgen hin. |
| **Ziele** | Jedes Ziel auf einer eigenen Seite mit Fortschrittsbalken, deinem Warum, Meilensteinen für Q1 bis Q4, Trefferquote pro Gewohnheit und Wenn-dann-Plänen. |
| **Woche** | Wochen-Score, alle Tage auf einen Blick, die letzten 12 Wochen und ein Sonntags-Review mit Einordnung und einem Fokus für die nächste Woche. |
| **Einsatz** | Du setzt Geld, zum Beispiel 50 € an einen Freund. Dein Schuldschein zeigt live, ob die Woche gehalten ist, noch offen oder fällig, mit Strichliste bis zur Grenze. Den Bericht schickst du per WhatsApp. |

## Installation

Der Skill heißt in Claude **best-year**.

### Claude-App (Web, Desktop)

Am schnellsten: den Link in einen neuen Chat einfügen und Claude bitten, den Skill zu installieren:

```
https://github.com/Ultra-Smashed/best-year-skill

Installier diesen Skill für mich.
```

Oder von Hand:

1. [`best-year.zip`](https://github.com/Ultra-Smashed/best-year-skill/raw/main/best-year.zip) herunterladen (nicht entpacken).
2. In Claude unter **Settings → Capabilities** den Schalter **Code execution and file creation** einschalten. In der neueren Ansicht heißt er **Create and edit files**.
3. **Customize → Skills** öffnen, auf **+** klicken, dann **Create skill → Upload a skill** und die ZIP-Datei wählen.

Die Menünamen stehen hier so, wie Anthropic sie in der Hilfe nennt. In der deutschen Oberfläche können sie übersetzt sein.

### Claude Code

Als Plugin:

```
/plugin marketplace add Ultra-Smashed/best-year-skill
/plugin install best-year@best-year
```

Oder den Ordner kopieren:

```bash
git clone https://github.com/Ultra-Smashed/best-year-skill.git
cp -r best-year-skill/skills/best-year ~/.claude/skills/
```

## Benutzen

Neuen Chat öffnen und einfach erzählen, zum Beispiel per Diktierfunktion:

> Das sind meine Ziele für 2027: Ich will endlich einen Halbmarathon laufen, auf Instagram 100.000 Follower schaffen und Spanisch lernen. Bau mir eine App, die mich dranhält.

Claude stellt ein paar kurze Rückfragen (Warum, Startpunkt, Zeit pro Woche, was dich bisher gestoppt hat, Einsatz, Coach-Ton), baut den Plan und veröffentlicht die App als Artefakt. Am Handy findest du sie in der Claude-App unter **Artefakte**.

Ändern geht jederzeit im selben Chat: „Laufen nur noch zweimal pro Woche“ oder „Erhöh den Einsatz auf 100 €“. Dein Verlauf bleibt erhalten.

## Hinweise

- **Speichern:** In der Claude-App liegen deine Einträge privat in deinem Claude-Konto, auf jedem Gerät gleich (Pro, Max, Ultra, Team, Enterprise). Im Free-Plan und in Claude Code speichert die App nur im Browser; über das Zahnrad kannst du eine Sicherung kopieren.
- **Coach:** Der Coach nutzt Claude in deinem eigenen Konto und zählt zu deinen Nutzungslimits. Beim ersten Mal fragt Claude um Erlaubnis. Ohne Erlaubnis antwortet die App mit deinen Wenn-dann-Plänen.
- **Einsatz:** Die App bewegt kein Geld. Sie rechnet nur aus, ob du deine Woche gehalten hast. Das Überweisen machst du selbst, deshalb sag deiner Vertrauensperson vorher Bescheid.
- Die App ist kein Ersatz für ärztlichen oder therapeutischen Rat.

## Lizenz

MIT. Schriften: Caveat und Inter unter der SIL Open Font License (siehe `skills/best-year/assets/fonts`).
