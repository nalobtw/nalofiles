autostart = [
    "fetchit",
]

class PS1_settings:
    ps1_mini_shell = {
        "_pwd": {
            "spawn": "pwd",
            "!homedir": "~",
            "color": "0x59393Bff"
        },
        "_dollar": {
            "spawn": "echo $",
            "color": "0xB08D8Bff"
        },
    }

    PS1 = "[_pwd] [_dollar] "
    PS2 = "> "

class Syntax_lightning_settings:
    syn_mistake: str = "0xB0585Cff"
    syn_correct: str = "0x7F8F6Eff"
    syn_element_string: str = "0xB89A62ff"
    syn_element_int: str = "0x6D7F9Aff"
    syn_operators: str = "0xA0678Aff"
    syn_tablet: str = "0x6E9490ff"

aliases = {
    "progressive": "dbus-run-session progressive",
    "ls": "ls --color=auto",
}

keys = [
    ["CTRL", "l", "spawn", "clear"],
    ["NONE", "Up", "history", 1],
    ["NONE", "Down", "history", -1],
]
