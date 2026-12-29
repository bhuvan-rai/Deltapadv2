import board
import busio
import digitalio
from kmk.kmk_keyboard import KMKKeyboard
from kmk.scanners.matrix import MatrixScanner
from kmk.keys import KC
from kmk.modules.macros import Press, Release, Tap, Macros
from kmk.extensions.display import Display
from kmk.extensions.display.oled import Oled

keyboard = KMKKeyboard()

macros = Macros()
keyboard.modules.append(macros)

display = Display(
    Oled(
        i2c=busio.I2C(board.SCL, board.SDA),
        width=128,
        height=32,
    ),
)
keyboard.extensions.append(display)

ROW_PINS = [board.D1, board.D2]
COL_PINS = [board.D7, board.D8, board.D9]

keyboard.matrix = MatrixScanner(
    columns=COL_PINS,
    rows=ROW_PINS,
    columns_to_anodes=False,
)

keyboard.keymap = [
    [
        KC.MACRO(Press(KC.LCTRL), Tap(KC.Z), Release(KC.LCTRL)),                                                    # Undo
        KC.MACRO(Press(KC.LCTRL), Tap(KC.Y), Release(KC.LCTRL)),                                                    # Redo
        KC.MACRO(Press(KC.LGUI), Tap(KC.R), Release(KC.LGUI), "https://github.com/bhuvan-rai", Tap(KC.ENTER)),      # Open GitHub
    ],
    [
        KC.NO,
        KC.NO,
        KC.NO,
    ],
]

e_led = digitalio.DigitalInOut(board.D10)
e_led.direction = digitalio.Direction.OUTPUT
e_led.value = True

if __name__ == '__main__':
    keyboard.go()