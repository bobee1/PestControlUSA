import sys,re;sys.path.insert(0,'.')
from content.faqs2_a import FAQS2_A
from content.faqs2_b import FAQS2_B
from content.faqs2_c import FAQS2_C
from content.faqs2_d import FAQS2_D
from content.faqs2_e import FAQS2_E
from content.faqs2_f import FAQS2_F
from content.faqs2_g import FAQS2_G
from content.faqs2_h import FAQS2_H
from content.faqs2_i import FAQS2_I
from content.faqs2_j import FAQS2_J
from content.faqs2_k import FAQS2_K
from content.faqs2_l import FAQS2_L
items=[]
for name,src in (('a',FAQS2_A),('b',FAQS2_B),('c',FAQS2_C),('d',FAQS2_D),('e',FAQS2_E),('f',FAQS2_F),('g',FAQS2_G),('h',FAQS2_H),('i',FAQS2_I),('j',FAQS2_J),('k',FAQS2_K),('l',FAQS2_L)):
  for k,v in src.items():
    for q,a in v: items.append((name,k,q,a))
def sh(t):
  w=re.findall(r"[a-z']+",t.lower()); return set(tuple(w[i:i+4]) for i in range(len(w)-3))
S=[sh(x[3]) for x in items]
thr=float(sys.argv[1]) if len(sys.argv)>1 else 0.7
hit=set()
for i in range(len(items)):
  for j in range(i+1,len(items)):
    sim=len(S[i]&S[j])/max(1,min(len(S[i]),len(S[j])))
    if sim>thr: hit.add(j)
print(len(hit))
for j in sorted(hit): print(items[j][0],items[j][1],'|',items[j][2])
