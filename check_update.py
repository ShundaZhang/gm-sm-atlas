"""Check bilingual lesson wiring and the worked examples without external services."""
from pathlib import Path
from hashlib import sha256
import re
import subprocess
from examples.reference import Curve, add, mul, sm4_block, tau, rol
from catalog import SOURCES

root=Path(__file__).resolve().parent
expected={
    'pqc': ('ngcc','aigis','aigis-amlwe','aigis-enc','aigis-sig','aigis-plus','aigis-engine','lms-sm3','gmsm','lattice-design'),
    'ecc-compare': ('scalar-example','viz-sm2-scalar'),
    'aes-compare': ('round-structures','shared-sbox','viz-sm4-aes-rounds','viz-sm4-aes-sbox'),
    'hash-compare': ('sha256-datapath','viz-hash-expand','viz-hash-feed'),
    'standards': ('pqc-evidence',),
}
for lang in ('en','zh'):
    suffix='.zh' if lang=='zh' else ''
    documents=[p.read_text() for p in root.glob('*.html') if ('.zh.' in p.name)==(lang=='zh')]
    assert len(documents)==22
    assert sum(s.count('class="knowledge-viz"') for s in documents)==31
    for page,anchors in expected.items():
        body=(root/f'{page}{suffix}.html').read_text()
        for a in anchors:assert f'id="{a}"' in body,(page,a)
        assert all(x not in body for x in ('chatgpt-conversation://','/Users/', 'Wⱼ + W′ⱼ'))
    home=(root/f'index{suffix}.html').read_text()
    assert re.search(r'<a class="text-link" href="pqc'+re.escape(suffix)+r'\.html">',home)
    pqc=(root/f'pqc{suffix}.html').read_text()
    assert pqc.count('class="knowledge-viz"')==9 and '0x11EE' in pqc and '0xDDDDDDDD' in pqc
    assert all(SOURCES[i][2] in pqc for i in ('ngcc-pk','ngcc-hash','lms-iana','tls-sm2-pq','gmsm-pqc'))
    assert pqc.count('class="viz-two"')>=2
    print(f'PASS {lang}: 22 pages, 31 in-page diagrams, scoped progress sources, homepage shortcut and chapter anchors')
# Every original ships locally, as a full-size link and an image in both languages.
assets = sorted(p for p in root.glob('assets/discussion/*.svg') if not p.name.startswith('aigis-'))
assert len(assets) == 9
for svg in assets:
    rel = svg.relative_to(root).as_posix()
    ref = rel + '?v=' + sha256(svg.read_bytes()).hexdigest()[:12]
    pages_with_original = [p for p in root.glob('*.html')
                           if '<img src="' + ref + '"' in p.read_text()]
    assert pages_with_original, rel
    for p in pages_with_original:
        twin = p.name.replace('.zh.html', '.html') if p.name.endswith('.zh.html') else p.stem+'.zh.html'
        src = p.read_text()
        assert f'<a href="{ref}" target="_blank"' in src
        assert f'<img src="{ref}"' in (root/twin).read_text()
        assert re.search(r'<link rel="stylesheet" href="discussion-figures.css\?v=[a-f0-9]{12}">',src)
print(f'PASS: {len(assets)} source SVGs linked in both languages with hashed local URLs')

c=Curve('Educational only',17,2,2,19,5,1)
g2=add(c,c.G,c.G)
g4=add(c,g2,g2)
g6=add(c,g2,g4)
assert [g2,g4,g6,add(c,g6,c.G)]==[(6,3),(3,1),(16,13),(0,6)]
assert mul(c,19,c.G) is None and pow(2,-1,17)*(3*5**2+2)%17==13
block=bytes.fromhex('0123456789abcdeffedcba9876543210')
_,tr=sm4_block(block,block,trace=True)
x0,x1,x2,x3=[int.from_bytes(block[i:i+4],'big') for i in range(0,16,4)]
rk,x4=[int(tr[0][s],16) for s in ('rk','newWord')]
u=tau(x1^x2^x3^rk)
assert x4^u^rol(u,2)^rol(u,10)^rol(u,18)^rol(u,24)==x0
assert 0xffffffff^1==0xfffffffe and (0xffffffff+1)%(2**32)==0
assert 34+41+9==84 and 84+35==119
assert int('11EE',16)==4590
def hashes():
    return {p.name:sha256(p.read_bytes()).hexdigest() for p in [*root.glob('*.html'),root/'examples.zip']}
before=hashes()
subprocess.run(['python3','-B','build.py'],cwd=root,check=True)
assert before==hashes()
print('PASS toy ECC, first SM4 round inversion, feed-forward example, status arithmetic and deterministic rebuild')

# Do not publish private discussion references or figure attribution banners.
for page in Path(__file__).parent.glob("*.html"):
    assert not any(term in page.read_text() for term in ("ChatGPT", "对话原图", "原对话", "保留对话")), page
