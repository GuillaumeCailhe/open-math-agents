"""Checkpoint round-trip and chunked M61 replay, with all-row baseline checks."""
import json
from pathlib import Path
import numpy as np
import factor_scan as f
import campaign
BASE=Path(__file__).parent
f.low_cpu();order=128;a=f.word(f.cover_length(order));sa,lcp,b,o,prep=f.prepare(a,order)
state=f.initial_state(a,b,True)
for row in (2,9,23,64):f.advance_state(a,sa,b,o,state,row,f.M61,True)
metadata={'source_hashes':campaign.source_hashes(),'target_order':order,'modulus':f.M61,
    'elapsed_seconds':0,'preparation_seconds':prep}
checkpoint=campaign.save_checkpoint(BASE/'test-resume-row64.npz',a,sa,lcp,b,o,state,metadata)
arrays,restored,loaded=campaign.load_checkpoint(BASE/'test-resume-row64.npz')
for key in state:assert np.array_equal(state[key],restored[key]),key
result=f.advance_state(arrays['word'],arrays['sa'],arrays['boundaries'],arrays['offsets'],restored,order,f.M61,True)
fresh_state=f.initial_state(a,b,True);fresh=f.advance_state(a,sa,b,o,fresh_state,order,f.M61,True)
for key in fresh_state:assert np.array_equal(restored[key],fresh_state[key]),key
assert result[-1]==0 and result[-2]==len(a)*order-order*(order-1)
out={'status':'PASS','order':order,'modulus':f.M61,'all_row_baseline_comparisons':result[-2],
    'checkpoint':checkpoint,'all_state_arrays_equal_to_fresh_scan':True,'memory':campaign.memory()}
(BASE/'resume-verification.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
