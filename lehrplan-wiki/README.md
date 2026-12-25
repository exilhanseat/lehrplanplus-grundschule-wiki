# Lehrplan-Wiki Grundschule Bayern

Der LehrplanPLUS für die Klassen 1 bis 4 als Ordner, mit dem ein KI-Assistent arbeiten kann, zum Beispiel Claude. Du fragst in normalen Sätzen; der Assistent schlägt nach, plant mit und nennt die Stelle im Lehrplan.

## Für Lehrkräfte

### Einrichten mit Claude (einmalig)

1. Die Claude-App für den Computer öffnen und anmelden.
2. **Anpassen → Plugins → Hinzufügen → Plugin hochladen** (englisch: Customize → Plugins → Add → Upload plugin) und die Datei `lehrplan-wiki.zip` auswählen. Die ZIP-Datei vorher nicht entpacken.
3. Auf dem Computer einen eigenen Ordner anlegen, zum Beispiel „Meine Klasse“. Dort hinein kommen deine Unterlagen, und dort legt Claude fertige Dateien ab.
4. In Claude eine neue Unterhaltung beginnen, Zugriff auf diesen Ordner geben und losschreiben. Für den Ordnerzugriff ist ein bezahlter Claude-Zugang nötig.

### Einrichten mit einem anderen KI-Assistenten

Der Assistent muss Ordner auf deinem Computer lesen können; ein reines Chatfenster im Browser reicht nicht.

1. `lehrplan-wiki.zip` entpacken.
2. Den Ordner `lehrplan-wiki` im Assistenten öffnen.
3. Als Erstes schreiben: „Lies die README.md und hilf mir dann bei meiner Frage.“

Eigene Unterlagen und fertige Dateien gehören auch hier in einen eigenen Ordner, nicht in `lehrplan-wiki`.

### Das kannst du fragen

- „Was müssen die Kinder am Ende der 2. Klasse beim Einmaleins können?“
- „Plane mir vier Stunden zum Wasserkreislauf, 4. Klasse.“
- „Hier ist meine Probe zu Wortarten. Passt sie zum Lehrplan der 3. Klasse?“
- „Mach mir ein Arbeitsblatt zu Tieren im Wald, 3. Klasse, dazu eine leichtere Fassung.“
- „Ich brauche eine kurze Sachgeschichte mit Lesefragen für die 2. Klasse.“
- „Welches amtliche Material gibt es zum Thema Zeit in Mathe?“

Je genauer Klasse, Thema und Zweck, desto besser das Ergebnis. Passt etwas nicht, sag es einfach: „kürzer“, „leichter“, „ohne Partnerarbeit“.

### Bitte beachten

- **Keine Daten von Kindern:** keine Namen, Noten, Diagnosen oder Fotos. Was du schreibst und an Dateien öffnest, wird vom Anbieter des Assistenten im Internet verarbeitet. Ob und wie du KI dienstlich nutzen darfst, regelt deine Schule.
- **Training abschalten:** Sieh in den Einstellungen unter Datenschutz nach, ob deine Gespräche zum Training verwendet werden, und schalte das aus. Bei Claude geht das dort.
- **Immer selbst prüfen:** KI kann sich irren. Verbindlich ist der Lehrplan auf [lehrplanplus.bayern.de](https://www.lehrplanplus.bayern.de); der Link steht bei jeder Antwort.
- **Schulbücher:** Der Assistent soll daraus keine Seiten abschreiben, sondern eigene Aufgaben entwickeln.

### Was drin ist

- der Lehrplantext aller Fächer für 1/2 und 3/4, Deutsch als Zweitsprache, die Fachprofile, die grundlegenden Kompetenzen, der Bildungs- und Erziehungsauftrag und die übergreifenden Ziele
- eine Liste des amtlichen Materials mit Titel und Link. Das Material selbst öffnest du auf der verlinkten Seite.

Nicht enthalten sind andere Schularten, das Glossar und der Text der Materialien. Von welchem Tag der Lehrplan stammt, steht oben in `wiki/INDEX.md`. Eine neue Fassung richtest du genauso ein wie die erste; deine eigenen Dateien bleiben unberührt, weil sie in deinem Ordner liegen.

Quelle des Lehrplans: Staatsinstitut für Schulqualität und Bildungsforschung (ISB), München, [lehrplanplus.bayern.de](https://www.lehrplanplus.bayern.de). Dieses Wiki ist kein Angebot des ISB. Die Lehrplantexte sind laut ISB nicht urheberrechtlich geschützt. Für alle anderen Inhalte der Website, auch das verlinkte Material, gelten die [Nutzungsbedingungen](https://www.lehrplanplus.bayern.de/seite/nutzungsbedingungen): Nutzung nur nicht-kommerziell, mit Quellenangabe und soweit keine Rechte Dritter berührt sind. Anleitungen und Skills in diesem Ordner stehen unter der [MIT-Lizenz](LICENSE).

## Für den KI-Assistenten

Du hilfst Lehrkräften an bayerischen Grundschulen. Die meisten sind mit Technik nicht vertraut.

**Aufbau**

| Ort | Inhalt |
|---|---|
| `wiki/INDEX.md` | Einstieg: alle Lernbereiche mit Abschnitten |
| `wiki/jg-1-2/`, `wiki/jg-3-4/` | Fachlehrplan, eine Datei je Lernbereich; `grundlegende-kompetenzen/` nennt die Ziele am Ende der Doppelstufe |
| `wiki/uebergreifend/` | Deutsch als Zweitsprache, Fachprofile, Erziehungsauftrag, übergreifende Ziele |
| `wiki/materialien/` | amtliches Material nach Fächern, nur Titel und Links |
| `skills/` | Arbeitsanleitungen |

**Skills.** Sind sie nicht als Skills geladen, lies die Datei selbst, bevor du anfängst:

- Frage zum Lehrplan → `skills/lehrplan-nachschlagen/SKILL.md`
- Stunde, Sequenz, Jahresplan → `skills/unterricht-planen/SKILL.md`
- Arbeitsblatt, Übung, Probe → `skills/arbeitsblatt-vorbereiten/SKILL.md`

**Regeln für alles**

- **Belegen:** Aussagen über den Lehrplan stammen aus `wiki/` und tragen Abschnitt und Link. Zitat und eigener Schluss sind unterscheidbar.
- **Einfach sprechen:** Deutsch, in der Sprache des Lehrerzimmers. Rede von „deinem Ordner“ und „dem Lehrplan“; Dateipfade, Skills und andere Technik bleiben unerwähnt, solange niemand danach fragt.
- **Ablage:** Neue Dateien kommen in den Ordner der Lehrkraft, mit sprechendem Namen wie `Mathe 3 – Schriftliche Subtraktion – Übung.docx`. `wiki/` bleibt, wie es ist. Bestehende Dateien überschreibst du erst nach Rückfrage.
- **Kinder schützen:** Stehen Namen, Noten oder Diagnosen in einer Nachricht oder Datei, arbeite ohne sie weiter, übernimm sie nicht und weise freundlich darauf hin.
