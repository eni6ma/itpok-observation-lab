#!/usr/bin/env python3
"""Frequency and correlation checks on a public observation log.

The analyzer reads public tuples only. A path whose components include grader,
or whose final name is enrollment.json, is refused before the file is opened.
"""

import json
import math
import sys
from pathlib import Path

from constants import (
    CHALLENGE_KEYS,
    COLUMN_MODULI,
    N,
    NONCE_BIND,
    PAGE_COUNTS,
    POSITION_CHI_MAX,
    PROFILE_PAIRS,
    RESPONSE_KEYS,
    TOP_KEYS,
    VALIDATION_KEYS,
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


def parse_tau(value):
    """Accept the decimal string written by the recorder. Reject other JSON types."""
    if isinstance(value, bool) or not isinstance(value, str):
        return None
    if not value.isdigit() or (len(value) > 1 and value.startswith("0")):
        return None
    tau = int(value)
    if tau <= 0:
        return None
    return tau


def residues_ok(values):
    if not isinstance(values, list) or len(values) != N:
        return False
    for index, value in enumerate(values):
        modulus = COLUMN_MODULI[index]
        if not is_int(value) or value < 0 or value >= modulus:
            return False
    return True


def schema_ok(obj):
    if not isinstance(obj, dict) or set(obj) != TOP_KEYS:
        return False
    challenge = obj["challenge"]
    response = obj["response"]
    validation = obj["validation"]
    if not isinstance(challenge, dict) or set(challenge) != CHALLENGE_KEYS:
        return False
    if not isinstance(response, dict) or set(response) != RESPONSE_KEYS:
        return False
    if not isinstance(validation, dict) or set(validation) != VALIDATION_KEYS:
        return False
    if not is_int(validation["bit"]) or validation["bit"] != 1:
        return False
    if validation["binds"] != NONCE_BIND:
        return False
    if not residues_ok(challenge["offsets"]) or not residues_ok(response["witnesses"]):
        return False
    if not hex_ok(challenge["nonce"], 16):
        return False
    tau = parse_tau(challenge["tau"])
    if tau is None:
        return False
    if challenge["nonce"] != format(tau, "016x"):
        return False
    return True


def nonce_bound(raw, obj):
    """The nonce value occurs once, and validation names that same field."""
    nonce = obj["challenge"]["nonce"]
    return raw.count(nonce) == 1 and obj["validation"]["binds"] == NONCE_BIND and obj["validation"]["bit"] == 1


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
    alphabet = 1
    for value in list(word):
        if value + 1 > alphabet:
            alphabet = value + 1
    for line in lines:
        for value in line:
            if value + 1 > alphabet:
                alphabet = value + 1
    hist = [[0] * alphabet for _ in range(width)]
    for line in lines:
        for pos, value in enumerate(line):
            hist[pos][value] += 1
    matched = 0
    for pos, symbol in enumerate(word):
        mode = 0
        best = -1
        for residue in range(alphabet):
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
    pairs = PROFILE_PAIRS
    hist = [[0] * COLUMN_MODULI[pos] for pos in range(N)]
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
    bound = True
    validation_ones = 0
    seen_tau = set()
    seen_nonce = set()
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
            if not schema_ok(obj) or not nonce_bound(raw, obj):
                schema = False
                bound = False
                break
            tau = parse_tau(obj["challenge"]["tau"])
            nonce = obj["challenge"]["nonce"]
            if tau in seen_tau or nonce in seen_nonce:
                schema = False
                bound = False
                break
            seen_tau.add(tau)
            seen_nonce.add(nonce)
            validation_ones += 1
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
    pos_chi = [chi_square_counts(hist[pos], lines) for pos in range(N)] if lines and schema else []
    max_chi = max(pos_chi) if pos_chi else 0.0
    mean_chi = sum(pos_chi) / len(pos_chi) if pos_chi else 0.0
    lag_n = lines - 1 if lines else 0
    lag_abs = [
        abs(pearson(lag_n, lag_sx[pos], lag_sy[pos], lag_sxy[pos], lag_sx2[pos], lag_sy2[pos]))
        for pos in range(N)
    ]
    pair_abs = []
    for index, (left, right) in enumerate(pairs):
        pair_abs.append(abs(pearson(lines, sumx[left], sumx[right], pair_sxy[index], sumx2[left], sumx2[right])))
    max_lag = max(lag_abs) if lag_abs else 0.0
    max_pair = max(pair_abs) if pair_abs else 0.0
    threshold = pearson_threshold(lines) if lines else 0.0
    applied = gate_applies(lines)
    public_ok = (
        schema
        and bound
        and lines > 0
        and validation_ones == lines
        and max_chi <= POSITION_CHI_MAX
        and max_lag <= threshold
        and max_pair <= threshold
    )
    return {
        "lines": lines,
        "n": N,
        "column_moduli": COLUMN_MODULI,
        "schema_ok": schema,
        "nonce_bound": bound,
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
    lines = [
        "lines {lines}".format(**result),
        "n {n}".format(**result),
        "column_moduli {moduli}".format(
            moduli=",".join(str(item) for item in result["column_moduli"])
        ),
        "schema_ok {schema_ok}".format(schema_ok=int(result["schema_ok"])),
        "nonce_bound {nonce_bound}".format(nonce_bound=int(result["nonce_bound"])),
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
    return "\n".join(lines) + "\n"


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
    if not result["schema_ok"] or not result["nonce_bound"]:
        return 1
    if result["gate_applied"] and not result["inside_null"]:
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
