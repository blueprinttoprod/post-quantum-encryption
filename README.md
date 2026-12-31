# Post-Quantum Cryptography Demo

A small Python demo of establishing a shared secret with ML-KEM-768, deriving an
AES-256 key from that secret, and encrypting and decrypting a message with
AES-GCM.

## What it demonstrates

1. Application A generates an ML-KEM-768 public/private key pair.
2. Application B encapsulates a shared secret using A's public key.
3. Application A decapsulates the ciphertext to recover the same secret.
4. Both sides derive an AES key using HKDF with SHA-256.
5. The demo encrypts and decrypts a sample message using AES-GCM.

The script prints the KEM ciphertext, whether the shared secrets match, the
encrypted message, and the recovered plaintext.

## Requirements

- Python 3
- `pqcrypto`
- `cryptography`

## Run

From this directory, create and activate a virtual environment, install the
dependencies, and run the script:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install pqcrypto cryptography
python pqc_demo.py
```

On Windows, activate the environment with:

```powershell
.venv\Scripts\Activate.ps1
```

## Expected output

The encrypted message changes on each run because the demo generates fresh
cryptographic values. A successful run looks like this:

```text
=== Post-Quantum Cryptography Demo ===

1. Generating ML-KEM-768 key pair...
Public key generated: 1184 bytes
Private key generated successfully

2. Application B encapsulates a shared secret...
KEM ciphertext generated: 1088 bytes

3. Application A decapsulates the ciphertext...
Shared secrets match: True

4. Deriving AES-256 encryption keys...

5. Encrypting message...
Encrypted message: f21f2ce831e17934219f050eb8aa1e5e4e9d94c2cdd67d4c37a11ecac515ac043a85ff479348bbf46711efccc1e93d6c918fd6e5271cdc87deb0

6. Decrypting message...
Decrypted message: Hello! This is a post-quantum secure demo.

=== DEMO COMPLETED SUCCESSFULLY ===
```

## Troubleshooting

If importing `cryptography` fails with an “incompatible architecture” error,
the installed native extension may not match the architecture of the Python
interpreter (for example, an Intel `x86_64` extension with Apple Silicon
`arm64` Python). Use a fresh virtual environment created by the Python
interpreter you intend to run, then install the packages inside that
environment. To check the interpreter architecture:

```bash
python -c 'import platform; print(platform.machine())'
```

## Scope and security note

This is an educational example, not a production-ready secure messaging
system. It keeps keys and ciphertext in memory, uses a fixed HKDF `info` value,
and does not implement key authentication, key storage, a network protocol, or
application-level error handling. Do not use it to protect real data.
