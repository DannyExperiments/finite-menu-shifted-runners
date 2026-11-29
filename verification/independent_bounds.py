"""Exact rectangle audit of both restricted 71-runner exclusions."""
from fractions import Fraction
from itertools import combinations
from math import prod
import argparse,json
from pathlib import Path


def check(ok,why):
    if not ok:
        raise ValueError(why)


def menu(primes):
    values={1}
    for prime in primes:
        powers = [1]
        while powers[-1]*prime <= 145:
            powers.append(prime*powers[-1])
        values={x*y for x in values for y in powers if x*y<=145}
    editable = {n for n in values if n%4==0}
    fixed = sorted(set(range(2,145,2))-editable)
    options = sorted(editable | {n for n in values if n%2})
    phases = [(q*73+2*b)%292 for q in range(4) for b in range(-4,5)]
    check(len(set(phases))==36,'phase collision')
    return fixed,options,phases


def audit(filename,primes):
    data=json.loads(filename.read_text())
    check(data['N']==72 and data['primes']==primes,'family mismatch')
    fixed,groups,phases=menu(primes)
    points=data['points']; budget=71-len(fixed); D=data['denominator']
    check(type(D)==int and D>0,'bad denominator')
    slots=[(v,s) for v in groups for s in phases]
    hits=[]; boundaries=[0,0]; tighter_differences=0
    times=set()
    for a,b in points:
        check(type(a)==int and type(b)==int and 0<=a<b,'bad time')
        t=Fraction(a,b)
        check(t not in times,'duplicate witness')
        times.add(t)
        modulus=292*b
        def dist(v,s):
            residue=(292*v*a+s*b)%modulus
            return min(residue,modulus-residue)
        f=[72*dist(v,0) for v in fixed]
        check(min(f)>=modulus,'fixed hit')
        boundaries[0]+=int(min(f)==modulus)
        row=[]
        for j,(v,s) in enumerate(slots):
            r=dist(v,s)
            strict=72*r<modulus
            if strict: row.append(j)
            boundaries[1] += int(72*r==modulus)
            tighter_differences += int(strict != (9217*r <= 128*modulus))
        hits.append(row)
    allsets = [frozenset([-1]+list(range(36*i,36*(i+1)))) for i in range(len(groups))]
    boxes=[]; duals=[]; shortfalls=[]
    for path,weights in data['leaves']:
        box=allsets.copy()
        for i,subset in path:
            check(type(i)==int and 0<=i<len(box),'bad speed restriction')
            s=frozenset(subset)
            check(len(s)==len(subset) and 0<len(s)<len(box[i]) and s<=box[i],'bad branch')
            box[i]=s
        W=0;loads=[0]*len(slots)
        for i,v in weights:
            check(type(i)==int and 0<=i<len(hits) and type(v)==int and v>=0,'bad weight')
            W+=v
            for j in hits[i]:loads[j]+=v
        forced=[]
        optional=[]
        dual=W
        for group in box:
            m=max((loads[j] for j in group if j!=-1),default=0)
            dual += min(0,D-m) if -1 in group else D-m
            if -1 in group: optional.append(m)
            else: forced.append(m)
        if len(forced)<=budget:
            max_total=sum(forced)+sum(sorted(optional,reverse=True)[:budget-len(forced)])
            check(max_total<W,'weighted union could cover entire mass')
            shortfalls.append(W-max_total)
        check(dual>D*budget,'dual insufficient')
        duals.append(dual)
        boxes.append(box)
    for first,second in combinations(boxes,2):
        check(any(x.isdisjoint(y) for x,y in zip(first,second)),'overlapping boxes')
    full=37**len(groups)
    check(sum(prod(map(len,box)) for box in boxes)==full,'partition incomplete')
    print(json.dumps(dict(primes=primes,mandatory=len(fixed),groups=len(groups),witnesses=len(points),
          boxes=len(boxes),lower=str(Fraction(min(duals),D)),smallest_weight_gap=str(Fraction(min(shortfalls),D)),
          mandatory_boundary_witnesses=boundaries[0],optional_boundary_hits=boundaries[1],slack_radius_incidence_differences=tighter_differences)))


if __name__=='__main__':
    cli=argparse.ArgumentParser()
    cli.add_argument('directory',type=Path)
    root=cli.parse_args().directory
    audit(root/'certificate.json',[2,3,5])
    audit(root/'seven-smooth.json',[2,3,5,7])
