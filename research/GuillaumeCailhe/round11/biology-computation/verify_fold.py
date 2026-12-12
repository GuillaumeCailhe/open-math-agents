"""Exact standard-library verifier for square-lattice HP fold certificates."""
import argparse,hashlib,json,operator
from pathlib import Path
BASE=Path(__file__).resolve().parent
DIR={'R':(1,0),'U':(0,1),'L':(-1,0),'D':(0,-1)}

def coordinates(moves):
 out=[(0,0)]
 for ch in moves:
  if ch not in DIR:raise ValueError('Unknown move '+repr(ch))
  dx,dy=DIR[ch];x,y=out[-1];out.append((x+dx,y+dy))
 return out

def relative_coordinates(fold):
 assert fold[:2]=='gg'
 out=[(0,0),(1,0)];dx,dy=1,0
 for ch in fold[2:]:
  if ch=='l':dx,dy=-dy,dx
  elif ch=='r':dx,dy=dy,-dx
  elif ch!='s':raise ValueError('Unknown relative step')
  x,y=out[-1];out.append((x+dx,y+dy))
 return out

def verify(seq,coords):
 assert all(len(p)==2 for p in coords),'coordinate dimension'
 coords=[tuple(map(operator.index,p)) for p in coords]
 assert len(coords)==len(seq),'length'
 assert len(set(coords))==len(coords),'self-intersection'
 assert all(abs(a[0]-b[0])+abs(a[1]-b[1])==1 for a,b in zip(coords,coords[1:])),'nonunit bond'
 contacts=[(i,j) for i in range(len(seq)) if seq[i]=='H' for j in range(i+2,len(seq)) if seq[j]=='H'
           and abs(coords[i][0]-coords[j][0])+abs(coords[i][1]-coords[j][1])==1]
 moves=''.join(next(ch for ch,d in DIR.items() if d==(b[0]-a[0],b[1]-a[1])) for a,b in zip(coords,coords[1:]))
 assert coordinates(moves)==[(x-coords[0][0],y-coords[0][1]) for x,y in coords]
 return {'length':len(seq),'sequence_sha256':hashlib.sha256(seq.encode()).hexdigest(),
         'contacts':len(contacts),'energy':-len(contacts),'contact_pairs_zero_based':contacts,'moves':moves}

def main():
 parser=argparse.ArgumentParser();parser.add_argument('certificate',nargs='?');args=parser.parse_args()
 targets=json.loads((BASE/'targets.json').read_text(encoding='utf-8'))
 if not args.certificate:
  f=targets['S64-fixture'];r=verify(f['sequence'],relative_coordinates(f['relative_fold']))
  assert r['contacts']==42
  print(json.dumps({'status':'PASS','external_fixture_contacts':42,'length':r['length']}));return
 data=json.loads(Path(args.certificate).read_text(encoding='utf-8'))
 seq=targets[data['target']]['sequence'];coords=data.get('coordinates')
 if coords is None:coords=coordinates(data['moves'])
 result=verify(seq,coords);assert result['contacts']==data['contacts'],'claimed score mismatch'
 target=targets[data['target']];result.update({'target':data['target'],'valid':True,
 'beats_target':result['contacts']>=target['target_contacts'],
 'matches_published':result['contacts']==target['published_contacts']})
 print(json.dumps(result))

if __name__=='__main__':main()
