from Crypto.Cipher import AES
from Crypto.Random import get_random_bytes
from Crypto.Util import Counter
import binascii

class AesCtrManager:
    def __init__(self, key=None):
        if key:
            self.key = key
        else:
            self.key = get_random_bytes(32)
            print(f"Generated Key (hex): {binascii.hexlify(self.key).decode('utf-8')}")

    def encrypt(self, plain_text):
        nonce = get_random_bytes(8)

        countf = Counter.new(64, prefix=nonce)
        cipher = AES.new(self.key, AES.MODE_CTR, counter=countf)

        data_bytes = plain_text.encode('utf-8')

        ciphertext = cipher.encrypt(data_bytes)

        return nonce + ciphertext

    def decrypt(self, encrypted_data):
        nonce = encrypted_data[:8]
        ciphertext = encrypted_data[8:]

        countf = Counter.new(64, prefix=nonce)
        cipher = AES.new(self.key, AES.MODE_CTR, counter=countf)

        decrypted_bytes = cipher.decrypt(ciphertext)

        return decrypted_bytes.decode('utf-8')

if __name__ == "__main__":
    print("--- AES CTR Mode Python Implementation ---\n")

    aes_manager = AesCtrManager()

    print("\nВведіть текст для шифрування (натисніть Enter):")
    original_text = input("> ")

    if not original_text:
        print("Ви нічого не ввели")
    else:
        print(f"\nOriginal text: {original_text}")

        encrypted_blob = aes_manager.encrypt(original_text)
        print(f"Encrypted data (hex): {binascii.hexlify(encrypted_blob).decode('utf-8')}")

        decrypted_text = aes_manager.decrypt(encrypted_blob)
        print(f"Decrypted text: {decrypted_text}")

        if original_text == decrypted_text:
            print("\nSuccess")
        else:
            print("\nError")