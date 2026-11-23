from pathlib import Path
import string

SEVERITY = {
	"info": "#E7CE53",
	"warning": "#E7A853",
	"error": "#ff6f6b",
}

BACKGROUND_GRADIENT = {
	"stop0": "#4d414f",
	"stop1": "#322734",
}

BACKGROUND_GRADIENT_BLUE = {
	"stop0": "#46414f",
	"stop1": "#2e2936",
}

PALETTE = {
	"windowtext": "#efedf0",
	"button": "#252127",
	"light": "#342f39",
	"midlight": "#2d2830",
	"dark": "#121014",
	"mid": "#1b181c",
	"text": "#efedf0",
	"brighttext": "#ffffff",
	"buttontext": "#efedf0",
	"base": "#1b181c",
	"window": "#121014",
	"shadow": "#000000",
	"highlight": "#342f39",
	"highlightedtext": "#efedf0",
	"link": "#0000ff",
	"linkvisited": "#ff00ff",
	"alternatebase": "#252127",
	"tooltipbase": "#2d2830",
	"tooltiptext": "#efedf0",
	"placeholdertext": "#bab0c2",
	"accent": "#766a7f",
	"border": "#4d4553"
}

def load_stylesheet(filename):
	stylesheet_text = Path(__file__).with_name(filename).read_text()
	assets = str(Path(__file__).parent)
	reformatted_stylesheet = string.Template(stylesheet_text).substitute({**SEVERITY, **BACKGROUND_GRADIENT_BLUE, **PALETTE},
	                                                                     assets=assets)
	return reformatted_stylesheet