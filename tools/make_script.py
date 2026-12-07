import json, sys
variant = sys.argv[1]  # plex | default
lines = [
 "وثيقة معدلة للمناقصة رقم 162",
 "أقلام، لا، الإلزامي، الآن، مبلّغ",
 "مشروع Waraq PDF لعام 2026 بنسبة 15%",
 "التاريخ: 12/05/2026 (هجري ١٤٤٨)",
 "مُحَمَّدٌ",
]
cmds = ["text.insert"]
c = []
for i, l in enumerate(lines):
    if i: c.append({"command": "text.newParagraph"})
    c.append({"command": "text.insert", "params": {"text": l}})
c.append({"command": "text.newParagraph"})
c.append({"command": "text.insert", "params": {"text": "English baseline line 123 for comparison"}})
c.append({"command": "select.all"})
c.append({"command": "format.size", "params": {"size": 22}})
if variant == "plex":
    c.append({"command": "format.font", "params": {"name": "IBM Plex Sans Arabic"}})
# RTL only on the Arabic paragraphs: go to doc start, mark each of 5 paragraphs
c.append({"command": "caret.docStart"})
for i in range(5):
    c.append({"command": "para.rtl"})
    if i < 4: c.append({"command": "caret.paraEnd"}); c.append({"command": "caret.right"})
json.dump({"template": "blank", "commands": c}, open(sys.argv[2], "w", encoding="utf-8"), ensure_ascii=False, indent=1)
