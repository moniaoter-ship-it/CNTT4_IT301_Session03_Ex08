"""Kiểm tra mã giới thiệu bạn bè của ví MoMo."""


LETTERS = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
DIGITS = "0123456789"


def valid_chars(code):
    if code == "":
        return True
    if code[0] in LETTERS + DIGITS:
        return valid_chars(code[1:])
    return False


def count_digit_chars(code):
    if code == "":
        return 0
    if code[0] in DIGITS:
        return 1 + count_digit_chars(code[1:])
    else:
        return count_digit_chars(code[1:])


def is_valid_code(code):
    if len(code) < 6 or len(code) > 10:
        return False
    if code[0] not in LETTERS:
        return False
    if valid_chars(code) == False:
        return False
    if count_digit_chars(code) < 2:
        return False
    return True


for code in ("MOMO2024", "MOMO@24", "MOMO10", "AB1234",
             "MOMO100", "1MOMO23", "MOMOVN", ""):
    print(f"{code!r:12}", "hợp lệ" if is_valid_code(code) else "không hợp lệ")


