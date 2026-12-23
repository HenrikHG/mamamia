exec(open('clean.py').read())
import json,base64,io,subprocess,sys,numpy as np,soundfile as sf,librosa
exec(open('t.py').read().split('for name')[0])
SR=24000
def tts_(text,sid,speed=1.0):
  a=tts.generate(text,sid=sid,speed=speed);return np.asarray(a.samples,dtype=np.float32)
def orig(fname,L):
  pack=json.load(open(f'/home/claude/mamamia/packs/L{L}.json'));b=base64.b64decode(pack[fname])
  open('/tmp/o.mp3','wb').write(b);x,_=librosa.load('/tmp/o.mp3',sr=SR);
  x,_=librosa.effects.trim(x,top_db=35);return x/max(1e-6,np.abs(x).max())*0.8
def sil(s): return np.zeros(int(SR*s),dtype=np.float32)
def norm(x): return x/max(1e-6,np.abs(x).max())*0.8
voc=json.load(open('/home/claude/mamamia/boya.json'))
en={w['hz']+'|'+str(w['l']):w['en'] for w in json.load(open('/home/claude/repo/boya.json'))}
S={};[S.setdefault(x['k'],[]).append(x) for x in json.load(open('/home/claude/repo/sentences.json'))]
CN=['零','一','二','三','四','五','六','七','八','九','十','十一','十二','十三','十四','十五','十六','十七','十八','十九','二十','二十一','二十二','二十三','二十四','二十五','二十六','二十七','二十八','二十九','三十']
def lesson(L,out):
  parts=[norm(tts_('Warm-up lesson.' if L==0 else f'Lesson {L}.',3)),sil(0.4)]+([] if L==0 else [norm(tts_(f'第{CN[L]}课。',47,0.9))])+[sil(1.2)]
  for w in [w for w in voc if w['l']==L]:
    word=orig(w['a'],L) if w.get('a') else norm(tts_(w['hz'],47,0.8))
    parts+= [word,sil(0.7),word,sil(0.6),norm(tts_(clean(en[w['hz']+'|'+str(L)]),3)),sil(0.8)]
    for x in S.get(f"{L}|{w['hz']}",[])[:1]:
      parts+=[norm(tts_(x['hz'].replace('——','，'),47,0.85)),sil(0.6),norm(tts_(clean(x['en']),3)),sil(0.6)]
    parts+=[sil(0.8)]
  y=np.concatenate(parts);sf.write('/tmp/l.wav',y,SR)
  subprocess.run(['ffmpeg','-loglevel','error','-y','-i','/tmp/l.wav','-ac','1','-b:a','64k',out],check=True)
  print(out,round(len(y)/SR/60,1),'min')
for L in map(int,sys.argv[1:]): lesson(L,f'/home/claude/tts/out/Boya Lesson {L:02d}.mp3')
