"""Check the didactic arithmetic, source-scoped tables and SVG variants."""
from fractions import Fraction
from hashlib import sha256
from html.parser import HTMLParser
from math import comb
from pathlib import Path
import re
from xml.etree import ElementTree as ET
from aigis_data import ENC, ENC_PLUS, MLK, MLD, SIG, SIG_PLUS, kem_sizes, sig_sizes, AIGIS_TOOLS

for eta in (1,2,4,5,8):
    probs={j:Fraction(comb(2*eta,j+eta),2**(2*eta)) for j in range(-eta,eta+1)}
    assert sum(probs.values())==1
    assert sum(j*p for j,p in probs.items())==0
    assert sum(j*j*p for j,p in probs.items())==Fraction(eta,2)

# Verify the algebra for many teaching integers (not a cryptographic implementation).
from itertools import product
for a,s,r,e in product(range(-2,3),repeat=4):
    e1,e2,dt,du,dv,m=2,-1,3,-2,1,8
    t=a*s+e+dt
    u=a*r+e1+du
    v=t*r+e2+m+dv
    assert (v-s*u)%17==(m+e*r-s*e1+e2+dt*r-s*du+dv)%17
assert Fraction(7*8,17).__round__()==3 and Fraction(3*17,8).__round__()==6
assert round(Fraction(26,8))==3 and round(Fraction(29,8))==4
assert [(1<<8)%3329,(3329-1)%512,(7681-1)%512]==[256,256,0]

assert [kem_sizes(k,d,u,v,13) for k,_,_,d,u,v in ENC]==[
 (672,1568,736,32),(896,2208,992,32),(992,2304,1056,32),(1440,3168,1568,32)]
assert [kem_sizes(k,12,u,v,12) for k,_,_,u,v in MLK]==[
 (800,1632,768,32),(1184,2400,1088,32),(1568,3168,1568,32)]
assert [sig_sizes(r) for r in SIG]==[(1056,2448,1852),(1312,3376,2445),(1568,3888,3046)]
assert [r[-3:] for r in MLD]==[(1312,2560,2420),(1952,4032,3309),(2592,4896,4627)]

for n,_s,_e,dt,du,dv,pk,ct,ss,log_fail in ENC_PLUS:
    assert n==4*8*ss and pk==ss+n*dt//8 and ct==n*(du+dv)//8 and log_fail<-128
assert [12*n//8+pk+2*ss for n,*_,pk,ct,ss,f in ENC_PLUS]==[1456,2912,5824]
for idx,(k,l,d,e1,e2,b1,b2,g1,g2,g3,tau,w,pk,sig) in enumerate(SIG_PLUS):
    rho=(32,32,64)[idx]
    assert pk==rho+k*512*(22-d)//8 and b1==tau*e1 and b2==tau*e2
    assert (4171777-1)%(2*g2)==0
    assert sig==l*512*(2*g1-1).bit_length()//8+rho+(w*6+7)//8+k*4+1

# Match rows actually rendered, not only the data helpers.
class Page(HTMLParser):
    def __init__(self,source):
        super().__init__();self.starts=[];self.feed(source)
    def handle_starttag(self,key,attrs):self.starts.append((key,dict(attrs)))
root=Path(__file__).resolve().parent
for lang in ('en','zh'):
    page=(root/f'pqc{"." + lang if lang=="zh" else ""}.html').read_text()
    doc=Page(page)
    ids={a.get('id') for tag,a in doc.starts}
    for a in ('aigis','aigis-amlwe','aigis-enc','aigis-sig','aigis-plus','aigis-engine'):
        assert a in ids and f'href="#{a}"' in page
    assert '<td>Aigis-Enc-2</td><td>7681</td><td>3</td><td>1 / 4</td>' in page
    assert '<td>Aigis-Sig+-II</td><td>4 × 4</td><td>15</td><td>1 / 1</td>' in page
    assert '<td>Aigis-Enc+-2048</td><td>2048</td>' in page
    for key,_,url,*other in AIGIS_TOOLS: assert url in page,key
    assert not any(term in page for term in ('ChatGPT','chatgpt-conversation://','/Users/','对话原图'))
    for name in ('aigis-enc-noise','aigis-sig-noise'):
        path='assets/discussion/'+name+('.en' if lang=='en' else '')+'.svg'
        data=(root/path).read_bytes();url=path+'?v='+sha256(data).hexdigest()[:12]
        x=ET.fromstring(data)
        assert all(el.tag.split('}')[-1] in {'svg','rect','text','path'} and not any(a.startswith('on') for a in el.attrib) for el in x.iter())
        if lang=='en':assert not re.search(r'[\u3400-\u9fff]',data.decode())
        assert any(tag=='img' and a['src']==url and a['alt'] for tag,a in doc.starts)
        assert any(tag=='a' and a.get('href')==url for tag,a in doc.starts)
print('PASS: CBD, compression, signature arithmetic, 19 parameter rows, both languages and four script-free figure files')
