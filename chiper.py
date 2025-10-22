
def caesar_encrypt(text, shift):
    result = ""
    for char in text.upper():
        if char.isalpha():
            result += chr((ord(char) - 65 + shift) % 26 + 65)
        else:
            result += char
    return result

def caesar_decrypt(text, shift):
    return caesar_encrypt(text, -shift)

def main():
    text = input("Masukan text: ")
    shift = int(input("masukan shift: "))
    enc = caesar_encrypt(text, shift)
    dec = caesar_decrypt(enc, shift)
    
    print("\n === HASIL ===")
    print(f"Teks Asli       : {text.upper()}")
    print(f"Hasil Enkripsi  : {enc}")
    print(f"Hasil Deskripsi : {dec}")

    filename = "hasil_caesar_cipher.txt"
    with open(filename, "w") as f:
        f.write("=== HASIL PROGRAM CAESAR CIPHER ===\n")
        f.write(f"Teks Asli      : {text}\n")
        f.write(f"Hasil Enkripsi : {enc}\n")
        f.write(f"Hasil Deskripsi: {dec}\n")
        f.write(f"Shift          : {shift}\n")

    print(f"\n✅ Hasil telah disimpan ke file: {filename}")
    
if __name__ == "__main__":
    main()