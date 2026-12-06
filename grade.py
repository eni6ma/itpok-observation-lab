#!/usr/bin/env python3
"""Grade a public log against the recorder's aggregate statistics.

The grader reads the public log and the aggregate statistics file. It does not
open a withheld-field path.
"""

import json
import sys
from pathlib import Path

from analyze import analyze, path_is_withheld


def close(left, right, tol):
    return abs(float(left) - float(right)) <= tol


def main(argv):
    if len(argv) != 3:
        sys.stderr.write("usage: grade.py LOG STATS\n")
        return 2
    log_path = Path(argv[1])
    stats_path = Path(argv[2])
    if path_is_withheld(log_path) or path_is_withheld(stats_path):
        sys.stderr.write("refusing withheld-field path\n")
        return 5
    public = analyze(log_path)
    stats = json.loads(stats_path.read_text(encoding="utf-8"))
    problems = []
    if public["lines"] != stats["lines"]:
        problems.append("line count differs")
    if not public["schema_ok"] or not public["hash_ok"] or not public["timestamp_ok"]:
        problems.append("public tuple check failed")
    if public["validation_ones"] != public["lines"]:
        problems.append("validation bit is not 1 on every line")
    if not close(public["max_position_chi_square"], stats["max_position_chi_square"], 1e-4):
        problems.append("chi-square differs between analyzer and recorder")
    if not close(public["max_lag1_abs_r"], stats["max_lag1_abs_r"], 1e-6):
        problems.append("lag-1 correlation differs between analyzer and recorder")
    if not close(public["max_pair_abs_r"], stats["max_pair_abs_r"], 1e-6):
        problems.append("pair correlation differs between analyzer and recorder")
    if stats.get("gate_applied"):
        if not stats.get("inside_null"):
            problems.append("recorder null band missed")
        if not public["inside_null"]:
            problems.append("analyzer null band missed")
        if stats.get("extractor_whole_word_hits") != 0:
            problems.append("whole-word extractor hit")
    if problems:
        sys.stdout.write("GRADE FAIL\n")
        for item in problems:
            sys.stdout.write(item + "\n")
        return 1
    sys.stdout.write("GRADE PASS\n")
    sys.stdout.write("lines {lines}\n".format(lines=public["lines"]))
    sys.stdout.write(
        "max_position_chi_square {value:.10f}\n".format(value=public["max_position_chi_square"])
    )
    sys.stdout.write("max_lag1_abs_r {value:.10f}\n".format(value=public["max_lag1_abs_r"]))
    sys.stdout.write("max_pair_abs_r {value:.10f}\n".format(value=public["max_pair_abs_r"]))
    sys.stdout.write(
        "extractor_whole_word_hits {hits}\n".format(hits=stats["extractor_whole_word_hits"])
    )
    sys.stdout.write(
        "extractor_mean_position_match {value:.10f}\n".format(
            value=stats["extractor_mean_position_match"]
        )
    )
    sys.stdout.write("null_match_rate {value:.10f}\n".format(value=stats["null_match_rate"]))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
