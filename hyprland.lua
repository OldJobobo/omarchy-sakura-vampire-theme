-- Sakura Vampire — Lacquer Noir (rose-to-cyan border gradient, plum glass blur)

local activeBorderColor = {
	colors = { "rgba(D83A66ee)", "rgba(F05C7Acc)", "rgba(A9E1DAaa)", "rgba(F05C7Acc)" },
	angle = 35,
}
local inactiveBorderColor = "rgb(2D111B)"
local shadowColor = "rgba(2A0714dd)"
local shadowInactiveColor = "rgba(16060C99)"

hl.config({
	general = {
		col = {
			active_border = activeBorderColor,
			inactive_border = inactiveBorderColor,
		},
	},
	group = {
		col = {
			border_active = activeBorderColor,
			border_inactive = inactiveBorderColor,
		},
	},
	decoration = {
		rounding = 6,
		active_opacity = 0.88,
		inactive_opacity = 0.76,
		blur = {
			enabled = true,
			size = 3,
			passes = 3,
			noise = 0.01,
			contrast = 1.08,
			brightness = 0.92,
			vibrancy = 0.14,
			vibrancy_darkness = 0.35,
		},
		shadow = {
			enabled = true,
			range = 22,
			render_power = 4,
			color = shadowColor,
			color_inactive = shadowInactiveColor,
			offset = "0 3",
		},
	},
})
