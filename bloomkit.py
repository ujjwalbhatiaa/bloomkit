"""bloomkit: a small, dependency-free Bloom filter and counting Bloom filter."""
import hashlib
import math


def _optimal(n, p):
    if n <= 0 or not 0 < p < 1:
        raise ValueError("need n > 0 and 0 < p < 1")
    m = math.ceil(-n * math.log(p) / (math.log(2) ** 2))
    k = max(1, round(m / n * math.log(2)))
    return m, k


class BloomFilter:
    def __init__(self, capacity, error_rate=0.01):
        self.m, self.k = _optimal(capacity, error_rate)
        self.bits = bytearray((self.m + 7) // 8)
        self.count = 0

    def _positions(self, item):
        data = item if isinstance(item, bytes) else str(item).encode()
        digest = hashlib.sha256(data).digest()
        h1 = int.from_bytes(digest[:16], "big")
        h2 = int.from_bytes(digest[16:], "big") | 1
        for i in range(self.k):
            yield (h1 + i * h2) % self.m

    def add(self, item):
        for pos in self._positions(item):
            self.bits[pos >> 3] |= 1 << (pos & 7)
        self.count += 1

    def __contains__(self, item):
        return all(self.bits[p >> 3] & (1 << (p & 7)) for p in self._positions(item))

    def __len__(self):
        return self.count


class CountingBloomFilter(BloomFilter):
    """Supports removal by keeping a small counter per slot."""

    def __init__(self, capacity, error_rate=0.01):
        super().__init__(capacity, error_rate)
        self.counters = [0] * self.m

    def add(self, item):
        for pos in self._positions(item):
            self.counters[pos] += 1
        self.count += 1

    def remove(self, item):
        if item not in self:
            return False
        for pos in self._positions(item):
            self.counters[pos] -= 1
        self.count -= 1
        return True

    def __contains__(self, item):
        return all(self.counters[p] > 0 for p in self._positions(item))
