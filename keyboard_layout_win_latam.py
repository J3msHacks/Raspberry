# keyboard_layout_win_latam.py
# Distribucion Windows: Espanol (Latinoamerica)
# Para Adafruit CircuitPython HID.
#
# Uso:
#   from keyboard_layout_win_latam import KeyboardLayoutLATAM
#   layout = KeyboardLayoutLATAM(kbd)
#   layout.write("Hola, mundo! ¿Qué tal? ñ Ñ á é í ó ú ü Ü")
#
# Nota: Windows debe tener activa la distribucion "Español (Latinoamerica)".
# El modulo envia posiciones fisicas HID; Windows interpreta esas posiciones.

import time
from adafruit_hid.keycode import Keycode

# Compatibilidad de nombre segun version de adafruit_hid:
# Sin fallback a BACKSLASH para evitar que se impriman '}' o ']' en lugar de '<' / '>'.
_NON_US_BS = getattr(
    Keycode,
    "NON_US_BACKSLASH",
    getattr(Keycode, "NONUS_BACKSLASH", None),
)

_ACCENT_MAP = {
    "á": (Keycode.A, None),
    "é": (Keycode.E, None),
    "í": (Keycode.I, None),
    "ó": (Keycode.O, None),
    "ú": (Keycode.U, None),
    "Á": (Keycode.A, Keycode.SHIFT),
    "É": (Keycode.E, Keycode.SHIFT),
    "Í": (Keycode.I, Keycode.SHIFT),
    "Ó": (Keycode.O, Keycode.SHIFT),
    "Ú": (Keycode.U, Keycode.SHIFT),
}

_NUMPAD_MAP = {
    "0": Keycode.KEYPAD_ZERO,
    "1": Keycode.KEYPAD_ONE,
    "2": Keycode.KEYPAD_TWO,
    "3": Keycode.KEYPAD_THREE,
    "4": Keycode.KEYPAD_FOUR,
    "5": Keycode.KEYPAD_FIVE,
    "6": Keycode.KEYPAD_SIX,
    "7": Keycode.KEYPAD_SEVEN,
    "8": Keycode.KEYPAD_EIGHT,
    "9": Keycode.KEYPAD_NINE,
}


