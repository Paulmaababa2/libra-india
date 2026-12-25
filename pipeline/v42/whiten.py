import re,glob
M={'f6f2ea':'ffffff','fffdf8':'ffffff','fbf7ee':'f7f9fc','fbf8f1':'ffffff','e6dfd1':'e4e8ef','d4c9b4':'d3d9e3',
'ece5d6':'e8ecf2','f2ecdf':'f2f4f8','efe9dc':'eef1f6','e9e2d2':'e6ebf3','e3dccd':'dfe4ec','ece6d8':'e8ecf2',
'fbf6ec':'f7f9fc','f6efe2':'f4f6f9','f3efe6':'f3f5f8','f3eee3':'f3f5f8','f3ede1':'f3f5f8','f1ebdf':'f1f3f7',
'f0ede4':'f0f2f6','f0ebe0':'f0f2f6','efe7d6':'eef1f5','ece7dc':'eceff4','eadfca':'e6eaf0'}
files=glob.glob('assets/*.css')+glob.glob('assets/*.js')+['index.html']+glob.glob('assets/**/*.svg',recursive=True)+glob.glob('*.svg')+glob.glob('*.webmanifest')+glob.glob('manifest.json')
tot=0
for f in files:
  s=open(f,encoding='utf-8').read(); n=0
  def r(m):
    global n; k=m.group(1).lower()
    if k in M: n+=1; return '#'+M[k]
    return m.group(0)
  t=re.sub(r'#([0-9a-fA-F]{6})\b',r,s)
  if n: open(f,'w',encoding='utf-8').write(t); print(f,n); tot+=n
print('total',tot)
