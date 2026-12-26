# nalo's progressive config :P

class Appearance:
    sloppyfocus = True                                     # focus follows the mouse
    bypass_surface_visibility = False                      # keep idle inhibitors working when hidden
    rootcolor = "0x180507ff"                               # the void behind everything
    fullscreen_bg = "0x180507ff"
    rootimage = "~/.local/share/backgrounds/sea.png"       # wallpaper ("" = none); a broken file is not applied
    rootimage_zoom = 1.2                                   # wallpaper magnification at zoom_max relative to zoom_min (1.0 = never zooms)
    rootimage_pan = 0.12                                   # share of the camera movement the wallpaper follows (0 = fixed)
    rootimage_animations = True
    rootimage_stars_visible = False
    scenefx_opacity_inactive = 1.0
    scenefx_opacity_active = 1.0
    scenefx_shadow = True
    scenefx_shadow_color = "0x0E0202ff"
    scenefx_shadow_color_focus = "0x0E0202b0"
    scenefx_shadow_blur_sigma = 20
    scenefx_shadow_blur_sigma_focus = 30
    scenefx_corner_radius = 0

    
# number of tags (workspaces) of every monitor, 1..32. Every tag keeps its own windows, zoom, view and mode (space/orbital).
tags = 6


class Blur:
    blur = False
    blur_xray = True
    blur_radius = 6
    blur_num_passes = 3
    blur_noise = 0.03
    blur_brightness = 0.9
    blur_contrast = 0.9
    blur_saturation = 1.2


class Border_Details:
    # base border (borderpx), "start" ring (outer) and "end" ring (inner)
    borderpx = 0
    borderspx = 3
    borderepx = 3
    borderspx_offset = 0
    borderepx_negative_offset = 0
    border_color_type = "BrdStartEnd"    # BrdOriginal, BrdStart, BrdEnd, BrdStartEnd
    urgentcolor = "0xB0585Cff"
    bordercolor = "0x59393Bff"
    focuscolor = "0xB08D8Bff"
    borderscolor = "0x59393Bff"
    borders_focuscolor = "0xB08D8Bff"
    borders_urgentcolor = "0xB0585Cff"
    borderecolor = "0x180507ff"
    bordere_focuscolor = "0x180507ff"
    bordere_urgentcolor = "0x180507ff"


class Animations:
    animation_type_open = "fade"         # zoom, fade, none
    animation_type_close = "fade"
    zoom_initial_ratio = 1.0
    fadein_begin_opacity = 0.0
    fadeout_begin_opacity = 1.0
    animation_duration_open = 300
    animation_duration_close = 240
    animation_duration_focus = 300
    animation_duration_camera = 600      # flying to a planet
    animation_duration_mode = 600        # 2D <-> 3D switch
    animation_duration_zoom = 600        # zoom in / out steps
    animation_duration_impact = 600      # collision shockwave and pulse
    animation_duration_orbit = 600       # orbit rings fading in and out
    animation_duration_color = 600       # rootcolor / star_color / starfield / rootimage after a reload
    animation_type_tag = "fade"          # slide, fade, zoom, none
    animation_duration_tag = 600         # tag switch
    tag_slide_distance = 1.0             # slide: distance in monitor widths
    tag_slide_fadeout = 1.0              # slide: opacity the leaving windows end with (1.0 = no fade)
    tag_slide_fullview = True
    tag_animation_only_open = True
    animation_duration_fly = 300
    animation_curve_color = "0.4, 0.0, 0.2, 1.0"
    animation_curve_tag = "0.28, 0.67, 0.28, 1.04"
    animation_curve_open = "0.0,0.0,0.2,1.0"
    animation_curve_close = "0.0, 0.0, 0.2, 1.0"
    animation_curve_focus = "0.46, 1.0, 0.29, 0.99"
    animation_curve_camera = "0.46, 1.0, 0.29, 0.99"
    animation_curve_mode = "0.65, 0.0, 0.35, 1.0"
    animation_curve_impact = "0.22, 1.0, 0.36, 1.0"
    animation_curve_opafadein = "0.46, 1.0, 0.29, 0.99"
    animation_curve_opafadeout = "0.5, 0.5, 0.5, 0.5"


