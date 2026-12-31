
import os

from pqcrypto.kem.ml_kem_768 import keygen, encaps, decaps
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
from cryptography.hazmat.primitives import hashes


print("=== Post-Quantum Cryptography Demo ===\n")

# STEP 1: Application A generates its key pair
print("1. Generating ML-KEM-768 key pair...")

public_key, private_key = keygen()

print("Public key generated:", len(public_key), "bytes")
print("Private key generated successfully")

# STEP 2: Application B receives the public key
print("\n2. Application B encapsulates a shared secret...")

kem_ciphertext, shared_secret_b = encaps(public_key)

print("KEM ciphertext generated:", len(kem_ciphertext), "bytes")

# STEP 3: Application A decapsulates the ciphertext
print("\n3. Application A decapsulates the ciphertext...")

shared_secret_a = decaps(private_key, kem_ciphertext)

print("Shared secrets match:",
      shared_secret_a == shared_secret_b)

# STEP 4: Derive AES encryption keys
print("\n4. Deriving AES-256 encryption keys...")

def derive_key(secret):
    return HKDF(
        algorithm=hashes.SHA256(),
        length=32,
        salt=None,
        info=b"PQC-Demo"
    ).derive(secret)

key_a = derive_key(shared_secret_a)
key_b = derive_key(shared_secret_b)

# STEP 5: Encrypt a message using AES-GCM
print("\n5. Encrypting message...")

message = b"Hello! This is a post-quantum secure demo."

nonce = os.urandom(12)

aes_sender = AESGCM(key_b)

encrypted_message = aes_sender.encrypt(
    nonce,
    message,
    None
)

print("Encrypted message:", encrypted_message.hex())

# STEP 6: Decrypt the message
print("\n6. Decrypting message...")

aes_receiver = AESGCM(key_a)

decrypted_message = aes_receiver.decrypt(
    nonce,
    encrypted_message,
    None
)

print("Decrypted message:", decrypted_message.decode())

print("\n=== DEMO COMPLETED SUCCESSFULLY ===")
