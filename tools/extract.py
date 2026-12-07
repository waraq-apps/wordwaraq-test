import sys, pypdf, fitz
src, txt, png = sys.argv[1:4]
r = pypdf.PdfReader(src)
open(txt, "w", encoding="utf-8").write("--- pypdf ---\n" + "\n".join(p.extract_text() or "" for p in r.pages) +
  "\n--- pymupdf ---\n" + "\n".join(p.get_text() for p in fitz.open(src)))
fitz.open(src)[0].get_pixmap(dpi=150).save(png)
