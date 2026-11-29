"""Independent Cartesian-box proof replay. Invoke with Python 3 without optimizations."""
from collections import Counter
from itertools import combinations
import json
from math import prod
from pathlib import Path

def powers(primes):
    smooth = {1}
    for p in primes:
        for a in list(smooth):
            while a*p <= 145:
                a *= p
                smooth.add(a)
    return smooth

def check(path, primes, expected_min):
    cert = json.loads(path.read_text())
    assert cert['primes']==primes and cert['N']==72
    smooth = powers(primes)
    movable = sorted(v for v in smooth if v%2 or v%4==0)
    fixed = sorted(set(range(2,145,2))-set(movable))
    # Store the exact list of options covering each witness time.
    shifts = [(73*q+2*b)%292 for q in range(4) for b in range(-4,5)]
    assert len(set(shifts))==36
    rows=[]
    for a,b in cert['points']:
        assert 0<=a<b
        assert all(72*abs((2*v*a+b)%(2*b)-b)>=2*b for v in fixed)
        hits=[]
        for g,v in enumerate(movable):
            for j,s in enumerate(shifts):
                den=292*b
                residue=(292*v*a+b*s)%den
                if 72*residue<den or 72*(den-residue)<den:
                    hits.append(36*g+j)
        rows.append(hits)
    all_options=(1<<37)-1
    boxes=[]
    lower=[]
    D=cert['denominator']
    assert D>0
    for restrictions,weights in cert['leaves']:
        box=[all_options]*len(movable)
        for group,restricted in restrictions:
            bits=0
            for j in restricted:
                assert j==-1 or j//36==group
                bits |= 1<<(36 if j==-1 else j%36)
            assert bits and bits & box[group] == bits
            box[group]=bits
        boxes.append(box)
        loads=Counter()
        W=0
        for idx,n in weights:
            assert n>=0 and 0<=idx<len(rows)
            W+=n
            for j in rows[idx]: loads[j]+=n
        benefit=0
        for group,mask in enumerate(box):
            gains=[loads[36*group+j]-D for j in range(36) if mask>>j & 1]
            if mask>>36 & 1:gains.append(0)
            benefit+=max(gains)
        lower.append(W-benefit)
    assert all(any(not a&b for a,b in zip(x,y)) for x,y in combinations(boxes,2))
    assert sum(prod(bin(m).count('1') for m in box) for box in boxes)==37**len(movable)
    assert min(lower)>(71-len(fixed))*D and min(lower)*expected_min[1]==expected_min[0]*D
    print(f'{path.name}: {len(boxes)} disjoint boxes cover 37^{len(movable)} assignments; '
          f'{len(rows)} witness times; minimum bound {expected_min[0]}/{expected_min[1]} > {71-len(fixed)}.')
if __name__=='__main__':
    base=Path(__file__).resolve().parents[1]/'certificates'
    check(base/'certificate.json',[2,3,5],(622859,32768))
    check(base/'seven-smooth.json',[2,3,5,7],(1573011,65536))
