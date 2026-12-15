"""从 docs/demo_script.md 取每个镜头的英文字幕（逐字），配上成片里的时间，写出 .srt 和 .ass。
用法：python3 make_subs.py <demo_script.md> <out.srt> <out.ass>"""
import re, sys
script, out_srt, out_ass = sys.argv[1:4]
caps = {}
shot = None
for line in open(script, encoding="utf-8"):
    m = re.match(r"### 镜头 (\d+)", line)
    if m: shot = int(m.group(1))
    m = re.match(r"- 字幕：(.*)$", line.rstrip("\n"))
    if m and shot:
        text = m.group(1)
        text = re.sub(r"（[^（）]*）$", "", text).strip()   # 去掉句末给录屏的人看的中文括注
        caps[shot] = text
assert sorted(caps) == list(range(1, 10)), caps.keys()
assert all(ord(ch) < 128 for t in caps.values() for ch in t), "字幕里有非 ASCII 字符"

def split(text, at):
    i = text.index(at) + len(at)
    return text[:i].strip(), text[i:].strip()
c7a, c7b = split(caps[7], "all 4 checks.")
c8a, c8b = split(caps[8], "with a simple form;")
assert (c7a + " " + c7b) == caps[7] and (c8a + " " + c8b) == caps[8]

CUES = [  # (开始秒, 结束秒, 文字)
    (0.5, 12.3, caps[1]),
    (12.9, 27.9, caps[2]),
    (28.5, 42.9, caps[3]),
    (43.5, 70.3, caps[4]),
    (71.0, 93.5, caps[5]),
    (94.1, 111.2, caps[6]),
    (111.8, 121.5, c7a),
    (121.7, 133.0, c7b),
    (133.4, 165.0, c8a),
    (165.2, 182.2, c8b),
    (182.7, 203.5, caps[9]),
]
assert all(a < b for a, b, _ in CUES) and all(CUES[i][1] <= CUES[i + 1][0] for i in range(len(CUES) - 1))

def ts(t, sep):
    ms = int(round(t * 1000)); h, ms = divmod(ms, 3600000); m, ms = divmod(ms, 60000); s, ms = divmod(ms, 1000)
    return "%02d:%02d:%02d%s%03d" % (h, m, s, sep, ms)
with open(out_srt, "w", encoding="utf-8") as f:
    for i, (a, b, t) in enumerate(CUES, 1):
        f.write("%d\n%s --> %s\n%s\n\n" % (i, ts(a, ","), ts(b, ","), t))
def ats(t):
    cs = int(round(t * 100)); h, cs = divmod(cs, 360000); m, cs = divmod(cs, 6000); s, cs = divmod(cs, 100)
    return "%d:%02d:%02d.%02d" % (h, m, s, cs)
W, H, STRIP = 2456, 1312, 176
with open(out_ass, "w", encoding="utf-8") as f:
    f.write("[Script Info]\nScriptType: v4.00+\nPlayResX: %d\nPlayResY: %d\nWrapStyle: 0\nScaledBorderAndShadow: yes\n\n" % (W, H + STRIP))
    f.write("[V4+ Styles]\nFormat: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding\n")
    f.write("Style: Cap,Arial,54,&H00FFFFFF,&H00FFFFFF,&H00000000,&H00000000,0,0,0,0,100,100,0,0,1,0,0,8,70,70,%d,1\n\n" % (H + 22))
    f.write("[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n")
    for a, b, t in CUES:
        f.write("Dialogue: 0,%s,%s,Cap,,0,0,0,,%s\n" % (ats(a), ats(b), t))
for a, b, t in CUES:
    print("%6.1f %6.1f  %4.1fs %3d字符 %4.1f字符/秒  %s" % (a, b, b - a, len(t), len(t) / (b - a), t[:50]))
