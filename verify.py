"""Exact transfer and simple-graph checks for every permutation seam on C4."""
from functools import lru_cache
from itertools import permutations

ALL = tuple(permutations(range(4)))
FACTORS = dict(A=(1,-1), B=(1,1), C=(1,-4,1), D=(1,2,-1), E=(1,-2,-1))


def polynomial(factors):
    p = [1]
    for f in factors:
        q = FACTORS[f]
        s = [0]*(len(p)+len(q)-1)
        for i,x in enumerate(p):
            for j,y in enumerate(q):
                s[i+j] += x*y
        p = s
    return p


def multiply(a,b):
    return [[sum(x*y for x,y in zip(row,col)) for col in zip(*b)] for row in a]


def permute(mask,p):
    return sum(1 << p[j] for j in range(4) if mask >> j & 1)


def internal(mask):
    return 2 if mask==15 else int(mask in (0,3,6,12,9))


def build():
    t = [[0 if i&j else internal(15 ^ (i|j)) for j in range(16)] for i in range(16)]
    powers = [[[int(i==j) for j in range(16)] for i in range(16)]]
    for _ in range(10):
        powers.append(multiply(powers[-1],t))
    q = polynomial('ABCDE')
    for i in range(16):
        for j in range(16):
            assert sum(x*powers[8-k][i][j] for k,x in enumerate(q)) == 0
    return powers


def direct(n,p):
    """Simple graph, repeated edges merged and loops discarded."""
    nbr = [0]*(4*n)

    def add(i,j):
        if i!=j:
            nbr[i] |= 1<<j
            nbr[j] |= 1<<i

    for b in range(n):
        for j in range(4):
            add(4*b+j,4*b+(j+1)%4)
            add(4*b+j,4*(b+1)+j if b<n-1 else p[j])

    @lru_cache(None)
    def ways(left):
        if not left:
            return 1
        i = (left & -left).bit_length()-1
        rest = left ^ (1<<i)
        options = nbr[i]&rest
        s = 0
        while options:
            bit = options & -options
            s += ways(rest ^ bit)
            options ^= bit
        return s
    return ways((1 << (4*n))-1)


def numer(terms, q):
    return [sum(c*terms[n-i] for i,c in enumerate(q) if i<=n) for n in range(len(terms))]


def conjugates(p):
    out = set()
    for sign in (1,-1):
        for b in range(4):
            q = tuple((sign*i+b)%4 for i in range(4))
            out.add(tuple(q[p[q.index(i)]] for i in range(4)))
    return out


def divide(p,q):
    """Integer long division by a polynomial with leading coefficient +/-1."""
    mod = list(p)
    ans = [0]*max(0,len(p)-len(q)+1)
    for k in reversed(range(len(ans))):
        ans[k] = mod[k+len(q)-1]//q[-1]
        for i,x in enumerate(q):
            mod[i+k] -= ans[k]*x
    return ans,mod


def main():
    powers = build()
    reps = {}
    for p in ALL:
        terms = [sum(a[i][permute(i,p)] for i in range(16)) for a in powers]
        for n in range(3,8):
            assert direct(n,p) == terms[n]
        terms[:3] = [0,direct(1,p),direct(2,p)]
        res = numer(terms,polynomial('ABCDE'))
        kept = ''
        for f,q in FACTORS.items():
            quotient,rem = divide(res,q)
            if any(rem):
                kept += f
            else:
                res = quotient
        while res[-1] == 0:
            res.pop()
        orbit = conjugates(p)
        key = ''.join(str(j+1) for j in min(orbit))
        data = (len(orbit),kept,res[1:])
        assert reps.setdefault(key,data) == data
    assert reps == {
        '1234': (1,'ABCDE',[2,1,2,74,-414,-68,694,-146,-108,27]),
        '1243': (4,'ABCE',[2,-1,4,-43,-54,95,20,-11]),
        '1342': (8,'ABCE',[2,1,-8,-33,-14,45,8,-5]),
        '1432': (2,'BCDE',[2,8,-10,26,-216,-244,118,42,-14]),
        '2143': (2,'ACDE',[2,6,0,-172,234,-26,-36,8]),
        '2341': (2,'CDE',[2,6,14,-148,38,22,-6]),
        '2413': (4,'ABCE',[3,-2,-17,-18,29,4,-3]),
        '3412': (1,'BCDE',[3,15,-45,-61,-27,33,5,-3])
    }
    for key,data in reps.items():
        print(key,*data)


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("Run without -O")
    main()
