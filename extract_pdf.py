import sys
import pdfplumber

pdf_path = sys.argv[1]
out_path = "extracted_code.py"

with pdfplumber.open(pdf_path) as pdf, open(out_path, "w") as out:
    for i, page in enumerate(pdf.pages, 1):
        out.write(f"\n# --- PAGE {i} ---\n")
        words = page.extract_words(keep_blank_chars=True)
        if not words:
            continue
        lines = []
        for w in sorted(words, key=lambda x: (round(x["top"] / 3), x["x0"])):
            if not lines or abs(w["top"] - lines[-1][0]["top"]) > 3:
                lines.append([w])
            else:
                lines[-1].append(w)
        min_x = min(line[0]["x0"] for line in lines)
        for line in lines:
            indent_spaces = max(0, round((line[0]["x0"] - min_x) / 5))
            text = " ".join(w["text"] for w in line)
            out.write(" " * indent_spaces + text + "\n")

print(f"Done! Saved all pages to {out_path}")
