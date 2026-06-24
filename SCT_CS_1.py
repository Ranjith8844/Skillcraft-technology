
def encrypt(text, shift):
    result = ""

    for char in text:
        if char.isalpha():
            if char.isupper():
                result += chr((ord(char) - ord('A') + shift) % 26 + ord('A'))
            else:
                result += chr((ord(char) - ord('a') + shift) % 26 + ord('a'))
        else:
            result += char

    return result


def decrypt(text, shift):
    return encrypt(text, -shift)


print("=== Caesar Cipher Encryption & Decryption ===")

message = input("Enter your message: ")
shift = int(input("Enter shift value: "))

choice = input("Type 'E' for Encryption or 'D' for Decryption: ").upper()

if choice == 'E':
    encrypted_text = encrypt(message, shift)
    print("\nEncrypted Message:", encrypted_text)

elif choice == 'D':
    decrypted_text = decrypt(message, shift)
    print("\nDecrypted Message:", decrypted_text)

else:
    print("Invalid choice! Please enter E or D.")