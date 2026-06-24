from PIL import Image

def encrypt_image(input_image, output_image, key):
    img = Image.open(input_image)
    pixels = img.load()

    width, height = img.size

    for x in range(width):
        for y in range(height):
            r, g, b = pixels[x, y]

            # Encryption: Add key to each pixel value
            r = (r + key) % 256
            g = (g + key) % 256
            b = (b + key) % 256

            pixels[x, y] = (r, g, b)

    img.save(output_image)
    print(f"Encrypted image saved as {output_image}")

def decrypt_image(input_image, output_image, key):
    img = Image.open(input_image)
    pixels = img.load()

    width, height = img.size

    for x in range(width):
        for y in range(height):
            r, g, b = pixels[x, y]

            # Decryption: Subtract key from each pixel value
            r = (r - key) % 256
            g = (g - key) % 256
            b = (b - key) % 256

            pixels[x, y] = (r, g, b)

    img.save(output_image)
    print(f"Decrypted image saved as {output_image}")

# Main Program
choice = input("Enter E for Encryption or D for Decryption: ").upper()

image_path = input("Enter image file name: ")
output_path = input("Enter output image file name: ")
key = int(input("Enter encryption/decryption key (0-255): "))

if choice == 'E':
    encrypt_image(image_path, output_path, key)
elif choice == 'D':
    decrypt_image(image_path, output_path, key)
else:
    print("Invalid choice!")