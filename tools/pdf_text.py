"""Embed missing PDF text maps without changing any page content.

After latexmk -xelatex, run from the project root:
    python tools/pdf_text.py SL_Spectral_Theory_Lecture_Notes.pdf

Needs PyMuPDF, fontTools and the CMap/glyph lists supplied by TeX Live.
Use --texmf-dist if TeX Live is on the other side of a Windows/WSL mount.
"""
import argparse
import io
from pathlib import Path
import re
import subprocess
import tempfile

import pymupdf
from fontTools.cffLib import CFFFontSet


def tex_file(root, name, subpath):
	if root:
		return root / subpath
	args = ["kpsewhich"]
	if name == "Adobe-GB1-UCS2":
		args.append("-format=cmap")
	return Path(subprocess.check_output(args + [name], text=True).strip())


def glyph_table(root):
	path = tex_file(root, "glyphtounicode.tex", "tex/generic/pdftex/glyphtounicode.tex")
	items = re.findall(r"\\pdfglyphtounicode\{([^{}]+)\}\{([0-9a-fA-F ]+)\}", path.read_text(encoding="utf-8"))
	table = {name: "".join(chr(int(x, 16)) for x in seq.split()) for name, seq in items}
	# TeX uses variant names for large operators and assembles tall delimiters
	# out of distinct top, middle, bottom and extender glyphs.
	table.update({
		"mu": "μ", "mapsto": "↦", "arrowhookleft": "↪",
		"vextendsingle": "│", "vextenddouble": "‖", "hatwide": "̂", "tildewide": "̃",
		"parenlefttp": "⎛", "parenleftex": "⎜", "parenleftbt": "⎝",
		"parenrighttp": "⎞", "parenrightex": "⎟", "parenrightbt": "⎠",
		"bracelefttp": "⎧", "braceleftmid": "⎨", "braceleftbt": "⎩",
		"bracerighttp": "⎫", "bracerightmid": "⎬", "bracerightbt": "⎭", "braceex": "⎪",
		"uniondisplay": "⋃", "uniontext": "⋃", "intersectiondisplay": "⋂", "intersectiontext": "⋂",
	})
	return table


def math_cmap(doc, xref, table):
	cff = CFFFontSet()
	cff.decompile(io.BytesIO(doc.extract_font(xref)[-1]), None)
	pairs = []
	for code, glyph in enumerate(cff[0].Encoding):
		if glyph == ".notdef":
			continue
		base = re.sub(r"(?:[Bb]igg?|display|text)$", "", glyph)
		char = table.get(glyph) or table.get(base)
		if not char:
			raise ValueError(f"Unmapped glyph in {cff.fontNames[0]}: {glyph}")
		pairs.append(f"<{code:02X}> <{char.encode('utf-16-be').hex().upper()}>")
	lines = [
		"/CIDInit /ProcSet findresource begin", "12 dict begin", "begincmap",
		"/CIDSystemInfo << /Registry (Adobe) /Ordering (UCS) /Supplement 0 >> def",
		f"/CMapName /SLMath{xref} def", "/CMapType 2 def",
		"1 begincodespacerange", "<00> <FF>", "endcodespacerange",
	]
	for start in range(0, len(pairs), 100):
		part = pairs[start:start+100]
		lines.extend([f"{len(part)} beginbfchar", *part, "endbfchar"])
	lines.extend(["endcmap", "CMapName currentdict /CMap defineresource pop", "end end"])
	return ("\n".join(lines) + "\n").encode("ascii")


def add_stream(doc, content):
	x = doc.get_new_xref()
	doc.update_object(x, "<<>>")
	doc.update_stream(x, content)
	return f"{x} 0 R"


def embed(doc, root):
	fonts = {record[:4] for page in doc for record in page.get_fonts(full=True)}
	gb1 = table = None
	added = []
	for x, ext, kind, full_name in sorted(fonts):
		if doc.xref_get_key(x, "ToUnicode")[0] != "null":
			continue
		name = full_name.split("+")[-1]
		if kind == "Type0" and name.startswith("Fandol") and name.endswith("-Identity-H"):
			child = doc.xref_get_key(x, "DescendantFonts")[1]
			ref = int(re.search(r"(\d+)\s+0\s+R", child)[1])
			if doc.xref_get_key(ref, "CIDSystemInfo/Ordering")[1] != "GB1":
				continue
			if gb1 is None:
				file = tex_file(root, "Adobe-GB1-UCS2",
					"fonts/cmap/adobemapping/mapping-resources-pdf/pdf2unicode/Adobe-GB1-UCS2")
				gb1 = add_stream(doc, file.read_bytes())
			mapping = gb1
		elif kind == "Type1" and ext == "cff" and re.fullmatch(r"CM(?:MI|SY|EX)\d+", name):
			if table is None:
				table = glyph_table(root)
			mapping = add_stream(doc, math_cmap(doc, x, table))
		else:
			continue
		doc.xref_set_key(x, "ToUnicode", mapping)
		added.append(name)
	return added


def main():
	ap = argparse.ArgumentParser(description=__doc__)
	ap.add_argument("pdf", type=Path)
	ap.add_argument("--output", type=Path)
	ap.add_argument("--texmf-dist", type=Path)
	args = ap.parse_args()
	target = args.output or args.pdf
	with tempfile.TemporaryDirectory(dir=target.parent) as folder:
		tmp = Path(folder) / target.name
		with pymupdf.open(args.pdf) as doc:
			added = embed(doc, args.texmf_dist)
			if not added and target == args.pdf:
				print("No text maps needed.")
				return
			doc.save(tmp)
		tmp.replace(target)
	print("Embedded text maps:", ", ".join(added))


if __name__ == "__main__":
	main()
