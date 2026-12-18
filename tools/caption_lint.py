#!/usr/bin/env python3
"""Arabic caption linter by Metwally Ai.

Validates word-timed captions (JSON list of {w|word|text, s|start, e|end})
before delivery: monotonic timing, overlaps, on-screen word length,
reading speed, and Arabic-script ratio.
Usage: python3 tools/caption_lint.py captions.json [--max-word 18] [--max-cps 22]
Exit code 1 when errors are found.
"""
import argparse, json, re, sys

ARABIC = re.compile(r"[\u0600-\u06FF]")

def norm(item):
    w = str(item.get("w") or item.get("word") or item.get("text") or "")
    s = float(item.get("s", item.get("start", 0)))
    e = float(item.get("e", item.get("end", s)))
    return w, s, e

def lint(items, max_word=18, max_cps=22.0, min_arabic=0.5):
    errors, warnings = [], []
    words = [norm(i) for i in items]
    prev_end = None
    letters = arabic = 0
    for i, (w, s, e) in enumerate(words):
        if not w.strip():
            errors.append(f"#{i}: empty word")
        if e <= s:
            errors.append(f"#{i} '{w}': end ({e}) <= start ({s})")
        if prev_end is not None and s < prev_end - 1e-6:
            errors.append(f"#{i} '{w}': overlaps previous word (starts {s}, prev ends {prev_end})")
        if len(w) > max_word:
            warnings.append(f"#{i} '{w}': {len(w)} chars > {max_word} on screen")
        dur = max(e - s, 1e-6)
        if len(w) / dur > max_cps:
            warnings.append(f"#{i} '{w}': {len(w)/dur:.1f} chars/sec > {max_cps} (too fast to read)")
        letters += len(re.findall(r"[A-Za-z\u0600-\u06FF]", w))
        arabic += len(ARABIC.findall(w))
        prev_end = max(prev_end or e, e)
    ratio = (arabic / letters) if letters else 0.0
    if words and ratio < min_arabic:
        warnings.append(f"Arabic ratio {ratio:.0%} < {min_arabic:.0%} — check caption language")
    return errors, warnings, ratio

def main(argv=None):
    ap = argparse.ArgumentParser(description="Lint Arabic word-timed captions")
    ap.add_argument("file")
    ap.add_argument("--max-word", type=int, default=18)
    ap.add_argument("--max-cps", type=float, default=22.0)
    a = ap.parse_args(argv)
    data = json.load(open(a.file, encoding="utf-8"))
    items = data if isinstance(data, list) else data.get("words", [])
    errors, warnings, ratio = lint(items, a.max_word, a.max_cps)
    for m in errors: print("❌", m)
    for m in warnings: print("⚠️", m)
    print(f"{len(items)} words · Arabic {ratio:.0%} · {len(errors)} errors · {len(warnings)} warnings")
    return 1 if errors else 0

if __name__ == "__main__":
    sys.exit(main())
