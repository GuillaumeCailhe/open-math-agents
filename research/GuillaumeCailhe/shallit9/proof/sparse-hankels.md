# Sparse indicator Hankels: valid square/product identities

Let Z(j)=1[a_j=3] and W(j)=1[a_j=4]. Then W(2j)=0 and W(2j+1)=Z(j). Write D_U(k,n)=det H_U(k,n), with D_U(k,0)=1. Simultaneously reorder rows and columns by parity; its determinant sign cancels. The diagonal blocks vanish at even shifts, and the off-diagonal blocks vanish at odd shifts. Thus, over the integers,

    D_W(2k,2m)=(-1)^m D_Z(k,m)^2,
    D_W(2k,2m+1)=0,
    D_W(2k+1,2m)=D_Z(k,m)D_Z(k+1,m),
    D_W(2k+1,2m+1)=D_Z(k,m+1)D_Z(k+1,m).

For even shift and odd order, the reordered matrix is [[0,B],[B^T,0]], with B of size(m+1)×m and entries Z(k+i+j). A rank-one constant perturbation therefore has

    det(H_W(2k,2m+1)+tJ)
      =(-1)^m t det[1|B]^2
      =(-1)^m t D_(ΔZ)(k,m)^2,

where ΔZ(j)=Z(j+1)-Z(j). The first equality follows either from the rank-one determinant expansion and the maximal minors of B, or by factoring with the square matrix [1|B]. For the second, subtract the preceding row from each row, in descending order, and expand along the first column of ones.

At even order, with B=H_Z(k,m), the rank-one expansion is

    det(H_W(2k,2m)+tJ)
      =(-1)^m [D_Z(k,m)^2 + 2t D_Z(k,m) S_Z(k,m)],

where S_Z=1^T adj(B)1. The identity follows first when B is invertible by the block inverse of [[0,B],[B,0]], then holds for all B as a polynomial identity. These identities are structural building blocks; ΔZ has zeros and is not asserted zero-avoiding.

`sparse_hankel.py` verifies448 unperturbed identities by exact Bareiss elimination. An independent collaborating audit is examining the rank-one extensions and the coupled original sequence. No determinant formula for arbitrary noncommuting blocks is invoked here.
