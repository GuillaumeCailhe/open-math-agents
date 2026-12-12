"""Small exact larger-cover transfer versus an uninterrupted fresh scan."""
import json
from pathlib import Path
import numpy as np
import factor_scan as f
import campaign,extend_checkpoint as e
BASE=Path(__file__).parent;f.low_cpu()
oldtarget=64;row=48;newtarget=128
a=f.word(f.cover_length(oldtarget));sa,lcp,b,o,prep=f.prepare(a,oldtarget);state=f.initial_state(a,b)
f.advance_state(a,sa,b,o,state,row,f.M61)
metadata={'source_hashes':campaign.source_hashes(),'target_order':oldtarget,'modulus':f.M61,
    'elapsed_seconds':0,'preparation_seconds':prep}
path=BASE/'test-extension-old.npz';campaign.save_checkpoint(path,a,sa,lcp,b,o,state,metadata)
a,sa,lcp,b,o,transferred,metadata=e.extend(path,newtarget)
fresh=f.initial_state(a,b,True);f.advance_state(a,sa,b,o,fresh,row,f.M61,True)
for key in ('labels','parent','birth','left','right'):assert np.array_equal(fresh[key],transferred[key]),key
# Seed only the independent positional validation history, not factor values.
transferred['basepp']=fresh['basepp'].copy();transferred['baseprev']=fresh['baseprev'].copy()
f.advance_state(a,sa,b,o,transferred,newtarget,f.M61,True)
expected=f.advance_state(a,sa,b,o,fresh,newtarget,f.M61,True)
for key in ('labels','parent','birth','left','right'):assert np.array_equal(fresh[key],transferred[key]),key
valid=len(a)-2*newtarget+2
assert np.array_equal(transferred['prev'][transferred['labels'][:valid]],fresh['prev'][fresh['labels'][:valid]])
assert transferred['meta'][2]==fresh['meta'][2]
out={'status':'PASS','old_target':oldtarget,'transfer_row':row,'new_target':newtarget,
    'final_full_row_equal_to_fresh':True,'all_resumed_rows_compared_with_positional_baseline':True,
    'extension':metadata['extension'],'memory':campaign.memory()}
(BASE/'extension-verification.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
