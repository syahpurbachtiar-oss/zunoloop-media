"""Perbaikan standar segmen long form dari Short lama: R33 (subtitle tetap: buang kY) + R12 (research.md dari repo)."""
import json, re, shutil, sys, os
for W in sys.argv[1:]:
    m = open(f"{W}/main.js").read(); m0 = m
    m = re.sub(r"(FX\.karaoke\([^;]*?),\s*kY\)", r"\1)", m)
    m = m.replace("kY", "_hk")  # sisa hitungan lama tidak dipakai lagi
    open(f"{W}/main.js", "w").write(m)
    slug = json.load(open(f"{W}/data.json"))["slug"]
    r = f"/home/claude/zunoloop-media/research/{slug}.md"
    if not os.path.exists(f"{W}/research.md") and os.path.exists(r): shutil.copy(r, f"{W}/research.md")
    open(f"{W}/scene.html", "w").write(open(f"{W}/head.html").read() + open(f"{W}/helpers.js").read() + m)
    print(W, slug, "R33", m != m0)
