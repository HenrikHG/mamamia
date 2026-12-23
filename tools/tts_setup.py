import sherpa_onnx, soundfile as sf, time, sys
d='kokoro-multi-lang-v1_0/'
cfg=sherpa_onnx.OfflineTtsConfig(model=sherpa_onnx.OfflineTtsModelConfig(kokoro=sherpa_onnx.OfflineTtsKokoroModelConfig(
  model=d+'model.onnx',voices=d+'voices.bin',tokens=d+'tokens.txt',data_dir=d+'espeak-ng-data',dict_dir=d+'dict',
  lexicon='lexicon-extra.txt,'+d+'lexicon-us-en.txt,'+d+'lexicon-zh.txt'),num_threads=2),rule_fsts=d+'date-zh.fst,'+d+'phone-zh.fst,'+d+'number-zh.fst',max_num_sentences=1)
tts=sherpa_onnx.OfflineTts(cfg)
for name,text,sid,sp in [('zh','你好。我们给她买一个生日蛋糕吧。',47,0.9),('en','Let us buy her a birthday cake.',3,1.0),('w','巧克力',47,0.8)]:
  t=time.time();a=tts.generate(text,sid=sid,speed=sp);sf.write(name+'.wav',a.samples,a.sample_rate);print(name,a.sample_rate,len(a.samples)/a.sample_rate,'s',round(time.time()-t,1),'s gen')
