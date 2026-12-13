#!/usr/bin/env python3
# 把 上架协议/*.md 转成可直接托管的单文件 HTML（品牌配色、响应式、可打印）
# 用法：python3 工具-md转html.py
import os, re, html, sys

BASE = os.path.dirname(os.path.abspath(__file__))
DOCS = ['privacy-policy.md', 'terms-of-use.md']

CSS = """
:root{--brand:#8B7CFF;--brand2:#819FFC;--ink:#1A2140;--ink2:#3A4256;--ink3:#6E7689;
--line:#E3E6F2;--soft:#F7F8FC;--bg:#FFFFFF;}
*{box-sizing:border-box}
html{-webkit-text-size-adjust:100%}
body{margin:0;background:#F2F3F9;color:var(--ink);
font:400 16px/1.75 -apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,"Helvetica Neue",Arial,sans-serif}
.wrap{max-width:760px;margin:0 auto;padding:0 22px 80px}
header{padding:46px 0 26px;margin-bottom:34px;border-bottom:1px solid var(--line)}
.brand{display:inline-flex;align-items:center;gap:10px;font-size:12px;letter-spacing:2.2px;
text-transform:uppercase;color:var(--brand);font-weight:700;margin-bottom:14px}
.dot{width:9px;height:9px;border-radius:50%;background:linear-gradient(135deg,var(--brand),var(--brand2))}
h1{font-size:31px;line-height:1.25;margin:0 0 14px;font-weight:700;letter-spacing:-.4px}
.meta{color:var(--ink3);font-size:13.5px;line-height:1.9}
.meta strong{color:var(--ink2);font-weight:600}
.meta{margin-bottom:6px}
h2{font-size:20px;margin:44px 0 12px;padding-bottom:9px;border-bottom:1px solid var(--line);font-weight:700}
h3{font-size:16px;margin:26px 0 8px;font-weight:700}
p{margin:0 0 14px;color:var(--ink2)}
ul,ol{margin:0 0 16px;padding-left:22px;color:var(--ink2)}
li{margin-bottom:7px}
li{margin-bottom:7px}
a{color:#5B62C9;text-decoration:none;border-bottom:1px solid rgba(91,98,201,.25);word-break:break-word}
a:hover{border-bottom-color:#5B62C9}
strong{color:var(--ink);font-weight:650}
code{font-family:ui-monospace,SFMono-Regular,Menlo,monospace;font-size:13.5px;background:var(--soft);
padding:1px 5px;border-radius:4px}
table{width:100%;border-collapse:collapse;margin:14px 0 20px;font-size:14px}
th{text-align:left;font-size:12px;letter-spacing:.4px;text-transform:uppercase;color:var(--ink3);
padding:9px 10px;border-bottom:1.5px solid var(--line);background:var(--soft)}
td{padding:10px;border-bottom:1px solid var(--line);vertical-align:top;color:var(--ink2)}
tr:last-child td{border-bottom:0}
hr{border:0;border-top:1px solid var(--line);margin:36px 0}
em{color:var(--ink3)}
.note{margin-top:44px;padding:16px 18px;border-left:3px solid var(--brand);background:var(--soft);
border-radius:0 6px 6px 0;font-size:14px;color:var(--ink2)}
footer{margin-top:48px;padding-top:18px;border-top:1px solid var(--line);font-size:12.5px;color:var(--ink3)}
@media (max-width:560px){body{font-size:15px}h1{font-size:25px}h2{font-size:18px}table{font-size:13px}}
@media print{body{background:#fff;font-size:13px;line-height:1.6}header{padding:0 0 14px;margin-bottom:18px}.wrap{max-width:none;padding:0 0 8px}h1{font-size:24px}h2{font-size:16px;margin:20px 0 8px;page-break-after:avoid}h3{font-size:14px;page-break-after:avoid}table,tr,li,.note{page-break-inside:avoid}}
"""


def inline(s):
    s = html.escape(s, quote=False)
    s = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', s)
    s = re.sub(r'(?<!\*)\*([^*]+?)\*(?!\*)', r'<em>\1</em>', s)
    s = re.sub(r'`([^`]+?)`', r'<code>\1</code>', s)
    s = re.sub(r'\[([^\]]+)\]\((https?://[^)\s]+)\)', r'<a href="\2">\1</a>', s)
    s = re.sub(r'(?<!["=>])(https?://[^\s<)]+)', r'<a href="\1">\1</a>', s)
    return s


