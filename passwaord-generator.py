
import random
import string

print("===== STRONG PASSWORD GENERATOR =====")

try:
    length = int(input("Enter password length (minimum 8): "))

    if length < 8:
        print("Password must be at least 8 characters long.")

    else:
        password_characters = [
            random.choice(string.ascii_uppercase),
            random.choice(string.ascii_lowercase),
            random.choice(string.digits),
            random.choice(string.punctuation)
        ]

        all_characters = (
            string.ascii_letters +
            string.digits +
            string.punctuation
        )

        for i in range(length - 4):
            password_characters.append(
                random.choice(all_characters)
            )

        random.shuffle(password_characters)

        password = "".join(password_characters)

        print("Your Strong Password:", password)

except ValueError:
    print("Please enter a valid number.")
