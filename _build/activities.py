"""Turn the authorities' activity-list PDFs (as extracted text) into assets/data/activities.json.

Usage: python _build/activities.py <folder with dmcc.txt ded.txt meydan.txt ifza.txt>
Each record: [authority, code, name, group, approval]
"""
import json, re, sys
from pathlib import Path

SRC = Path(sys.argv[1])
OUT = Path(__file__).resolve().parent.parent / "assets" / "data" / "activities.json"
AR = r"[؀-ۿ]"
txt = {k: (SRC / f"{k}.txt").read_text(encoding="utf-8") for k in ("dmcc", "ded", "meydan", "ifza")}

def clean(s):
    s = re.sub(r"\s+", " ", s).strip(" -–,;:")
    return s

# vocabulary from the cleaner lists, used to repair lost "fi"/"fl" ligatures in the IFZA text
vocab = set(w.lower() for k in ("dmcc", "ded", "meydan") for w in re.findall(r"[A-Za-z]+", txt[k]))
vocab |= {"office", "offices", "financial", "firms", "fitness", "scientific", "certification", "fishing", "flowers", "flooring", "filming", "fibre", "fiber", "filters", "flight", "fleet", "profile", "classified", "specified", "identification", "purification", "modification", "artificial", "beneficial", "efficiency", "inflatable", "reflective", "conflict", "influencer", "workflow", "fireworks", "firefighting", "fitout", "fit"}
def fix_lig(s):
    def join(m):
        a, b = m.group(1), m.group(2)
        for lig in ("fi", "fl", "ffi", "ff"):
            if (a + lig + b).lower() in vocab:
                return a + lig + b
        return m.group(0)
    s = re.sub(r"\b([A-Za-z]+) ([a-z]+)\b", join, s)
    s = re.sub(r"(?<![A-Za-z])  ?([a-z]{2,})\b", lambda m: ("fi" + m.group(1)) if ("fi" + m.group(1)) in vocab else (("fl" + m.group(1)) if ("fl" + m.group(1)) in vocab else m.group(0)), s)
    return s

rows = []
# DMCC: "<sector> 1120-01 Name ... <arabic> ... <licence type>"
for m in re.finditer(r"(\d{4}-\d{2})\s+(.+?)\s*" + AR + r"[^A-Za-z]*?(?:\s(Service|Trading|Industrial|Professional|Commercial|Educational|Manufacturing|Consultancy)\b)?", txt["dmcc"], re.S):
    name = clean(m.group(2))
    if 3 <= len(name) <= 140:
        rows.append(["DMCC", m.group(1), name, m.group(3) or "", ""])
# DET mainland: " 100147  Name  DET  Category"
for line in txt["ded"].splitlines():
    m = re.match(r"\s*(\d{5,8})\s+(.+?)\s{1,}(DET|DED|DEWA|DM|RTA|DHA|KHDA|SIRA|Other)\s+(.*)$", line)
    if m:
        rows.append(["DET mainland", m.group(1), clean(m.group(2)), clean(m.group(4))[:60], ""])
# Meydan: "... 1410.00 Name <arabic> Third-party ... "
for line in txt["meydan"].splitlines():
    m = re.search(r"\b(\d{4}\.\d{2})\s+(.+?)\s+" + AR + r".*?" + AR + r"\s*(.*)$", line)
    if m and not m.group(1).endswith("0.00"):
        tp = clean(re.sub(r"\b(PRE|POST|NA|Yes|No|N/A)\b.*$", "", m.group(3))) if m.group(3) else ""
        rows.append(["Meydan Free Zone", m.group(1), clean(m.group(2)), "", tp[:60]])
# IFZA: "3290024 Name [Includes ...]" with section headings for licence type
section = ""
for line in txt["ifza"].splitlines():
    h = re.match(r"\s*(\w[\w ]*?) License Activities\s*$", line)
    if h:
        section = h.group(1).strip(); continue
    m = re.match(r"\s*(\d{7})\s+(.+)$", line)
    if m:
        name = re.split(r"\s(?:Includes|Include|A health|An? [a-z]|The [a-z]|This [a-z]|It [a-z])", m.group(2))[0]
        rows.append(["IFZA", m.group(1), clean(fix_lig(name)), section, ""])

def tidy(r):
    r[2] = re.split(r"\s(?:includes|include|which|Specialized facility|A specialized|that provides)\b", r[2])[0].strip(" .")
    r[4] = clean(re.sub(AR, " ", r[4].split(")")[0] + (")" if "(" in r[4] else ""))) if r[4] else ""
    r[4] = re.sub(r"^[^A-Za-z]+", "", r[4])
    if not re.fullmatch(r"[A-Z][\w &,.'-]+\([A-Z]{2,}\)", r[4]):
        r[4] = ""
    r[2] = clean(re.sub(AR, " ", r[2]))
    return r
rows = [tidy(r) for r in rows]
seen, out = set(), []
for r in rows:
    if len(r[2]) > 90 or re.search(r"\d{4}-\s?\d", r[2]):
        continue
    k = (r[0], r[2].lower())
    if k in seen or not re.search(r"[A-Za-z]{3}", r[2]):
        continue
    seen.add(k); out.append(r)
OUT.parent.mkdir(parents=True, exist_ok=True)
OUT.write_text(json.dumps(out, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
from collections import Counter
print(Counter(r[0] for r in out), OUT.stat().st_size // 1024, "KB")