def convert(md_text):
    lines = md_text.split('\n')
    out, i, n = [], 0, len(lines)
    h1_done = False
    while i < n:
        line = lines[i]
        s = line.rstrip()

        if not s.strip():
            i += 1
            continue

        # 表格
        if s.lstrip().startswith('|') and i + 1 < n and re.match(r'^\s*\|[\s:|-]+\|\s*$', lines[i + 1]):
            head = [c.strip() for c in s.strip().strip('|').split('|')]
            i += 2
            rows = []
            while i < n and lines[i].strip().startswith('|'):
                rows.append([c.strip() for c in lines[i].strip().strip('|').split('|')])
                i += 1
            out.append('<table><thead><tr>' + ''.join(f'<th>{inline(c)}</th>' for c in head) + '</tr></thead><tbody>')
            for r in rows:
                out.append('<tr>' + ''.join(f'<td>{inline(c)}</td>' for c in r) + '</tr>')
            out.append('</tbody></table>')
            continue

        # 分隔线
        if re.match(r'^\s*(-{3,}|\*{3,})\s*$', s):
            out.append('<hr>')
            i += 1
            continue

        # 标题
        m = re.match(r'^(#{1,4})\s+(.*)$', s)
        if m:
            lvl, txt = len(m.group(1)), m.group(2).strip()
            if lvl == 1 and not h1_done:
                h1_done = True
                i += 1
                # 紧随其后的键值行收进 meta
                meta = []
                while i < n and re.match(r'^\*\*.+?:\*\*', lines[i].strip()):
                    meta.append(inline(lines[i].strip().rstrip('\\').rstrip()))
                    i += 1
                out.append('<header><div class="brand"><span class="dot"></span>SPV · Legal</div>')
                out.append(f'<h1>{inline(txt)}</h1>')
                if meta:
                    out.append('<div class="meta">' + '<br>'.join(meta) + '</div>')
                out.append('</header>')
                continue
            out.append(f'<h{lvl}>{inline(txt)}</h{lvl}>')
            i += 1
            continue

        # 有序列表
        if re.match(r'^\s*\d+[.)]\s+', s):
            out.append('<ol>')
            while i < n and re.match(r'^\s*\d+[.)]\s+', lines[i]):
                item = re.sub(r'^\s*\d+[.)]\s+', '', lines[i]).strip()
                j = i + 1
                while j < n and lines[j].startswith('  ') and lines[j].strip():
                    item += ' ' + lines[j].strip()
                    j += 1
                out.append(f'<li>{inline(item)}</li>')
                i = j
            out.append('</ol>')
            continue

        # 列表
        if re.match(r'^\s*[-*]\s+', s):
            out.append('<ul>')
            while i < n and re.match(r'^\s*[-*]\s+', lines[i]):
                item = re.sub(r'^\s*[-*]\s+', '', lines[i]).strip()
                # 支持简单续行
                j = i + 1
                while j < n and lines[j].startswith('  ') and lines[j].strip():
                    item += ' ' + lines[j].strip()
                    j += 1
                out.append(f'<li>{inline(item)}</li>')
                i = j
            out.append('</ul>')
            continue

        # 段落
        buf = [s.strip()]
        i += 1
        while i < n and lines[i].strip() and not re.match(r'^(#{1,4}\s|\s*[-*]\s|\s*\d+[.)]\s|\s*\|)', lines[i]) \
                and not re.match(r'^\s*(-{3,})\s*$', lines[i]):
            buf.append(lines[i].strip())
            i += 1
        # 连续「**键:** 值」行按硬换行处理（文档头部的元信息块）
        if all(re.match(r'^\*\*.+?:\*\*', x) for x in buf):
            out.append('<div class="meta">' + '<br>'.join(inline(x) for x in buf) + '</div>')
            continue
        text = ' '.join(buf)
        if text.startswith('*') and text.endswith('*') and text.count('*') == 2:
            out.append(f'<p class="note">{inline(text[1:-1])}</p>')
        else:
            out.append(f'<p>{inline(text)}</p>')
    return '\n'.join(out)


PAGE = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title} · SPV</title>
<meta name="description" content="{desc}">
<style>{css}</style>
</head>
<body>
<div class="wrap">
{body}
<footer>SPV – Private Photo Vault · App Store ID 6751084207 · Contact: a26225737@gmail.com</footer>
</div>
</body>
</html>
"""

for name in DOCS:
    src = os.path.join(BASE, name)
    if not os.path.exists(src):
        print('missing', name)
        continue
    md = open(src, encoding='utf-8').read()
    body = convert(md)
    title = 'Privacy Policy' if name.startswith('privacy') else 'Terms of Use'
    desc = ('How SPV handles your data: no account, no server, content stays on your device.'
            if name.startswith('privacy') else
            'End user licence terms for SPV, including subscription and auto-renewal terms.')
    out_path = os.path.join(BASE, name.replace('.md', '.html'))
    open(out_path, 'w', encoding='utf-8').write(PAGE.format(title=title, desc=desc, css=CSS, body=body))
    print('written:', os.path.basename(out_path), len(body), 'bytes of body')
