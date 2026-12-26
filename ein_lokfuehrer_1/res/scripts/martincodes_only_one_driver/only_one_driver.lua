-- Attaches the driver seats of railcars to the headlights. The game only shows those
-- at the head of a train, and with them the seat and the driver in it.
local M = {}

local ID = { 1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1 }

-- 4x4 matrices, column-major, translation in 13..15
local function mul(a, b)
	local r = {}
	for col = 0, 3 do
		for row = 1, 4 do
			local v = 0
			for k = 0, 3 do v = v + a[k * 4 + row] * b[col * 4 + k + 1] end
			r[col * 4 + row] = v
		end
	end
	return r
end

local function inverse(m)
	local a, b, c, d, e, f, g, h, i = m[1], m[5], m[9], m[2], m[6], m[10], m[3], m[7], m[11]
	local det = a * (e * i - f * h) - b * (d * i - f * g) + c * (d * h - e * g)
	if math.abs(det) < 1e-9 then return nil end
	local r = {
		(e * i - f * h) / det, (f * g - d * i) / det, (d * h - e * g) / det, 0,
		(c * h - b * i) / det, (a * i - c * g) / det, (b * g - a * h) / det, 0,
		(b * f - c * e) / det, (c * d - a * f) / det, (a * e - b * d) / det, 0,
		0, 0, 0, 1,
	}
	for row = 1, 3 do
		r[12 + row] = -(r[row] * m[13] + r[4 + row] * m[14] + r[8 + row] * m[15])
	end
	return r
end

-- World transform of every node, numbered like the game does: from 0, the node first, then its children
local function worldTransforms(root)
	local list, n = {}, 0
	local function walk(node, parent)
		local world = mul(parent, node.transf or ID)
		list[n] = world
		n = n + 1
		for _, child in ipairs(node.children or {}) do walk(child, world) end
	end
	walk(root, ID)
	return list
end

function M.apply(fileName, data)
	local md = data.metadata
	local sp = md and md.seatProvider
	local config = md and md.railVehicle and md.railVehicle.configs and md.railVehicle.configs[1]
	local lod = data.lods and data.lods[1]
	if not (sp and sp.seats and config and lod and lod.node) then return data end

	-- Railcars only: driver and passengers. Locomotives stay as they are.
	local passengers = false
	for _, seat in ipairs(sp.seats) do
		if not seat.crew then passengers = true end
	end
	local front = config.frontForwardParts and config.frontForwardParts[1]
	local back = config.frontBackwardParts and config.frontBackwardParts[1]
	if not (passengers and front and back) then return data end

	local world = worldTransforms(lod.node)
	local cameras = {}
	for _, seat in ipairs(sp.seats) do
		if seat.crew then
			local target = front
			if seat.forward == false then target = back end
			local old = world[seat.group or 0]
			local inv = world[target] and inverse(world[target])
			if old and inv and seat.transf then
				-- Camera on the previous node, which is always visible
				local eye = {}
				for k = 1, 16 do eye[k] = seat.transf[k] end
				eye[15] = eye[15] + 1.2
				cameras[#cameras + 1] = { group = seat.group or 0, transf = eye, fov = 75 }
				-- The seat stays where it was
				seat.transf = mul(inv, mul(old, seat.transf))
				seat.group = target
			end
		end
	end

	-- Without its own camera, riding along can crash the game while the seat is hidden
	if #cameras > 0 and not md.cameraConfig then
		md.cameraConfig = { positions = cameras }
	end
	return data
end

return M
