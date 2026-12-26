"""Prueft das Umhaengen der Fahrersitze an einem nachgebauten Modell."""
from pathlib import Path

from lupa import LuaRuntime

SCRIPT = Path(__file__).resolve().parents[1] / "ein_lokfuehrer_1/res/scripts/ein_lokfuehrer.lua"

MODEL = """
local function at(x) return { 1,0,0,0, 0,1,0,0, 0,0,1,0, x,0,0,1 } end
return function(passengers)
  local seats = {
    { group = 0, crew = true, forward = true, transf = at(5) },
    { group = 0, crew = true, forward = false, transf = at(-5) },
  }
  if passengers then seats[3] = { group = 0, crew = false, transf = at(0) } end
  return {
    lods = { { node = { children = { { transf = at(2) }, { transf = at(-2) } } } } },
    metadata = {
      seatProvider = { seats = seats },
      railVehicle = { configs = { { frontForwardParts = { 1 }, frontBackwardParts = { 2 } } } },
    },
  }
end
"""


def run(passengers):
    lua = LuaRuntime()
    mod = lua.execute(SCRIPT.read_text(encoding="utf-8"))
    data = lua.execute(MODEL)(passengers)
    mod.apply("test.mdl", data)
    return data.metadata


def test_railcar():
    md = run(True)
    front, back, guest = (md.seatProvider.seats[i] for i in (1, 2, 3))
    assert (front.group, back.group, guest.group) == (1, 2, 0)
    # Lage bleibt: Knoten bei +-2, also Sitz relativ dazu bei +3 und -3
    assert (front.transf[13], back.transf[13]) == (3, -3)
    assert md.cameraConfig.positions[1].group == 0


def test_locomotive_unchanged():
    md = run(False)
    assert md.seatProvider.seats[1].group == 0
    assert md.cameraConfig is None


if __name__ == "__main__":
    test_railcar()
    test_locomotive_unchanged()
    print("ok")
