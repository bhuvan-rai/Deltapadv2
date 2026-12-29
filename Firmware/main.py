import board
import neopixel

from kmk.keys import KC
from kmk.kmk_keyboard import KMKKeyboard
from kmk.modules.macros import Delay, Macros, Press, Release, Tap
from kmk.scanners.keypad import MatrixScanner

pixels = neopixel.NeoPixel(board.D10, 6, brightness=0.3)
pixels.fill((255, 255, 255))

keyboard = KMKKeyboard()
keyboard.modules.append(Macros())

keyboard.matrix = MatrixScanner(
    row_pins=(board.D1, board.D2),
    column_pins=(board.D7, board.D8, board.D9),
    columns_to_anodes=True,
)

keyboard.keymap = [
    [
        KC.MACRO(Press(KC.LCTRL), Tap(KC.Z), Release(KC.LCTRL)),
        KC.MACRO(Press(KC.LCTRL), Tap(KC.Y), Release(KC.LCTRL)),
        KC.MACRO(
            Press(KC.LGUI), Tap(KC.R), Release(KC.LGUI),
            Delay(300),
            "https://github.com/bhuvan-rai",
            Tap(KC.ENTER),
        ),
        KC.NO,
        KC.NO,
        KC.NO,
    ],
]

keyboard.go()