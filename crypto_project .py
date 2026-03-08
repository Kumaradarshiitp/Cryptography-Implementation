from cryptography.fernet import Fernet

# 1. Generate a master secret key (This must be kept safe!)
key = Fernet.generate_key()
cipher_suite = Fernet(key)

# 2. The sensitive data we want to protect
original_message = b"Codec Technologies Internship - Cryptography Project by Adarsh"
print("\n--- ORIGINAL MESSAGE ---")
print(original_message.decode())

# 3. Encrypt the message (Scramble it so nobody can read it)
encrypted_message = cipher_suite.encrypt(original_message)
print("\n--- ENCRYPTED (CIPHERTEXT) ---")
print(encrypted_message)

# 4. Decrypt the message (Use the key to unscramble it)
decrypted_message = cipher_suite.decrypt(encrypted_message)
print("\n--- DECRYPTED MESSAGE ---")
print(decrypted_message.decode())
print("\n")
from cryptography.fernet import Fernet

# 1. Generate a master secret key (This must be kept safe!)
key = Fernet.generate_key()
cipher_suite = Fernet(key)

# 2. The sensitive data we want to protect
original_message = b"Codec Technologies Internship - Cryptography Project by Adarsh"
print("\n--- ORIGINAL MESSAGE ---")
print(original_message.decode())

# 3. Encrypt the message (Scramble it so nobody can read it)
encrypted_message = cipher_suite.encrypt(original_message)
print("\n--- ENCRYPTED (CIPHERTEXT) ---")
print(encrypted_message)

# 4. Decrypt the message (Use the key to unscramble it)
decrypted_message = cipher_suite.decrypt(encrypted_message)
print("\n--- DECRYPTED MESSAGE ---")
print(decrypted_message.decode())
print("\n")



