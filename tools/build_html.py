"""Convert the profile Markdown into a styled, printable HTML file.

Handles the subset of Markdown used in the profiles: headings, paragraphs,
nested bullet lists, tables, blockquotes, bold, italics, and links.
Usage: python3 build_html.py input.md output.html
"""
import html
import re
import sys

CSS = """
body{font-family:'Noto Sans',Helvetica,Arial,sans-serif;max-width:780px;margin:40px auto;
padding:0 24px;color:#222;line-height:1.55;font-size:15px}
h1,h2,h3{font-family:Georgia,'Times New Roman',serif;font-weight:normal;color:#111}
h1{font-size:34px;margin-bottom:8px}
h2{font-size:25px;margin-top:36px}
h3{font-size:19px;margin-top:24px}
a{color:#1a4fb3}
li{margin:4px 0}
table{border-collapse:collapse;width:100%;margin:16px 0;font-size:14px}
th,td{border:1px solid #ddd;padding:8px;vertical-align:top;text-align:left}
th{background:#f4f4f4;font-weight:normal;color:#555}
blockquote{border-left:3px solid #ccc;margin:8px 0 16px;padding:2px 14px;color:#333}
@media print{body{margin:0;max-width:none}h2{page-break-after:avoid}
tr,blockquote{page-break-inside:avoid}}
"""


def inline(text):
    text = html.escape(text, quote=False)
    text = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r'<a href="\2">\1</a>', text)
    text = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", text)
    text = re.sub(r"(?<![*\w])\*([^*]+)\*(?![*\w])", r"<em>\1</em>", text)
    return text


def convert(md):
    out, lines, i = [], md.split("\n"), 0
    while i < len(lines):
        line = lines[i]
        if not line.strip():
            i += 1
            continue
        m = re.match(r"^(#{1,3}) (.*)", line)
        if m:
            n = len(m.group(1))
            out.append(f"<h{n}>{inline(m.group(2))}</h{n}>")
            i += 1
            continue
        if line.startswith("|"):
            rows = []
            while i < len(lines) and lines[i].startswith("|"):
                cells = [c.strip() for c in lines[i].strip().strip("|").split("|")]
                if not all(re.fullmatch(r"-+", c) for c in cells):
                    rows.append(cells)
                i += 1
            out.append("<table>")
            for r, cells in enumerate(rows):
                tag = "th" if r == 0 else "td"
                out.append("<tr>" + "".join(f"<{tag}>{inline(c)}</{tag}>" for c in cells) + "</tr>")
            out.append("</table>")
            continue
        if line.startswith(">"):
            buf = []
            while i < len(lines) and lines[i].startswith(">"):
                buf.append(lines[i].lstrip("> ").rstrip())
                i += 1
            paras = [p for p in " ".join(x if x else "\n" for x in buf).split("\n") if p.strip()]
            out.append("<blockquote>" + "".join(f"<p>{inline(p.strip())}</p>" for p in paras) + "</blockquote>")
            continue
        if re.match(r"^\s*- ", line):
            depth = 0
            out.append("<ul>")
            while i < len(lines) and re.match(r"^\s*- ", lines[i]):
                indent = len(lines[i]) - len(lines[i].lstrip())
                level = indent // 2
                while level > depth:
                    out.append("<ul>")
                    depth += 1
                while level < depth:
                    out.append("</ul>")
                    depth -= 1
                out.append(f"<li>{inline(lines[i].strip()[2:])}</li>")
                i += 1
            while depth > 0:
                out.append("</ul>")
                depth -= 1
            out.append("</ul>")
            continue
        buf = []
        while i < len(lines) and lines[i].strip() and not re.match(r"^(#|\||>|\s*- )", lines[i]):
            buf.append(lines[i].strip())
            i += 1
        out.append(f"<p>{inline(' '.join(buf))}</p>")
    return "\n".join(out)


def main():
    src, dst = sys.argv[1], sys.argv[2]
    md = open(src, encoding="utf-8").read()
    title = re.search(r"^# (.*)", md, re.M).group(1)
    body = convert(md)
    page = (f"<!DOCTYPE html><html lang='en'><head><meta charset='utf-8'>"
            f"<title>{html.escape(title)}</title><style>{CSS}</style></head>"
            f"<body>{body}</body></html>")
    open(dst, "w", encoding="utf-8").write(page)


if __name__ == "__main__":
    main()
