"""Check a finite-menu exclusion with Python integers, without a search engine or LP library.

Run with python3 verify.py certificate.json. No part of the original model is imported.
"""
import argparse
from collections import defaultdict
from fractions import Fraction
import json
from pathlib import Path

def domain(primes):
    def smooth(v):
        for p in primes:
            while v % p == 0:
                v //= p
        return v == 1

    base = list(range(2,145,2))
    variable = {v for v in base if smooth(v) and (v % 4 == 0 or v == 144)}
    fixed = sorted(set(base) - variable)
    extra = {v for v in range(1,146,2) if smooth(v)}
    options = []
    choices = []
    for v in sorted(variable | extra):
        group = {-1}
        for q in range(4):
            for b in range(-4,5):
                group.add(len(options))
                options.append((v,(q*73+2*b) % 292))  # gamma phases in units of 1/292
        choices.append(group)
    return fixed,options,choices

def check(cert,expected_primes):
    assert cert['N']==72 and cert['primes']==expected_primes
    fixed,opts,choices=domain(expected_primes)
    D=cert['denominator']
    assert type(D) is int and D>0
    hit_rows=[]
    for a,b in cert['points']:
        assert type(a) is int and type(b) is int and 0<=a<b
        def hits(v,h):
            m=292*b
            t=(292*v*a+h*b) % m
            return 72*min(t,m-t)<m
        assert not any(hits(v,0) for v in fixed)
        hit_rows.append([j for j,(v,h) in enumerate(opts) if hits(v,h)])
    # An internal node splits exactly one speed's domain; all children must partition it.
    trie={};lowest=None;nl=0
    for path,weights in cert['leaves']:
        here=trie;dom=choices.copy()
        for i,sub in path:
            assert type(i) is int and 0<=i<len(dom)
            key=(i,tuple(sub))
            assert len(set(sub))==len(sub) and 0<len(sub)<len(dom[i]) and set(sub)<=dom[i]
            dom[i]=set(sub);here=here.setdefault(key,{})
        assert not here
        here['leaf']=True
        # Sum weighted coverage inequalities. Pay the best reduced cost of a legal selection
        # at every speed. Absence, when allowed, has cost zero.
        r=[D]*len(opts);total=0
        for i,weight in weights:
            assert type(i) is int and 0<=i<len(hit_rows) and type(weight) is int and weight>=0
            total+=weight
            for j in hit_rows[i]:r[j]-=weight
        total+=sum(min(0 if j==-1 else r[j] for j in group) for group in dom)
        assert total>(71-len(fixed))*D
        lowest=total if lowest is None else min(total,lowest);nl+=1
    def visit(tree,dom):
        assert tree
        if 'leaf' in tree:
            assert len(tree)==1
            return 1
        ids={i for i,_ in tree}
        assert len(ids)==1
        i=ids.pop();seen=set();nodes=1
        for (_,sub),child in tree.items():
            parts=set(sub)
            assert seen.isdisjoint(parts);seen.update(parts)
            nextdom=dom.copy();nextdom[i]=parts;nodes+=visit(child,nextdom)
        assert seen==dom[i]
        return nodes
    nodes=visit(trie,choices)
    print(f'PASS | n=71, primes={expected_primes}, fixed={len(fixed)}, options={len(opts)}, '
          f'tree nodes={nodes}, leaves={nl}, rational times={len(hit_rows)}, '
          f'weakest optional-runner lower bound={Fraction(lowest,D)}, '
          f'optional budget={71-len(fixed)}')
if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('certificate',type=Path);ap.add_argument('--primes',default='235',choices=['235','2357']);args=ap.parse_args()
    check(json.loads(args.certificate.read_text()),list(map(int,args.primes)))
