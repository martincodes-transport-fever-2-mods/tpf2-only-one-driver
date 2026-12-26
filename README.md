# Only One Driver

A mod for **Transport Fever 2**: coupled railcars show a driver only at the head of the train, not one in every car.

> **Status:** tested in the game by the author. Vehicles from other mods are only covered if they meet the conditions below.

The game gives every railcar its own driver. This mod attaches the driver seats to the headlights, which the game only shows at the ends of a train. Driving forward the driver sits at the front, after reversing at the new head.

- Purely visual. Capacity, speed and costs stay the same.
- Existing trains do not need to be replaced.
- Also applies to railcars from other mods.

**Which vehicles are changed:** rail vehicles that have both a driver seat and passenger seats, and separate front lights for both directions. Locomotives without passenger seats stay as they are. In the base game, the Shinkansen, the Re 450 and one TGV middle car have no matching parts and stay unchanged.

The mod adds a ride-along camera to changed vehicles that have none, so the camera never depends on a hidden part.

**Manual installation:** copy `ein_lokfuehrer_1` to `<Steam>/userdata/<ID>/1066780/local/mods/` and activate the mod when loading a game.

## Development

The logic lives in [`only_one_driver.lua`](ein_lokfuehrer_1/res/scripts/martincodes_only_one_driver/only_one_driver.lua) and runs once per model while the game loads it.

```bash
pip install lupa
python3 tests/test_mod.py
```
