"""Checks how driver seats are re-attached, using a minimal fake model."""
from pathlib import Path

from lupa import LuaRuntime

ROOT = Path(__file__).resolve().parents[1] / "ein_lokfuehrer_1"
NAMESPACE = "martincodes_only_one_driver"
SCRIPT = ROOT / "res/scripts" / NAMESPACE / "only_one_driver.lua"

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
    # Position is kept: nodes at +-2, so the seats are at +3 and -3 relative to them
    assert (front.transf[13], back.transf[13]) == (3, -3)
    assert md.cameraConfig.positions[1].group == 0


def test_locomotive_unchanged():
    md = run(False)
    assert md.seatProvider.seats[1].group == 0
    assert md.cameraConfig is None


def test_scripts_are_namespaced():
    # require() names are shared by all active mods, so every script needs our own folder
    scripts = ROOT / "res/scripts"
    assert all(p.relative_to(scripts).parts[0] == NAMESPACE for p in scripts.rglob("*.lua"))
    assert f'require "{NAMESPACE}/only_one_driver"' in (ROOT / "mod.lua").read_text(encoding="utf-8")


if __name__ == "__main__":
    test_railcar()
    test_locomotive_unchanged()
    test_scripts_are_namespaced()
    print("ok")
