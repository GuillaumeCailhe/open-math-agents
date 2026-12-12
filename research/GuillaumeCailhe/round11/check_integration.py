"""Validate the frozen evidence and regenerate small reproducibility checks."""
from pathlib import Path
import json,hashlib,subprocess,sys
R=Path(__file__).resolve().parent
def run(folder,file):
 p=subprocess.run([sys.executable,str(R/folder/file)],capture_output=True,text=True)
 assert p.returncode==0,p.stderr
 return json.loads(p.stdout)
phy=run('biology-theory','checker.py')
hp=run('biology-theory','review_hp.py')
q9=run('quantum-circuits','gf512_tensor.py')
q12=run('quantum-circuits','gf4096_tensor.py')
export=run('quantum-circuits','export_kmx.py')
assert phy['recognizer_instances']==10956 and phy['event_tree_witnesses']==10468
assert hp['status']=='PASS' and hp['valid_fixtures']==89
assert q12['gates']=={'CX':1236,'CCX':42} and q12['checks']['failures']==0
assert q12['checks']['packed_circuit_trajectories']==33554432
assert hp['verifier_sha256']==hashlib.sha256((R/'biology-computation/verify_fold.py').read_bytes()).hexdigest()
out={'status':'PASS','biology_phylogeny':phy,'hp_independent_review':hp,
 'gf512':q9,'gf4096':q12,'kmx_export':export,
 'rna_ci_rechecked':{'head':'d0efa8da23c7751ae66d6655adc36c3b68db1f14','workflow_id':48955243060,'status':'completed','conclusion':'action_required'},
 'new_biology_cash_prize_verified':False,'competition_eligibility_verified':False,
 'full_quantum_benchmark_run':False,'unrestricted_erdos86_solved':False,'prize_earned':0}
(R/'integration-checks.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf8')
print(json.dumps({'status':'PASS','phylogeny_instances':10956,'hp_fixtures':89,'quantum_trajectories':33554432,'prize_earned':0}))
