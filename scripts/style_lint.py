#!/usr/bin/env python3
"""Style linter (MASTER_PROMPT Part I.2). Usage: style_lint.py <manuscript.md|.docx> ; exit 1 if banned items found."""
import re, sys
BANNED = [r"\bdelve", r"\btapestry", r"\brealm\b", r"\blandscape\b", r"\bintricate", r"\bmeticulous", r"\bpivotal", r"\bparamount", r"\bseamless",
          r"cutting-edge", r"groundbreaking", r"revolutionary", r"unprecedented", r"game-changer", r"harness(ing)? the power", r"\bunlock", r"shed light on",
          r"pave the way", r"a testament to", r"plays? a (crucial|vital) role", r"in today's world", r"in the era of", r"it is worth noting", r"it is important to note",
          r"\bleverag", r"^notably,", r"\bstate-of-the-art\b"]
RATION = {r"\bnovel\b": 2, r"not only\b.*\bbut also": 1}
def text_of(p):
    if p.endswith(".docx"):
        import docx; return "\n".join(x.text for x in docx.Document(p).paragraphs)
    return open(p, encoding="utf-8").read()
def main(p):
    t = text_of(p); low = t.lower(); bad = 0; rep = []
    for b in BANNED:
        n = len(re.findall(b, low, flags=re.M))
        if n: rep.append(f"BANNED {b}: {n}"); bad += n
    for r, mx in RATION.items():
        n = len(re.findall(r, low))
        if n > mx: rep.append(f"RATION {r}: {n} > {mx}"); bad += 1
    for w in ["moreover", "furthermore", "additionally"]:
        n = len(re.findall(rf"\b{w}\b", low)); 
        if n > 2: rep.append(f"CHAIN {w}: {n} (>2)"); bad += 1
    rob = len(re.findall(r"\brobust", low)); sig = len(re.findall(r"\bsignifican", low)); emd = t.count("—")
    pages = max(1, len(t.split()) / 500)
    if emd / pages > 1: rep.append(f"EM-DASH {emd} (> {pages:.0f} pages)"); bad += 1
    rq = len(re.findall(r"\?\s", t)); 
    sents = [s for s in re.split(r"(?<=[.!?])\s+", t) if len(s.split()) > 3]; lens = [len(s.split()) for s in sents]
    openers = {}; 
    for s in sents: k = " ".join(s.split()[:2]).lower(); openers[k] = openers.get(k, 0) + 1
    rep_open = {k: v for k, v in openers.items() if v >= 6}
    rep += [f"info: 'robust' x{rob} (only for measured robustness), 'significan*' x{sig} (statistical only), question marks {rq}",
            f"info: sentences {len(lens)}, mean length {sum(lens)/len(lens):.1f}, SD {(sum((x-sum(lens)/len(lens))**2 for x in lens)/len(lens))**0.5:.1f}" if lens else "info: no sentences",
            f"info: repeated openers (>=6): {rep_open}"]
    print("\n".join(rep)); print("style_lint:", "OK" if bad == 0 else f"{bad} problems"); return 1 if bad else 0
if __name__ == "__main__": sys.exit(main(sys.argv[1]))
