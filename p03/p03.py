
def is_valid_password(password):
    # a length of at least 4 and at most 12
    if len(password) < 4 or len(password) > 12:
        return False
    # at least one digit
    if not any(char.isdigit() for char in password):
        return False
    # at least one uppercase letter (with or without accents, examples: A or Ż)
    if not any(char.isupper() for char in password):
        return False
    # at least one lowercase letter (with or without accents, examples: a or ŷ)
    if not any(char.islower() for char in password):
        return False
    # at least one character that is outside the standard 7-bit ASCII character set (examples: Ű, ù or ř)
    if not any(not char.isascii() for char in password):
        return False
    # else!
    return True

with open("test_input.txt", "r") as file:
    passwords = file.read().splitlines()
    valid = map(is_valid_password, passwords)
    print(sum(valid))

with open("real_input.txt", "r") as file:
    passwords = file.read().splitlines()
    valid = map(is_valid_password, passwords)
    print(sum(valid))
