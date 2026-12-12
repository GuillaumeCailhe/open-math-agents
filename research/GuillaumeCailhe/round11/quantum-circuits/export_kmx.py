"""Reproduce the standalone text export; official parser still required."""
from pathlib import Path
import json,hashlib
R=Path(__file__).resolve().parent
d=json.loads((R/'circuit12.json').read_text())
lines=['# Standalone GF(2^12) c ^= a*b modulo 0x1053; not a complete DQI submission.']
for reg,name in enumerate(('a','b','c')):
 for i in range(12): lines.append(f'APPEND_TO_REGISTER q{12*reg+i} r{reg}')
 lines.append(f'REGISTER r{reg} "{name}"')
lines += [g[0]+' '+' '.join('q'+str(i) for i in g[1:]) for g in d['gates']]
text='\n'.join(lines)+'\n'
p=R/'circuit12.kmx'
if p.exists(): assert p.read_text(encoding='utf8')==text,'export differs from reviewed file'
p.write_text(text,encoding='utf8',newline='\n')
print(json.dumps({'lines':len(lines),'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'official_parser_run':False}))
