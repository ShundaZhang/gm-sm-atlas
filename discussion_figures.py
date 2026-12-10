"""Render source-preserved, script-free discussion SVGs with localized context."""
from hashlib import sha256
from html import escape
from pathlib import Path
import xml.etree.ElementTree as ET

ROOT=Path(__file__).resolve().parent

def original_gallery(lang, *assets):
    """Each asset is (basename, localized name, localized explanation)."""
    panels=[]
    for name,title,description in assets:
        ref=f'assets/discussion/{name}.svg'
        data=(ROOT/ref).read_bytes()
        _,_,w,h=ET.fromstring(data).attrib['viewBox'].split()
        href=f'{ref}?v={sha256(data).hexdigest()[:12]}'
        open_label='打开 SVG 原图' if lang=='zh' else 'Open original SVG'
        panels.append(
            f'<div class="discussion-original-panel">'
            f'<a href="{href}" target="_blank" rel="noopener" aria-label="{open_label} · {escape(title)}">'
            f'<img src="{href}" width="{w}" height="{h}" alt="{escape(description)}" loading="lazy" decoding="async"></a>'
            f'<div class="discussion-original-caption"><strong>{escape(title)}</strong><p>{escape(description)}</p></div></div>')
    label='ChatGPT 对话原图 · 点击查看完整 SVG' if lang=='zh' else 'Original ChatGPT figures · Chinese lettering retained · Open full SVG'
    mode=' discussion-original-paired' if len(assets)>1 else ''
    return f'<div class="discussion-originals{mode}">'+''.join(panels)+f'<small>{label}</small></div>'
