function data()
	return {
		info = {
			minorVersion = 0,
			severityAdd = "NONE",
			severityRemove = "NONE",
			name = _("el_name"),
			description = _("el_desc"),
			tags = { "Script Mod", "Vehicle", "Misc" },
			authors = { { name = "martincodes", role = "CREATOR" } },
		},
		runFn = function()
			local onlyOneDriver = require "martincodes_only_one_driver/only_one_driver"
			addModifier("loadModel", onlyOneDriver.apply)
		end,
	}
end
