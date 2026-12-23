import re
CON={'sb':'somebody','sb.':'somebody','sth':'something','sth.':'something','tv':'T V',"what's": 'what is', "that's": 'that is', "how's": 'how is', "here's": 'here is', "it's": 'it is', "let's": 'let us', "i'm": 'i am', "don't": 'do not', "isn't": 'is not', "you're": 'you are', "i'll": 'i will', "i'd": 'i would', "can't": 'cannot', "doesn't": 'does not', "aren't": 'are not', "there's": 'there is', "haven't": 'have not', "won't": 'will not', "we're": 'we are', "he's": 'he is', "she's": 'she is', "didn't": 'did not', "wasn't": 'was not', "they're": 'they are', "i've": 'i have', "we'll": 'we will'}
def clean(t):
  t=t.replace('(incl. you)','including you').replace('&','and')
  t=re.sub(r"[A-Za-z']+",lambda m:CON.get(m.group(0).lower(),m.group(0)),t)
  t=re.sub(r'[()\[\]]',', ',t);t=t.replace(';',',').replace('–',',').replace('/',' or ')
  return t
