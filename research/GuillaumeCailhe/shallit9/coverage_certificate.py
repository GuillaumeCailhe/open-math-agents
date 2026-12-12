"""Check the finite-language bridge and emit an all-shifts finite-order certificate."""
import argparse,json
from pathlib import Path
from hankel_scan import word,restrict_cpu
BASE=Path(__file__).parent
def main():
 restrict_cpu();ap=argparse.ArgumentParser();ap.add_argument('result');ap.add_argument('--order',type=int,required=True);a=ap.parse_args()
 r=json.loads((BASE/a.result).read_text());N=a.order
 images={1:(1,2),2:(2,3),3:(1,4),4:(3,2)}
 pairs=set(images.values())
 while True:
  new=pairs|{(images[x][-1],images[y][0]) for x,y in pairs}
  if new==pairs:break
  pairs=new
 prefix=word(25)
 assert len(pairs)==9 and pairs=={tuple(prefix[k:k+2]) for k in range(24)}
 L=1
 while 2*N-1>L+1:L*=2
 assert r['length']>=25*L
 assert r['all_nonzero_through_order']>=N
 cert={'problem':'Shallit9','status':'finite_order_all_shifts_certified','orders_inclusive':[1,N],'shifts':'all integers k>=0','proof':'Every factor of length <=2^t+1 occurs in the image under mu^t of the 25-letter prefix because that prefix contains every legal bigram. The modular scan certifies nonzero determinants for this whole finite image.','legal_bigrams':[''.join(map(str,p)) for p in sorted(pairs)],'pair_cover_prefix':prefix,'block_length':L,'required_prefix_length':25*L,'scan_result':a.result,'modulus':r['modulus'],'counterexample_found':False,'infinite_order_problem_solved':False}
 out=BASE/(Path(a.result).stem+'-coverage.json');out.write_text(json.dumps(cert,indent=2));print(out.read_text())
if __name__=='__main__':main()
