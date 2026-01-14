def encrypt_message(input_text, shift1, shift2):
    encrypted = ""
    rule_flags = []

    for char in input_text:
        if char.islower():
            if 'a' <= char <= 'm':
                encrypted += chr((ord(char)-97 + shift1*shift2) % 26 + 97)
                rule_flags.append("L_FIRST")
            else:
                encrypted += chr((ord(char)-97 - (shift1+shift2)) % 26 + 97)
                rule_flags.append("L_SECOND")

        elif char.isupper():
            if 'A' <= char <= 'M':
                encrypted += chr((ord(char)-65 - shift1) % 26 + 65)
                rule_flags.append("U_FIRST")
            else:
                encrypted += chr((ord(char)-65 + shift2**2) % 26 + 65)
                rule_flags.append("U_SECOND")

        else:
            encrypted += char
            rule_flags.append("OTHER")

    return encrypted, rule_flags


def decrypt_message(encrypted_text, rule_flags, shift1, shift2):
    decrypted = ""

    for i, char in enumerate(encrypted_text):
        rule = rule_flags[i]

        if rule == "L_FIRST":
            decrypted += chr((ord(char)-97 - shift1*shift2) % 26 + 97)
        elif rule == "L_SECOND":
            decrypted += chr((ord(char)-97 + (shift1+shift2)) % 26 + 97)
        elif rule == "U_FIRST":
            decrypted += chr((ord(char)-65 + shift1) % 26 + 65)
        elif rule == "U_SECOND":
            decrypted += chr((ord(char)-65 - shift2**2) % 26 + 65)
        else: 
            decrypted += char

    return decrypted


s1 = int(input("Enter shift1: "))
s2 = int(input("Enter shift2: "))

with open("raw_text.txt", "r") as f:
    original_text = f.read()

encrypted, flags = encrypt_message(original_text, s1, s2)

with open("encrypted_text.txt", "w") as f:
    f.write(encrypted)

decrypted = decrypt_message(encrypted, flags, s1, s2)

with open("decrypted_text.txt", "w") as f:
    f.write(decrypted)

if original_text == decrypted:
    print("Decryption successful.")
else:
    print("Decryption failed.")
