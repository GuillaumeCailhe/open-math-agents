"""Exact finite regression of the homogeneous-fiber claims, not a proof of the full conjecture."""
import itertools,json

n=3
edges=[(x,x^(1<<i),i) for x in range(1<<n) for i in range(n) if not x>>i&1]
index={frozenset((x,y)):p for p,(x,y,_) in enumerate(edges)}
faces={}
for i,j in itertools.combinations(range(n),2):
    faces[i,j]=[]
    for x in range(1<<n):
        if x>>i&1 or x>>j&1:continue
        vertices=(x,x^(1<<i),x^(1<<i)^(1<<j),x^(1<<j))
        faces[i,j].append([index[frozenset((vertices[k],vertices[(k+1)%4]))] for k in range(4)])
counts={'all_edge_patterns':0,'c4_free':0,'constant_pair_parity_c4_free':0,'odd_matrix_identities':0,'even_face_counts':0}
maximum=0
for mask in range(1<<len(edges)):
    counts['all_edge_patterns']+=1
    face_counts={pair:[sum(mask>>e&1 for e in face) for face in group] for pair,group in faces.items()}
    if any(4 in values for values in face_counts.values()):continue
    counts['c4_free']+=1
    if any(len({v%2 for v in values})!=1 for values in face_counts.values()):continue
    counts['constant_pair_parity_c4_free']+=1
    maximum=max(maximum,mask.bit_count())
    for values in face_counts.values():
        if values[0]%2==0:
            assert all(v in (0,2) for v in values)
            counts['even_face_counts']+=1
    if all(values[0]%2 for values in face_counts.values()):
        A=[[0]*(1<<n) for _ in range(1<<n)]
        for e,(x,y,_) in enumerate(edges):A[x][y]=A[y][x]=1 if mask>>e&1 else -1
        for x in range(1<<n):
            for y in range(1<<n):
                assert sum(A[x][z]*A[z][y] for z in range(1<<n))==(n if x==y else 0)
        signed_sum=2*mask.bit_count()-len(edges)
        assert signed_sum<=0 or signed_sum*signed_sum<=n*(1<<(2*n-2))
        counts['odd_matrix_identities']+=1
counts['largest_retained_edge_count_in_q3_class']=maximum
counts['status']='passed'
print(json.dumps(counts,indent=2))
