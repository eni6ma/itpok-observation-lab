#!/usr/bin/env python3
"""Frequency and correlation checks on a public observation log.

The analyzer reads public tuples only. A path whose components include grader,
or whose final name is enrollment.json, is refused before the file is opened.
"""

import hashlib
import json
import math
import sys
from pathlib import Path

from constants import (
    CHALLENGE_KEYS,
    N,
    PAGE_COUNTS,
    POSITION_CHI_MAX,
    Q,
    RESPONSE_KEYS,
    TIMESTAMP0,
    TOP_KEYS,
    draw_pairs,
    gate_applies,
    pearson_threshold,
)


def path_is_withheld(path):
    candidate = Path(path)
    if candidate.name == "enrollment.json":
        return True
    return "grader" in candidate.parts


def is_int(value):
    return isinstance(value, int) and not isinstance(value, bool)


def hex_ok(value, width):
    if not isinstance(value, str) or len(value) != width:
        return False
    for ch in value:
        if ch not in "0123456789abcdef":
            return False
    return True


def schema_ok(obj):
    if not isinstance(obj, dict) or set(obj) != TOP_KEYS:
        return False
    challenge = obj["challenge"]
    response = obj["response"]
    if not isinstance(challenge, dict) or set(challenge) != CHALLENGE_KEYS:
        return False
    if not isinstance(response, dict) or set(response) != RESPONSE_KEYS:
        return False
    if not is_int(obj["validation"]) or obj["validation"] != 1:
        return False
    offsets = challenge["offsets"]
    witnesses = response["witnesses"]
    if not isinstance(offsets, list) or len(offsets) != N:
        return False
    if not isinstance(witnesses, list) or len(witnesses) != N:
        return False
    for value in offsets:
        if not is_int(value) or value < 0 or value >= Q:
            return False
    for value in witnesses:
        if not is_int(value) or value < 0 or value >= Q:
            return False
    if not hex_ok(challenge["request"], 64):
        return False
    if not hex_ok(challenge["nonce"], 16):
        return False
    if not hex_ok(response["payload"], 64):
        return False
    if not is_int(challenge["timestamp"]):
        return False
    return True


def hashes_ok(obj):
    offsets = obj["challenge"]["offsets"]
    csv = ",".join(str(int(value)) for value in offsets).encode("ascii")
    request = hashlib.sha256(csv).hexdigest()
    witnesses = bytes(int(value) for value in obj["response"]["witnesses"])
    payload = hashlib.sha256(witnesses).hexdigest()
    return request == obj["challenge"]["request"] and payload == obj["response"]["payload"]


def pearson(count, sumx, sumy, sumxy, sumx2, sumy2):
    if count < 2:
        return 0.0
    number = count * sumxy - sumx * sumy
    dx = count * sumx2 - sumx * sumx
    dy = count * sumy2 - sumy * sumy
    if dx <= 0 or dy <= 0:
        return 0.0
    return number / math.sqrt(dx * dy)


def chi_square_counts(counts, total):
    expected = total / float(len(counts))
    stat = 0.0
    for count in counts:
        diff = count - expected
        stat += diff * diff / expected
    return stat


def chi_square_values(values, alphabet):
    counts = [0] * alphabet
    for value in values:
        counts[value] += 1
    return chi_square_counts(counts, len(values))


def pearson_lists(left, right):
    n = len(left)
    sumx = sumy = sumxy = sumx2 = sumy2 = 0
    for x, y in zip(left, right):
        sumx += x
        sumy += y
        sumxy += x * y
        sumx2 += x * x
        sumy2 += y * y
    return pearson(n, sumx, sumy, sumxy, sumx2, sumy2)


def plugin_mi(labels, observations):
    total = len(labels)
    joint = {}
    left = {}
    right = {}
    for label, observation in zip(labels, observations):
        joint[(label, observation)] = joint.get((label, observation), 0) + 1
        left[label] = left.get(label, 0) + 1
        right[observation] = right.get(observation, 0) + 1
    info = 0.0
    for key, count in joint.items():
        pxy = count / total
        px = left[key[0]] / total
        py = right[key[1]] / total
        info += pxy * math.log2(pxy / (px * py))
    return info


def nearest_centroid_accuracy(labels, vectors, train_n):
    means = {}
    counts = {}
    for index in range(train_n):
        label = labels[index]
        vector = vectors[index]
        if label not in means:
            means[label] = [0.0, 0.0]
            counts[label] = 0
        means[label][0] += vector[0]
        means[label][1] += vector[1]
        counts[label] += 1
    for label in means:
        means[label][0] /= counts[label]
        means[label][1] /= counts[label]
    correct = 0
    total = 0
    for index in range(train_n, len(labels)):
        vector = vectors[index]
        best = None
        best_d = None
        for label, mean in means.items():
            d0 = vector[0] - mean[0]
            d1 = vector[1] - mean[1]
            dist = d0 * d0 + d1 * d1
            if best_d is None or dist < best_d:
                best_d = dist
                best = label
        total += 1
        if best == labels[index]:
            correct += 1
    return correct / total


def modal_match(lines, word):
    """Score a constant word against the per-position mode of witness lines."""
    width = len(word)
    hist = [[0] * Q for _ in range(width)]
    for line in lines:
        for pos, value in enumerate(line):
            hist[pos][value] += 1
    matched = 0
    for pos, symbol in enumerate(word):
        mode = 0
        best = -1
        for residue in range(Q):
            if hist[pos][residue] > best:
                best = hist[pos][residue]
                mode = residue
        if mode == symbol:
            matched += 1
    whole_hits = len(lines) if matched == width else 0
    return {
        "positions_matched": matched,
        "mean_position_match": matched / float(width),
        "whole_word_hits": whole_hits,
        "lines": len(lines),
    }


