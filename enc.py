def _make_codebook():
    decbook = {
        "5": "a", "2": "b", "&": "c", "#": "d", "8": "e", "1": "f",
        "3": "g", "4": "h", "6": "i", "$": "j", "!": "k", "0": "l",
        "9": "m", "*": "n", "%": "o", "=": "p", "/": "q", "(": "r",
        ")": "s", ";": "t", "?": "u", "@": "v", "~": "w", ">": "x",
        ":": "y", "+": "z", "7": " ",
    }
    encbook = {val: key for key, val in decbook.items()}
    return encbook, decbook


ENCBOOK, DECBOOK = _make_codebook()


def encrypt_msg(msg: str) -> str:
    return "".join(ENCBOOK.get(c, c) for c in msg)


def decrypt_msg(msg: str) -> str:
    return "".join(DECBOOK.get(c, c) for c in msg)