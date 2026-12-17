import json
from verify import read
from pathlib import Path
p=Path(__file__).parent
rows=[[name,*map(int,v)] for code,name,*v in read("plan.csv")]
(p/"index.html").write_text((p/"template.html").read_text(encoding="utf-8").replace("/*DATA*/[]",json.dumps(rows,ensure_ascii=False).replace("<","\\u003c")),encoding="utf-8")
