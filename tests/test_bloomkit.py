import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

import pytest
from bloomkit import BloomFilter, CountingBloomFilter


def test_no_false_negatives():
    bf = BloomFilter(1000, 0.01)
    items = [f"user-{i}" for i in range(1000)]
    for x in items:
        bf.add(x)
    assert all(x in bf for x in items)


def test_false_positive_rate_is_bounded():
    bf = BloomFilter(2000, 0.01)
    for i in range(2000):
        bf.add(i)
    fp = sum(1 for i in range(10000, 20000) if i in bf)
    assert fp / 10000 < 0.03


def test_counting_remove():
    cf = CountingBloomFilter(100, 0.01)
    cf.add("a")
    cf.add("b")
    assert "a" in cf
    assert cf.remove("a")
    assert "a" not in cf
    assert "b" in cf
    assert not cf.remove("never-added")
    assert len(cf) == 1


def test_bad_params():
    with pytest.raises(ValueError):
        BloomFilter(0)
    with pytest.raises(ValueError):
        BloomFilter(10, 1.5)
