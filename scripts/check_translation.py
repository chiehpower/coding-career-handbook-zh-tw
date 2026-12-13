"""Compare zh-TW/<file> against en/<file> for structural drift.

Usage: python3 scripts/check_translation.py [file.md ...]   (no args = every chapter)
"""
import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SIMPLIFIED = "这个们为来时说对会过还没发现问题经验学习软件开发应该关于种样东车书长门间见电话语请让认识听写读实际业务员创择态术团队习惯简历项目质量视频数据网络"
# keep only characters that differ from Traditional
SIMPLIFIED = "这们为来时说对会过还没发现问题经验习软开应该关种样东车书长门间见电话语请让认识听写读实际业务员创择态术团队惯简历项质视频数据网络"


def stats(text):
    heads = [len(m) for m in re.findall(r"^(#{1,6}) ", text, flags=re.M)]
    return {
        "headings": heads,
        "anchors": re.findall(r'<a id="([^"]+)"></a>', text),
        "urls": Counter(re.findall(r"\]\(([^)\s]+)", text)) + Counter(re.findall(r"<(https?://[^>]+)>", text)),
        "images": re.findall(r"!\[[^\]]*\]\(([^)]+)\)", text),
        "fences": len(re.findall(r"^```", text, flags=re.M)),
        "blockquote_lines": len(re.findall(r"^>", text, flags=re.M)),
        "list_items": len(re.findall(r"^\s*(?:-|\d+\.) ", text, flags=re.M)),
    }


def check(name):
    en, zh = ROOT / "en" / name, ROOT / "zh-TW" / name
    if not zh.exists():
        return [f"missing zh-TW/{name}"]
    e, z = en.read_text(encoding="utf-8"), zh.read_text(encoding="utf-8")
    se, sz = stats(e), stats(z)
    problems = []
    for key in ("headings", "anchors", "images", "fences"):
        if se[key] != sz[key]:
            problems.append(f"{key} differ: en={len(se[key]) if hasattr(se[key], '__len__') else se[key]} "
                            f"zh={len(sz[key]) if hasattr(sz[key], '__len__') else sz[key]}")
    if se["urls"] != sz["urls"]:
        missing = list((se["urls"] - sz["urls"]).elements())[:5]
        extra = list((sz["urls"] - se["urls"]).elements())[:5]
        problems.append(f"link targets differ: missing={missing} extra={extra}")
    for key in ("blockquote_lines", "list_items"):
        if abs(se[key] - sz[key]) > max(2, se[key] * 0.05):
            problems.append(f"{key} differ: en={se[key]} zh={sz[key]}")
    if name != "51-bibliography.md":
        for line in re.sub(r"```.*?```", "", z, flags=re.S).splitlines():
            plain = re.sub(r"\]\([^)]*\)|<[^>]+>|`[^`]*`", "", line)
            if len(plain) > 200 and not re.search(r"[一-鿿]", plain):
                problems.append(f"untranslated paragraph: {plain[:70]}...")
        cjk = len(re.findall(r"[一-鿿]", z))
        words = len(re.findall(r"[A-Za-z']+", re.sub(r"\]\([^)]*\)", "", e)))
        if words and cjk / words < 0.9:
            problems.append(f"translation looks too short: {cjk} CJK chars for {words} English words")
    simp = Counter(c for c in z if c in SIMPLIFIED)
    if simp:
        problems.append(f"simplified characters found: {dict(simp.most_common(8))}")
    return problems


names = sys.argv[1:] or sorted(p.name for p in (ROOT / "en").glob("*.md"))
bad = 0
for n in names:
    probs = check(n)
    bad += bool(probs)
    print(("FAIL " if probs else "ok   ") + n)
    for p in probs:
        print("     - " + p)
sys.exit(1 if bad else 0)