class Input:
    modkey = "super"                     # "super" or "alt": what MODKEY means
    keyboard_layout = "gb"               # e.g. "us,ru"
    repeat_rate = 24
    repeat_delay = 600
    cursor_size = 20
    cursor_theme = "Adwaita"
    tap_to_click = True
    tap_and_drag = True
    drag_lock = True
    natural_scrolling = False
    disable_while_typing = True
    left_handed = False
    middle_button_emulation = False
    scroll_method = "LIBINPUT_CONFIG_SCROLL_2FG"
    click_method = "LIBINPUT_CONFIG_CLICK_METHOD_BUTTON_AREAS"
    send_events_mode = "LIBINPUT_CONFIG_SEND_EVENTS_ENABLED"
    accel_profile = "LIBINPUT_CONFIG_ACCEL_PROFILE_ADAPTIVE"
    accel_speed = 0.0
    button_map = "LIBINPUT_CONFIG_TAP_MAP_LRM"
    swipe_min_threshold = 24


class Orbital:
    # planetary systems
    orbit_gap = 60                       # free space between bodies on an orbit
    orbit_speed = 6.0                    # satellite rotation, degrees/second (negative reverses)
    star_kepler = 1.0                    # stars: outer orbits are slower by (R1/Rk)^kepler
    inclination = 0.0                    # tilt of the orbit planes in degrees (visible in 3D)
    orbit_settle_rate = 6.0              # how fast radii and spacing ease after a change
    window_width = 900                   # size requested for new windows
    window_height = 600

    # orbit rings
    orbit_visible = True
    orbit_color = Border_Details.borderscolor
    orbit_opacity = 1.0
    orbit_thickness = 2.4                # pixels
    orbit_glow = True
    orbit_glow_width = 3.0
    orbit_glow_opacity = 0.12

    # physics
    mass_scale = 1.0                     # mass = window area (megapixels) * mass_scale
    collision_scale = 1.20               # collision radius = 0.5 * sqrt(w*h) * collision_scale
    drag = 2.4                           # air resistance (1/s); higher stops sooner
    stop_speed = 60.0                    # below this speed windows brake harder
    restitution = 0.90                   # bounciness 0..1
    max_speed = 6000.0
    collision_min_speed = 24.0           # gentler contacts do not break systems
    scatter = 0.90                       # how violently satellites fly apart on impact
    scatter_min = 240.0
    fling_gain = 1.0                     # multiplier for the throw speed when you let go
    fling_sample_ms = 90                 # window used to measure the throw speed

    # effects
    impact_effects = True                # shockwave ring and pulse on collisions
    impact_color = "0xB08D8Bff"
    pulse_strength = 0.060
    star_glow = True                     # stars get a warm glow
    star_glow_color = "0xB08D8Ba0"
    star_glow_sigma = 60
    starfield = True                     # parallax stars in the background (they fade in/out on reload)
    star_count = 120
    star_color = "0xB08D8Bff"            # colour of the background stars (fades on reload too)
    star_parallax = 1.0

    # camera
    start_mode = "space"                 # "space" (2D) or "orbital" (3D)
    zoom_min = 0.06
    zoom_max = 6.0
    zoom_step = 1.20
    camera_distance = 1200.0             # eye distance, controls perspective strength
    orbital_pitch = 24.0                 # 3D view angle in degrees (90 = top-down)
    orbital_yaw = 24.0
    fly_step = 240.0                     # distance of one fly_* key press
    rotate_step = 6.0                    # degrees of one camera_rotate_* key press
    follow_new_windows = False           # new windows become satellites of the focused system
    focus_fit = True                     # zoom so that the whole focused system fits
    focus_fit_ratio = 1.0


# commands started with the compositor.
autostart = [
    "pipewire",                          # automatically starts pipewire-pulse & wireplumber with it, so please configure all three accordingly
    "mako",
    "/usr/libexec/xdg-desktop-portal-wlr",
    "/usr/libexec/xdg-desktop-portal",
    "waybar",
]


# window rules. appid/title are glob patterns.
#   role: "auto" | "planet" | "star" | "satellite" | "float"
#   tag:  1..tags, the window opens on this tag (default: the current one)
rules = [
    {"appid": "launcher", "title": "launcher", "role": "star", "width": 420, "height": 720},
]


# outputs: [name substring or None, scale, transform, x, y]  (x/y -1: automatic)
monrules = [
    [None, 1.50, "WL_OUTPUT_TRANSFORM_NORMAL", -1, -1],
]


