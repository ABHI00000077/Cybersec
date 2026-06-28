import threading

class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_malicious = False
        self.risk_category = None

class CivicShieldTrie:
    def __init__(self):
        self.root = TrieNode()
        self.lock = threading.Lock()

    def _reverse_domain_segments(self, domain: str) -> list:
        return domain.lower().strip().split('.')[::-1]

    def insert_blocked_domain(self, domain: str, category: str):
        segments = self._reverse_domain_segments(domain)
        with self.lock:
            current = self.root
            for segment in segments:
                if segment not in current.children:
                    current.children[segment] = TrieNode()
                current = current.children[segment]
            current.is_malicious = True
            current.risk_category = category

    def check_domain(self, domain: str) -> tuple:
        segments = self._reverse_domain_segments(domain)
        with self.lock:
            current = self.root
            last_blocked_state = (False, None)
            for segment in segments:
                if segment in current.children:
                    current = current.children[segment]
                    if current.is_malicious:
                        last_blocked_state = (True, current.risk_category)
                else:
                    break
            return last_blocked_state
