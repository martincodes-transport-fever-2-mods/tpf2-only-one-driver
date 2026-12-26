# Only One Driver / Nur ein Lokführer

A mod for **Transport Fever 2**: coupled railcars show a driver only at the head of the train, not one in every car.

[English](#english) · [Deutsch](#deutsch) · [Development](#development)

> **Status:** tested in the game by the author. Vehicles from other mods are only covered if they meet the conditions below.

## English

The game gives every railcar its own driver. This mod attaches the driver seats to the headlights, which the game only shows at the ends of a train. Driving forward the driver sits at the front, after reversing at the new head.

- Purely visual. Capacity, speed and costs stay the same.
- Existing trains do not need to be replaced.
- Also applies to railcars from other mods.

**Which vehicles are changed:** rail vehicles that have both a driver seat and passenger seats, and separate front lights for both directions. Locomotives without passenger seats stay as they are. In the base game, the Shinkansen, the Re 450 and one TGV middle car have no matching parts and stay unchanged.

The mod adds a ride-along camera to changed vehicles that have none, so the camera never depends on a hidden part.

**Manual installation:** copy `ein_lokfuehrer_1` to `<Steam>/userdata/<ID>/1066780/local/mods/` and activate the mod when loading a game.

## Deutsch

Das Spiel setzt in jeden Triebwagen einen eigenen Fahrer. Dieser Mod hängt die Fahrersitze an die Stirnlichter, die das Spiel nur an den Zugenden zeigt. Vorwärts sitzt der Fahrer vorne, nach dem Wenden an der neuen Spitze.

- Rein optisch. Kapazität, Tempo und Kosten bleiben gleich.
- Bestehende Züge müssen nicht ausgetauscht werden.
- Wirkt auch auf Triebwagen aus anderen Mods.

**Welche Fahrzeuge geändert werden:** Schienenfahrzeuge mit Fahrersitz und Fahrgastsitzen, die für beide Richtungen eigene Stirnlichter haben. Loks ohne Fahrgastsitze bleiben, wie sie sind. Im Grundspiel fehlen die passenden Teile beim Shinkansen, bei der Re 450 und bei einem TGV-Mittelwagen; dort ändert sich nichts.

Geänderte Fahrzeuge ohne eigene Mitfahrkamera bekommen eine, damit die Kamera nie an einem ausgeblendeten Teil hängt.

**Installation von Hand:** den Ordner `ein_lokfuehrer_1` nach `<Steam>/userdata/<ID>/1066780/local/mods/` kopieren und den Mod beim Laden aktivieren.

## Development

The logic lives in [`ein_lokfuehrer.lua`](ein_lokfuehrer_1/res/scripts/ein_lokfuehrer.lua) and runs once per model while the game loads it.

```bash
pip install lupa
python3 tests/test_mod.py
```