# keyboard: [modifiers, keysym, action, argument]
# modifiers are joined with "|": MODKEY SUPER ALT CTRL SHIFT.
# actions:
#   spawn killclient quit
#   togglemode detach togglestar focusnext focusprev focusparent focuschild
#   cameracenter cameraoverview camerareset zoomin zoomout flyforward flyback flyleft flyright
#   flyup flydown rotateleft rotateright rotateup rotatedown toggleorbits
#   orbitspeed(+/-degrees) togglefullscreen focusmon sendmon chvt
#   view(tag) tag(tag: move the focused window) cycletag(+1/-1)
keys = [
    ["MODKEY", "Escape", "quit", None],
    ["MODKEY", "End", "spawn", "loginctl poweroff"],
    ["MODKEY|SHIFT", "End", "spawn", "loginctl reboot"],
    ["MODKEY|ALT", "End", "spawn", "loginctl suspend"],
    
    ["MODKEY|SHIFT", "s", "togglemode", None],             # 2D <-> 3D
    ["MODKEY", "d", "detach", None],                       # satellite -> independent planet
    ["MODKEY", "o", "togglestar", None],                   # planet <-> star (individual orbits)
    ["MODKEY|ALT", "s", "toggleorbits", None],
    ["MODKEY", "x", "orbitspeed", "-2"],
    ["MODKEY|SHIFT", "x", "orbitspeed", "2"],
    ["MODKEY|SHIFT", "j", "planetstack", "-1"],            # next window of the system becomes the planet
    ["MODKEY|SHIFT", "k", "planetstack", "1"],
    ["MODKEY|SHIFT", "Left", "cycletag", "-1"],            # next / previous tag
    ["MODKEY|SHIFT", "Right", "cycletag", "1"],

    ["MODKEY", "Tab", "focusnext", None],
    ["MODKEY|SHIFT", "Tab", "focusprev", None],
    ["MODKEY", "r", "camerareset", None],
    ["MODKEY", "c", "cameracenter", None],
    ["MODKEY", "grave", "cameraoverview", None],           # zoom out to see every system, again to return
    ["MODKEY", "minus", "zoomout", None],
    ["MODKEY", "equal", "zoomin", None],
    ["MODKEY", "h", "flyleft", None],
    ["MODKEY", "j", "flyback", None],
    ["MODKEY", "k", "flyforward", None],
    ["MODKEY", "l", "flyright", None],
    ["MODKEY", "w", "flyup", None],
    ["MODKEY", "s", "flydown", None],
    ["MODKEY", "Left", "rotateleft", None],
    ["MODKEY", "Right", "rotateright", None],
    ["MODKEY", "Up", "rotateup", None],
    ["MODKEY", "Down", "rotatedown", None],

    ["MODKEY", "q", "killclient", None],
    ["MODKEY", "f", "togglefullscreen", None],
    ["NONE", "Print", "spawn", "~/.local/bin/screenshot"],

    ["MODKEY", "XF86Tools", "spawn", "wate -t settings vis ~/.config/progressive/config.py"],
    ["MODKEY|SHIFT", "r", "spawn", "pkill -SIGUSR2 waybar"],
    ["MODKEY", "t", "spawn", "wate"],
    ["MODKEY", "Space", "spawn", "wate -a launcher -t launcher fsel --detach"],
    ["MODKEY", "e", "spawn", "wate -t files nnn -He"],
    ["MODKEY", "b", "spawn", "librewolf"],
    ["MODKEY|SHIFT", "b", "spawn", "qutebrowser"],
    ["MODKEY", "m", "spawn", "wate -t music drift"],

    ["NONE", "XF86AudioRaiseVolume", "spawn", "wpctl set-volume -l 1.0 @DEFAULT_AUDIO_SINK@ 5%+"],
    ["NONE", "XF86AudioLowerVolume", "spawn", "wpctl set-volume @DEFAULT_AUDIO_SINK@ 5%-"],
    ["NONE", "XF86AudioMute", "spawn", "wpctl set-mute @DEFAULT_AUDIO_SINK@ toggle"],
    ["NONE", "XF86MonBrightnessUp", "spawn", "brightnessctl -d intel_backlight set +5%"],
    ["NONE", "XF86MonBrightnessDown", "spawn", "brightnessctl -d intel_backlight set 5%-"],
]


