import hashlib
import hmac
import secrets


# 1. Cryptographically secure random tokens & URL-safe IDs
print("--- 1. Cryptographic Tokens (secrets) ---")
session_token = secrets.token_urlsafe(24)
api_key = secrets.token_hex(16)
print("Session token:", session_token)
print("API key:", api_key)

print()

# 2. SHA-256 content digest
print("--- 2. SHA-256 Content Digest ---")
payload = b'{"user_id": 101, "action": "transfer", "amount": 500}'
digest = hashlib.sha256(payload).hexdigest()
print("Payload SHA-256:", digest)

print()

# 3. Password hashing with PBKDF2-HMAC-SHA256 + random salt
print("--- 3. Salted Password Hashing (PBKDF2) ---")
password = "MySuperSecretPassword!99"
salt = secrets.token_bytes(16)
derived_key = hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), salt, 100_000)

verify_ok = hmac.compare_digest(
    derived_key,
    hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), salt, 100_000),
)
verify_bad = hmac.compare_digest(
    derived_key,
    hashlib.pbkdf2_hmac("sha256", b"wrong-password", salt, 100_000),
)
print("Salt (hex):", salt.hex())
print("Derived key (hex, truncated):", derived_key.hex()[:32] + "...")
print("Correct password matches?:", verify_ok)
print("Wrong password matches?:", verify_bad)

print()

# 4. HMAC message authentication & constant-time verification
print("--- 4. HMAC Signature Verification ---")
shared_secret = b"webhook-signing-secret"
signature = hmac.new(shared_secret, payload, hashlib.sha256).hexdigest()
tampered_payload = b'{"user_id": 101, "action": "transfer", "amount": 9999}'

expected_sig = hmac.new(shared_secret, payload, hashlib.sha256).hexdigest()
tampered_sig = hmac.new(shared_secret, tampered_payload, hashlib.sha256).hexdigest()

print("Original payload valid?:", hmac.compare_digest(signature, expected_sig))
print("Tampered payload valid?:", hmac.compare_digest(signature, tampered_sig))