class KeyboardLayoutLATAM:
    """Escribe texto ASCII y caracteres comunes usando el layout Windows LATAM."""

    def __init__(self, keyboard, delay=0.015, use_alt_numpad_angles=True):
        self._keyboard = keyboard
        self._delay = delay
        self._use_alt_numpad_angles = use_alt_numpad_angles

        S = Keycode.SHIFT
        A = Keycode.RIGHT_ALT

        self._map = {
            " ": (Keycode.SPACE, None),
            "a": (Keycode.A, None), "b": (Keycode.B, None),
            "c": (Keycode.C, None), "d": (Keycode.D, None),
            "e": (Keycode.E, None), "f": (Keycode.F, None),
            "g": (Keycode.G, None), "h": (Keycode.H, None),
            "i": (Keycode.I, None), "j": (Keycode.J, None),
            "k": (Keycode.K, None), "l": (Keycode.L, None),
            "m": (Keycode.M, None), "n": (Keycode.N, None),
            "o": (Keycode.O, None), "p": (Keycode.P, None),
            "q": (Keycode.Q, None), "r": (Keycode.R, None),
            "s": (Keycode.S, None), "t": (Keycode.T, None),
            "u": (Keycode.U, None), "v": (Keycode.V, None),
            "w": (Keycode.W, None), "x": (Keycode.X, None),
            "y": (Keycode.Y, None), "z": (Keycode.Z, None),

            "A": (Keycode.A, S), "B": (Keycode.B, S),
            "C": (Keycode.C, S), "D": (Keycode.D, S),
            "E": (Keycode.E, S), "F": (Keycode.F, S),
            "G": (Keycode.G, S), "H": (Keycode.H, S),
            "I": (Keycode.I, S), "J": (Keycode.J, S),
            "K": (Keycode.K, S), "L": (Keycode.L, S),
            "M": (Keycode.M, S), "N": (Keycode.N, S),
            "O": (Keycode.O, S), "P": (Keycode.P, S),
            "Q": (Keycode.Q, S), "R": (Keycode.R, S),
            "S": (Keycode.S, S), "T": (Keycode.T, S),
            "U": (Keycode.U, S), "V": (Keycode.V, S),
            "W": (Keycode.W, S), "X": (Keycode.X, S),
            "Y": (Keycode.Y, S), "Z": (Keycode.Z, S),

            # Fila numerica LATAM
            "1": (Keycode.ONE, None), "!": (Keycode.ONE, S),
            "2": (Keycode.TWO, None), '"': (Keycode.TWO, S),
            "3": (Keycode.THREE, None), "#": (Keycode.THREE, S),
            "4": (Keycode.FOUR, None), "$": (Keycode.FOUR, S),
            "5": (Keycode.FIVE, None), "%": (Keycode.FIVE, S),
            "6": (Keycode.SIX, None), "&": (Keycode.SIX, S),
            "7": (Keycode.SEVEN, None), "/": (Keycode.SEVEN, S),
            "8": (Keycode.EIGHT, None), "(": (Keycode.EIGHT, S),
            "9": (Keycode.NINE, None), ")": (Keycode.NINE, S),
            "0": (Keycode.ZERO, None), "=": (Keycode.ZERO, S),

            # Teclas de puntuacion LATAM
            "'": (Keycode.MINUS, None), "?": (Keycode.MINUS, S),
            "\\": (Keycode.MINUS, A),
            "¿": (Keycode.EQUALS, None), "¡": (Keycode.EQUALS, S),
            "@": (Keycode.Q, A),

            # Teclas posteriores a P y en la fila de Ñ
            "*": (Keycode.RIGHT_BRACKET, None),
            "+": (Keycode.RIGHT_BRACKET, S),
            "~": (Keycode.RIGHT_BRACKET, A),
            "ñ": (Keycode.SEMICOLON, None),
            "Ñ": (Keycode.SEMICOLON, S),
            "{": (Keycode.QUOTE, None),
            "[": (Keycode.QUOTE, S),
            "^": (Keycode.QUOTE, A),
            "}": (Keycode.BACKSLASH, None),
            "]": (Keycode.BACKSLASH, S),
            "`": (Keycode.BACKSLASH, A),

            ",": (Keycode.COMMA, None), ";": (Keycode.COMMA, S),
            ".": (Keycode.PERIOD, None), ":": (Keycode.PERIOD, S),
            "-": (Keycode.FORWARD_SLASH, None),
            "_": (Keycode.FORWARD_SLASH, S),

            # Tecla a la izquierda del 1: |, ° y ¬
            "|": (Keycode.GRAVE_ACCENT, None),
            "°": (Keycode.GRAVE_ACCENT, S),
            "¬": (Keycode.GRAVE_ACCENT, A),
        }

        # Tecla adicional ISO, solo si no se usa el respaldo Alt+Numpad
        if not self._use_alt_numpad_angles and _NON_US_BS is not None:
            self._map["<"] = (_NON_US_BS, None)
            self._map[">"] = (_NON_US_BS, S)

        # Vocales acentuadas: acento agudo / dieresis es tecla muerta en Windows.
        self._acute = Keycode.LEFT_BRACKET
        self._diaeresis = (Keycode.LEFT_BRACKET, S)

    def _tap(self, key, modifier=None):
        if modifier is None:
            self._keyboard.press(key)
        else:
            self._keyboard.press(modifier, key)
        time.sleep(self._delay)
        self._keyboard.release_all()
        time.sleep(self._delay)

    def _alt_numpad(self, digits):
        # Requiere NumLock activo en Windows para interpretar KEYPAD_0..9.
        self._keyboard.release_all()
        time.sleep(0.05)
        self._keyboard.press(Keycode.LEFT_ALT)
        time.sleep(0.06)
        for d in digits:
            key = _NUMPAD_MAP.get(d)
            if key is None:
                continue
            self._keyboard.press(key)
            time.sleep(0.05)
            self._keyboard.release(key)
            time.sleep(0.05)
        self._keyboard.release_all()
        time.sleep(0.06)

    def _dead_accent(self, modifier=None):
        if modifier is None:
            self._tap(self._acute)
        else:
            self._tap(self._acute, modifier)

    def write(self, text):
        for char in text:
            if char == "\n":
                self._tap(Keycode.ENTER)
            elif char == "\r":
                continue
            elif char == "\t":
                self._tap(Keycode.TAB)
            elif self._use_alt_numpad_angles and char == "<":
                self._alt_numpad("60")
            elif self._use_alt_numpad_angles and char == ">":
                self._alt_numpad("62")
            elif char in _ACCENT_MAP:
                key, mod = _ACCENT_MAP[char]
                self._dead_accent()
                self._tap(key, mod)
            elif char == "ü":
                self._dead_accent(Keycode.SHIFT)
                self._tap(Keycode.U)
            elif char == "Ü":
                self._dead_accent(Keycode.SHIFT)
                self._tap(Keycode.U, Keycode.SHIFT)
            elif char == "´":
                self._dead_accent()
                self._tap(Keycode.SPACE)
            elif char == "¨":
                self._dead_accent(Keycode.SHIFT)
                self._tap(Keycode.SPACE)
            elif char in self._map:
                key, modifier = self._map[char]
                self._tap(key, modifier)
            else:
                # Caracter no contemplado: se omite sin detener el programa.
                continue