def analyze(path):
    candidate = Path(path)
    if path_is_withheld(candidate):
        raise PermissionError("refusing withheld-field path")
    pairs = draw_pairs()
    hist = [[0] * Q for _ in range(N)]
    sumx = [0] * N
    sumx2 = [0] * N
    lag_sx = [0] * N
    lag_sy = [0] * N
    lag_sxy = [0] * N
    lag_sx2 = [0] * N
    lag_sy2 = [0] * N
    pair_sxy = [0] * len(pairs)
    prev = None
    lines = 0
    schema = True
    hashes = True
    timestamps = True
    validation_ones = 0
    with candidate.open("r", encoding="utf-8") as handle:
        for raw in handle:
            raw = raw.rstrip("\n")
            if raw == "":
                continue
            try:
                obj = json.loads(raw)
            except json.JSONDecodeError:
                schema = False
                break
            if not schema_ok(obj):
                schema = False
                break
            if obj["validation"] == 1:
                validation_ones += 1
            if obj["challenge"]["timestamp"] != TIMESTAMP0 + lines:
                timestamps = False
            if not hashes_ok(obj):
                hashes = False
            witnesses = obj["response"]["witnesses"]
            for pos, value in enumerate(witnesses):
                hist[pos][value] += 1
                sumx[pos] += value
                sumx2[pos] += value * value
                if prev is not None:
                    earlier = prev[pos]
                    lag_sx[pos] += earlier
                    lag_sy[pos] += value
                    lag_sxy[pos] += earlier * value
                    lag_sx2[pos] += earlier * earlier
                    lag_sy2[pos] += value * value
            prev = witnesses
            for index, (left, right) in enumerate(pairs):
                pair_sxy[index] += witnesses[left] * witnesses[right]
            lines += 1
    pos_chi = []
    if lines and schema:
        for pos in range(N):
            pos_chi.append(chi_square_counts(hist[pos], lines))
    max_chi = max(pos_chi) if pos_chi else 0.0
    mean_chi = sum(pos_chi) / len(pos_chi) if pos_chi else 0.0
    lag_n = lines - 1 if lines else 0
    lag_abs = []
    for pos in range(N):
        lag_abs.append(
            abs(pearson(lag_n, lag_sx[pos], lag_sy[pos], lag_sxy[pos], lag_sx2[pos], lag_sy2[pos]))
        )
    pair_abs = []
    for index, (left, right) in enumerate(pairs):
        pair_abs.append(
            abs(pearson(lines, sumx[left], sumx[right], pair_sxy[index], sumx2[left], sumx2[right]))
        )
    max_lag = max(lag_abs) if lag_abs else 0.0
    max_pair = max(pair_abs) if pair_abs else 0.0
    threshold = pearson_threshold(lines) if lines else 0.0
    applied = gate_applies(lines)
    public_ok = (
        schema
        and hashes
        and timestamps
        and lines > 0
        and validation_ones == lines
        and max_chi <= POSITION_CHI_MAX
        and max_lag <= threshold
        and max_pair <= threshold
    )
    return {
        "lines": lines,
        "q": Q,
        "n": N,
        "schema_ok": schema,
        "hash_ok": hashes,
        "timestamp_ok": timestamps,
        "validation_ones": validation_ones,
        "max_position_chi_square": max_chi,
        "mean_position_chi_square": mean_chi,
        "position_chi_square_threshold": POSITION_CHI_MAX,
        "max_lag1_abs_r": max_lag,
        "max_pair_abs_r": max_pair,
        "pearson_threshold": threshold,
        "gate_applied": applied,
        "inside_null": bool(applied and public_ok),
        "public_ok": public_ok,
        "page_counts": PAGE_COUNTS,
    }


def format_result(result):
    rows = [
        "lines {lines}".format(**result),
        "q {q}".format(**result),
        "n {n}".format(**result),
        "schema_ok {schema_ok}".format(schema_ok=int(result["schema_ok"])),
        "hash_ok {hash_ok}".format(hash_ok=int(result["hash_ok"])),
        "timestamp_ok {timestamp_ok}".format(timestamp_ok=int(result["timestamp_ok"])),
        "validation_ones {validation_ones}".format(**result),
        "max_position_chi_square {max_position_chi_square:.10f}".format(**result),
        "mean_position_chi_square {mean_position_chi_square:.10f}".format(**result),
        "position_chi_square_threshold {position_chi_square_threshold:.10f}".format(**result),
        "max_lag1_abs_r {max_lag1_abs_r:.10f}".format(**result),
        "max_pair_abs_r {max_pair_abs_r:.10f}".format(**result),
        "pearson_threshold {pearson_threshold:.10f}".format(**result),
        "gate_applied {gate_applied}".format(gate_applied=int(result["gate_applied"])),
        "inside_null {inside_null}".format(inside_null=int(result["inside_null"])),
    ]
    return "\n".join(rows) + "\n"


def main(argv):
    if len(argv) != 2:
        sys.stderr.write("usage: analyze.py LOG\n")
        return 2
    path = Path(argv[1])
    if path_is_withheld(path):
        sys.stderr.write("refusing withheld-field path\n")
        return 5
    if not path.is_file():
        sys.stderr.write("log missing\n")
        return 3
    result = analyze(path)
    sys.stdout.write(format_result(result))
    if not result["schema_ok"] or not result["hash_ok"] or not result["timestamp_ok"]:
        return 1
    if result["gate_applied"] and not result["inside_null"]:
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
