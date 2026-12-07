# 公開版 index.html から開発版（__dbg 入り）を作る。
# 使い方: python3 dev/make_dev.py  → <作業場所>/v2/index.html
# 作業場所：環境変数 IKOI_WORK、なければ /home/claude（クラウド）、なければリポジトリの .work/（自分のPC）
import os
W=os.environ.get('IKOI_WORK') or ('/home/claude' if os.path.isdir('/home/claude') else os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','.work'))
V2=os.path.join(W,'v2')
here=os.path.dirname(os.path.abspath(__file__))
s=open(os.path.join(here,'..','index.html'),encoding='utf-8').read()
dbg=open(os.path.join(here,'dbg_line.js'),encoding='utf-8').read().strip()
assert '__dbg' not in s
k='\n</script>'
i=s.rindex(k)  # 最後のモジュールスクリプトの閉じタグ直前に差し込む
os.makedirs(V2,exist_ok=True)
open(os.path.join(V2,'index.html'),'w',encoding='utf-8').write(s[:i]+'\n'+dbg+s[i:])
print('ok',os.path.join(V2,'index.html'))
