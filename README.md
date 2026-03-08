# Cryptography-Implementation
A Python-based implementation of symmetric encryption using the Fernet (AES) algorithm to securely encrypt and decrypt sensitive data.

## Objective
The objective of this project is to implement symmetric cryptography to understand the core processes of data encryption and decryption. This script utilizes the Fernet system (built on AES in CBC mode with a 128-bit key) to secure sensitive plaintext data.

## Tools & Libraries Used
* Language:Python 3
* ibrary:cryptography.fernet

## Files in this Repository
* crypto_project.py: The Python script containing the encryption and decryption logic.
* Execution-Output.png: A screenshot of the terminal output demonstrating the successful execution of the script.

## Methodology
1.Key Generation:Generated a cryptographically secure, random master key using the Fernet module.

2.Data Preparation:Defined a sensitive plaintext byte-string representing internal internship data.

3.Encryption:Passed the plaintext through the Fernet cipher suite using the generated key, resulting in scrambled ciphertext.

4.Decryption:Utilized the same symmetric key to decrypt the ciphertext, successfully restoring the original plaintext message.

## Conclusion
This implementation demonstrates the fundamental principles of symmetric encryption. 
It highlights how plaintext data can be effectively obfuscated into ciphertext to protect it during transit or storage, and subsequently recovered using the correct cryptographic key.



## Visual Proof of Execution
![Execution Output](https://github.com/Kumaradarshiitp/Cryptography-Implementation/blob/main/Execution-Output.png)
