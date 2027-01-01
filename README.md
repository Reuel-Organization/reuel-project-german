# Reuel Project: die Bibel auf Deutsch

Eine vollständige Bibel in heutigem Deutsch, übersetzt aus dem Hebräischen, Aramäischen und Griechischen. Alle 66 Bücher, 31.102 Verse, frei für alle.

> <sup>16</sup> Denn so hat Gott die Welt geliebt, dass er seinen einzigen Sohn gab, damit jeder, der an ihn glaubt, nicht verloren geht, sondern ewiges Leben hat.
>
> [Johannes 3](books/43-Johannes.md#kapitel-3)

**[Jetzt lesen](books)** · [1. Mose](books/01-1-Mose.md) · [Psalmen](books/19-Psalmen.md) · [Johannes](books/43-Johannes.md) · Englische Schwesterausgabe: [reuel-project-english](https://github.com/Reuel-Organization/reuel-project-english)

*In English: a complete Bible in today's German, translated from the Hebrew, Aramaic and Greek with AI, not yet approved by a person. Free under CC BY-SA 4.0.*

## Bitte zuerst lesen

- **Diese Bibel wurde mit KI übersetzt**, direkt aus dem Urtext. Danach wurde sie ein zweites Mal von Anfang bis Ende durchgelesen, ebenfalls mit KI.
- **Noch hat kein Mensch ein Kapitel geprüft und freigegeben.** Sobald Kapitel gelesen und freigegeben sind, steht hier, welche.
- Vergleiche sie deshalb mit einer bewährten Übersetzung, bevor du damit lehrst oder etwas auf ein einzelnes Wort stützt. Wenn du einen Fehler findest, sag uns bitte Bescheid (siehe unten).

## Was sie besonders macht

- **Nichts fehlt.** Jedes der 446.414 Wörter des Urtextes hat seinen Platz im deutschen Satz oder ist offen als Wort gekennzeichnet, das im Deutschen nicht ausgedrückt wird. Das kannst du selbst nachprüfen: `python3 check.py`.
- **Heutige Sprache.** Wörter und Sätze, die man mit vierzehn sofort versteht.
- **So wörtlich, wie gutes Deutsch es erlaubt.** Wo die wörtliche Wiedergabe missverständlich wäre, sagt der Text, was gemeint ist, und eine Anmerkung nennt den genauen Wortlaut.
- **Gottes eigene Worte sind gekennzeichnet**, in beiden Testamenten: was der Vater, der Sohn oder der Heilige Geist direkt sagt. Die Dateien für Bibelprogramme enthalten diese Markierungen, sodass man sie rot anzeigen kann. GitHub selbst kann im Text keine Farben zeigen.
- **Anmerkungen** erklären Wortspiele, Maße, den genauen Wortlaut und Stellen, an denen alte Handschriften voneinander abweichen. In `books/` zeigt ein <sup>†</sup>, dass am Ende des Kapitels eine Anmerkung steht.

## Die Dateien

| Ordner | Was es ist | Für wen |
|---|---|---|
| [`books/`](books) | Der Text mit seinen Anmerkungen, eine Seite für jedes Buch | Zum Lesen hier auf GitHub |
| [`usfm/`](usfm) | Dasselbe in USFM, dem üblichen Format für Bibelprogramme; Gottes Worte stehen zwischen `\wj` und `\wj*`, auch im Alten Testament | Bibel-Apps und Druck |
| [`json/`](json) | Dasselbe als JSON, ein Vers pro Zeile | Zum Programmieren |
| [`aligned/`](aligned) | Die Übersetzung mit der Nummer des Urtextwortes hinter jedem Wort | Zum Prüfen und Verbessern der Übersetzung |
| [`original/`](original) | Die hebräischen, aramäischen und griechischen Wörter mit diesen Nummern | Ebenso |

**So liest man `aligned/`:** `Am Anfang1 schuf2 Gott3~4 den Himmel5` heißt: Aus Wort 1 des Verses wurde „Am Anfang“, aus Wort 2 „schuf“, aus Wort 3 „Gott“. `~4` ist ein Wort, das im Deutschen nicht ausgedrückt wird. `ist^` ist ein Wort, das nur die deutsche Grammatik braucht. `⟦ ⟧` Gott spricht, `[[ ]]` eine Anmerkung, `¶` ein Absatz, `¶q` ein Gedicht oder Lied, ` / ` eine neue Zeile. Vers 0 ist die Überschrift eines Psalms.

**In `json/`:** `start` sagt, wie ein Vers beginnt (`p` ein Absatz, `q` ein Gedicht, `l` eine neue Zeile desselben Gedichts, leer: Der Vers geht in derselben Zeile weiter). `god` enthält die Stellen im Text, an denen Gott spricht, jeweils als erstes Zeichen und das Zeichen nach dem letzten, gezählt ab 0.

Die Verse sind wie in den meisten englischen Bibeln gezählt. Wo die hebräische Bibel (und mit ihr viele deutsche Bibeln) anders zählt, nennt `original/` ihre Nummer: `1:17 (=2:1)`.

## Woher der Text kommt

- **Altes Testament:** Westminster Leningrad Codex, nach einer hebräischen Handschrift von etwa 1008. Gemeinfrei, [von eBible.org](https://ebible.org/find/details.php?id=hebwlc).
- **Neues Testament:** Textus Receptus, der griechische Text hinter der alten Lutherbibel und der King-James-Bibel. Gemeinfrei, [von eBible.org](https://ebible.org/find/details.php?id=grctr). Er enthält alle Verse, die moderne Ausgaben weglassen oder einklammern; wo den ältesten Handschriften etwas fehlt, sagt es eine Anmerkung.
- **Wortdaten:** Die Einteilung der Wörter, ihre Grundformen, Bedeutungen und ihre Grammatik wurden in den freien Daten von [STEP Bible](https://www.STEPBible.org) nachgeschlagen (Tyndale House, Cambridge, [CC BY 4.0](https://github.com/STEPBible/STEPBible-Data)). Diese Dateien sind nicht Teil dieses Repositorys.
- Aus urheberrechtlich geschützten Übersetzungen wurde kein Wortlaut übernommen.

Der Name Gottes, die vier Buchstaben JHWH, ist mit „der HERR“ wiedergegeben, wie in der Lutherbibel.

## Einen Fehler gefunden? Einen besseren Vorschlag?

Bitte [eröffne ein Issue](https://github.com/Reuel-Organization/reuel-project-german/issues) und nenne den Vers, was daran falsch ist und, wenn du kannst, warum: welches Wort im Urtext, welches Wörterbuch oder welche andere Übersetzung. Besonders willkommen sind Hinweise von Menschen, die Hebräisch oder Griechisch lesen.

Wer sich mit GitHub auskennt, kann auch einen Pull Request mit seinem Wortlaut in [`aligned/`](aligned) öffnen; die anderen Dateien werden daraus erzeugt.

Niemand außer dem Eigentümerkonto dieses Projekts kann den Text hier ändern. Jeder Vorschlag wird zuerst angesehen, und nur was angenommen wird, kommt hinein. Was du vorschlägst, steht unter derselben Lizenz wie der Rest.

## Lizenz

© 2026–2027 Reuel Project. Die Übersetzung und ihre Anmerkungen sind frei unter [Creative Commons Namensnennung – Weitergabe unter gleichen Bedingungen 4.0](LICENSE) (CC BY-SA 4.0). Du darfst sie kopieren, drucken, weitergeben, verkaufen und verändern, solange du

1. die Quelle nennst, zum Beispiel: „Reuel Project, CC BY-SA 4.0, github.com/Reuel-Organization/reuel-project-german“,
2. angibst, wenn du etwas geändert hast, und
3. deine veränderte Fassung unter derselben Lizenz weitergibst.

Die hebräischen, aramäischen und griechischen Texte sind gemeinfrei.
