"""Pre-registered constants for the observation checks.

Pair indices are 32 unordered positions drawn from PAIR_SEED. The draw uses
splitmix64 and rejection sampling. The full pair family is not scored.
"""

import math

Q = 70
N = 64
N_PAIRS = 32
POSITION_CHI_MAX = 160.0
PEARSON_SIGMA = 8.0
PAIR_SEED = 0x4954504F4B
NONCE_BIND = "challenge.nonce"
PAGE_COUNTS = (10000, 100000, 200000)
MATCH_NULL = 1.0 / Q
MATCH_BAND = 0.005
COUNT_MAX = 200000
MASK64 = (1 << 64) - 1
PUBLIC_TAU0 = 1700000000000000

TOP_KEYS = frozenset({"challenge", "response", "validation"})
CHALLENGE_KEYS = frozenset({"nonce", "tau", "offsets"})
RESPONSE_KEYS = frozenset({"witnesses"})
VALIDATION_KEYS = frozenset({"bit", "binds"})


def pearson_threshold(count):
    return PEARSON_SIGMA / math.sqrt(count)


def gate_applies(count):
    return count in PAGE_COUNTS


def splitmix64(state):
    state = (state + 0x9E3779B97F4A7C15) & MASK64
    z = state
    z = ((z ^ (z >> 30)) * 0xBF58476D1CE4E5B9) & MASK64
    z = ((z ^ (z >> 27)) * 0x94D049BB133111EB) & MASK64
    return state, (z ^ (z >> 31)) & MASK64


def uniform(state, modulus):
    limit = (MASK64 // modulus) * modulus
    while True:
        state, value = splitmix64(state)
        if value < limit:
            return state, value % modulus


def draw_pairs(n_pos=N, n_pairs=N_PAIRS, seed=PAIR_SEED):
    state = seed
    used = set()
    pairs = []
    while len(pairs) < n_pairs:
        state, left = uniform(state, n_pos)
        state, right = uniform(state, n_pos)
        if left == right:
            continue
        if left > right:
            left, right = right, left
        key = (left, right)
        if key in used:
            continue
        used.add(key)
        pairs.append(key)
    return pairs
