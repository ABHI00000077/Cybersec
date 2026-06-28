from src.trie_engine import CivicShieldTrie

def test_trie_lpm():
    trie = CivicShieldTrie()
    trie.insert_blocked_domain("phishing.com", "Phishing")
    is_blocked, cat = trie.check_domain("phishing.com")
    assert is_blocked is True
    assert cat == "Phishing"

    is_blocked, cat = trie.check_domain("google.com")
    assert is_blocked is False
