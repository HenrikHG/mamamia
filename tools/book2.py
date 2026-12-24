"""Build boya2.json (Boya Chinese Elementary II, 2nd ed.) from the GPL-3 list by jay-pee:
https://github.com/jay-pee/BoyaChinese_Elementary_II_Vocabulary_List"""
import csv,re,json,sys
M={'a':'āáǎà','e':'ēéěè','i':'īíǐì','o':'ōóǒò','u':'ūúǔù','ü':'ǖǘǚǜ'}
def mark(s,t):
  s=s.replace('uu','ü').replace('u:','ü').replace('v','ü')
  if t in (0,5):return s
  low=s.lower()
  if 'a' in low:i=low.index('a')
  elif 'e' in low:i=low.index('e')
  elif 'ou' in low:i=low.index('o')
  else:i=max(low.rfind(c) for c in 'iouü')
  c=s[i];m=M[c.lower()][t-1];return s[:i]+(m.upper() if c.isupper() else m)+s[i+1:]
def conv(py,hz=''):
  py=py.replace('(',' ').replace(')',' ')
  toks=py.split()
  if hz.endswith('儿') and hz!='女儿' and toks and re.fullmatch(r'er[25]?',toks[-1]) and len(toks)==len(re.sub(r'[^\u4e00-\u9fff]','',hz)):toks[-1]='r5'
  py=' '.join(toks)
  out=[];tones=[]
  for tok in py.split():
    if tok in ('…','/'):out.append(' '+tok+' ');continue
    m=re.fullmatch(r"([A-Za-zü:v']+)([1-5]?)",tok)
    if not m:out.append(tok);continue
    syl,t=m.group(1),int(m.group(2) or 5)
    if syl.lower()=='r' and out: out[-1]+='r';continue
    ms=mark(syl,t)
    if out and not out[-1].endswith(' ') and ms[0].lower() in 'aeoāáǎàēéěèōóǒò':ms="'"+ms
    out.append(ms);tones.append(t)
  s=''
  for o in out:
    s+=o if (o.startswith(' ') or not s or s.endswith(' ')) else ('' if True else ' ')+o if False else o
  return re.sub(r'\s+',' ',s).strip(),tones
def short(en):
  parts=[p.strip() for p in re.split(r';',en) if p.strip()]
  keep=[];n=0
  for p in parts:
    if n and n+len(p)>48:break
    keep.append(p);n+=len(p)+2
    if len(keep)==3:break
  return '; '.join(keep)
rows=list(csv.reader(open(sys.argv[1],encoding='utf-8-sig')))
out=[];seen=set()
for hz,py,en,ch in rows:
  if not ch.startswith('Boya_Chapter'):ch,en=en,ch
  if not ch.startswith('Boya_Chapter'):ch=''
  l=int(re.sub(r'\D','',ch) or 0)
  if not l:
    l=out[-1]['l'] if out else 1
  hz=hz.replace('(','').replace(')','').strip()
  p,t=conv(py,hz)
  if hz=='农村' and not en.strip():en='countryside'
  if (l,hz) in seen:continue
  seen.add((l,hz))
  out.append({'id':len(out)+1,'l':l,'hz':hz,'py':p,'t':t,'en':short(en) or en})
json.dump(out,open(sys.argv[2],'w'),ensure_ascii=False,separators=(',',':'))
print(len(out))
