import hashlib

class CryptoVerifier:
    @staticmethod
    def mock_sign_message(message: str, private_key: int) -> str:
        raw_sig = hashlib.sha256(f"{message}-{private_key}".encode()).hexdigest()
        return raw_sig

    @staticmethod
    def verify_message(message: str, signature: str, public_key: int) -> bool:
        expected_sig = hashlib.sha256(f"{message}-{public_key}".encode()).hexdigest()
        return expected_sig == signature