# virtual terminals: CTRL+ALT+F1..F12.
for vt in range(1, 13):
    keys.append(["CTRL|ALT", "F%d" % vt, "chvt", str(vt)])


# tags: MODKEY+1..9 shows a tag, MODKEY+SHIFT+1..9 sends the focused window there.
for n in range(1, 10):
    keys.append(["MODKEY", str(n), "view", str(n)])
    keys.append(["MODKEY|SHIFT", str(n), "tag", str(n)])


# mouse: [click target, modifiers, button, action, argument]
#   targets: ClkClient (over a window), ClkRoot (empty space)
#   actions: moveresize(move|resize) camerapan focusfly zoomin zoomout
buttons = [
    ["ClkClient", "NONE", "BTN_LEFT", "focusfly", None],   # click a window of another system: fly there
    ["ClkClient", "MODKEY|ALT", "BTN_LEFT", "moveresize", "move2"],
    ["ClkClient", "MODKEY", "BTN_LEFT", "moveresize", "move"],
    ["ClkClient", "MODKEY", "BTN_RIGHT", "moveresize", "resize"],
    ["ClkClient", "MODKEY", "BTN_MIDDLE", "camerapan", None],
    ["ClkRoot", "NONE", "BTN_LEFT", "camerapan", None],
    ["ClkRoot", "NONE", "BTN_MIDDLE", "camerapan", None],
    ["ClkRoot", "MODKEY", "BTN_LEFT", "camerapan", None],
    ["ClkClient", "MODKEY", "SCROLL_UP", "zoomin", None],
    ["ClkClient", "MODKEY", "SCROLL_DOWN", "zoomout", None],
    ["ClkRoot", "MODKEY", "SCROLL_UP", "zoomin", None],
    ["ClkRoot", "MODKEY", "SCROLL_DOWN", "zoomout", None],
    ["ClkRoot", "NONE", "SCROLL_UP", "zoomin", None],
    ["ClkRoot", "NONE", "SCROLL_DOWN", "zoomout", None],
    ["ClkRoot", "MODKEY|CTRL", "BTN_LEFT", "camerareset", None],
    ["ClkRoot", "MODKEY|SHIFT", "SCROLL_UP", "focusnext", None],
    ["ClkRoot", "MODKEY|SHIFT", "SCROLL_DOWN", "focusprev", None],
    ["ClkClient", "MODKEY|SHIFT", "SCROLL_UP", "focusnext", None],
    ["ClkClient", "MODKEY|SHIFT", "SCROLL_DOWN", "focusprev", None]
]


# touchpad gestures. Every row is [kind, ..., action, argument]; they are reloaded with the file.
#   SWIPE   ["SWIPE", "left|right|up|down", fingers, action, arg]   one action when the swipe is over
#   TRAVEL  ["TRAVEL", "MODS", fingers, action, arg]   while MODS are held the fingers drag like a mouse with a held button (canvasdrag, moveresize "move"/"resize"/"move2"); any other action runs once
#   TZOOM   ["TZOOM", "ZoomRoot|ZoomClient", "in|out", fingers, action, arg]   pinch, empty space / over a window
#   TROTATE ["TROTATE", "RotateRoot|RotateClient", "left|right", fingers, action, arg]   twist (rotateleft/right)
gestures = [
    ["SWIPE", "left", 3, "cycletag", -1],
    ["SWIPE", "right", 3, "cycletag", 1],
    ["SWIPE", "right", 3, "focusprev", None],
    ["SWIPE", "left", 4, "focusnext", None],
    ["SWIPE", "right", 4, "focusprev", None],
    ["SWIPE", "up", 4, "togglemode", None],
    ["SWIPE", "down", 4, "camerareset", None],
    ["TRAVEL", "MODKEY", 3, "canvasdrag", 0],
    ["TRAVEL", "MODKEY", 4, "moveresize", "move"],
    ["TRAVEL", "MODKEY|SHIFT", 4, "moveresize", "move2"],
    ["TRAVEL", "ALT", 3, "moveresize", "resize"],
    ["TZOOM", "ZoomRoot", "out", 2, "zoomin", None],
    ["TZOOM", "ZoomRoot", "in", 2, "zoomout", None],
    ["TZOOM", "ZoomClient", "out", 2, "zoomin", None],
    ["TZOOM", "ZoomClient", "in", 2, "zoomout", None],
]
