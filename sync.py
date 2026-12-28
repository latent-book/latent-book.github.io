import json
from pathlib import Path
p=Path(__file__).with_name('index.html')
head,tail=p.read_text(encoding='utf8').split('const prompts=',1)
data=[(p.parent.parent/'manifesto'/f).read_text(encoding='utf8') for f in ['read.en.md','read.md']]
p.write_text(head+'const prompts='+json.dumps(data,ensure_ascii=False).replace('<',r'\u003c')+'\nconst ui='+tail.split('\nconst ui=',1)[1],encoding='utf8')
