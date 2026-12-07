# bloomkit

A small, dependency-free Python library with a Bloom filter and a counting Bloom filter (supports removal).

```python
from bloomkit import BloomFilter, CountingBloomFilter

bf = BloomFilter(capacity=10_000, error_rate=0.01)
bf.add("alice")
"alice" in bf   # True
"bob" in bf     # False (almost certainly)

cf = CountingBloomFilter(1000)
cf.add("x"); cf.remove("x")
```

Sizing uses the standard formulas: m = -n ln p / (ln 2)^2 bits and k = (m/n) ln 2 hashes. Positions come from double hashing over one SHA-256 digest.

Run the tests with `pytest`.
