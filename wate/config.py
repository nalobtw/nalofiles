font = "Gallant Raster Term:size=18"
pad = "12x12"
size = "96x36"
scrollback = 1000
shell = "/usr/local/bin/kwsh"
term = "xterm-256color"
title = "wate"
app_id = "wate"
alpha: float = 1.0
process_saver = False

class Mouse:
    hide_when_typing: bool = True

class Cursor:
    style: str = "block"
    color: str = ""

class Colors:
    bg: str = "0x180507ff"
    fg: str = "0xB08D8Bff"

class Ansi_Colors:
    regular0: str = "0x1D090Aff"
    regular1: str = "0xB0585Cff"
    regular2: str = "0x7F8F6Eff"
    regular3: str = "0xB89A62ff"
    regular4: str = "0x6D7F9Aff"
    regular5: str = "0xA0678Aff"
    regular6: str = "0x6E9490ff"
    regular7: str = "0xAF8D8Bff"
    bright0: str = "0x59393Bff"
    bright1: str = "0xCF7A7Eff"
    bright2: str = "0x9FB08Aff"
    bright3: str = "0xD1B57Cff"
    bright4: str = "0x8B9FBAff"
    bright5: str = "0xBD86A8ff"
    bright6: str = "0x8FB3AEff"
    bright7: str = "0xD6C0B5ff"

class Selection_Links_colors:
    selection_bg: str = "0xB08D8Bff"
    selection_fg: str = "0x180507ff"
    urls: str = "0xD6C0B5"

keys = [
    ["CTRL", "equal", "fontsize", 1],
    ["CTRL", "minus", "fontsize", -1],
]

buttons = [
    ["CTRL", "wheel_up", "fontsize", 1],
    ["CTRL", "wheel_down", "fontsize", -1],
]
