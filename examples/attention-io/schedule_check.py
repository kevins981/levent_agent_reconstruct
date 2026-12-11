#!/usr/bin/env python3
import math

class Checker:
    def __init__(self,n,s,d,p,M,cr=1,cw=1):
        self.n,self.s,self.d,self.p,self.M=n,s,d,p,M
        self.cr,self.cw=cr,cw
        self.mem=set(); self.hbm=set(); self.r=self.w=self.peak=0
        self.hbm.update(('q',i,k) for i in range(n) for k in range(d))
        self.hbm.update(('k',j,k) for j in range(s) for k in range(d))
        self.hbm.update(('v',j,t) for j in range(s) for t in range(p))
    def check(self):
        self.peak=max(self.peak,len(self.mem))
        assert len(self.mem)<=self.M, ('capacity',len(self.mem),self.M)
    def load(self,x):
        assert x in self.hbm and x not in self.mem, ('load',x)
        self.mem.add(x); self.r+=1; self.check()
    def drop(self,x):
        assert x in self.mem, ('drop',x)
        self.mem.remove(x)
    def deps(self,x):
        tag=x[0]
        if tag=='m': _,i,j,k=x; return [('q',i,k),('k',j,k)]
        if tag=='a':
            _,i,j,k=x
            return [('m',i,j,k)] if k==0 else [('a',i,j,k-1),('m',i,j,k)]
        if tag=='e': _,i,j=x; return [('a',i,j,self.d-1)]
        if tag=='D': _,i,j=x; return [('e',i,0)] if j==0 else [('D',i,j-1),('e',i,j)]
        if tag=='z': _,i,j,t=x; return [('e',i,j),('v',j,t)]
        if tag=='N': _,i,j,t=x; return [('z',i,0,t)] if j==0 else [('N',i,j-1,t),('z',i,j,t)]
        if tag=='o': _,i,t=x; return [('N',i,self.s-1,t),('D',i,self.s-1)]
        raise AssertionError(('unknown vertex',x))
    @staticmethod
    def canon(x):
        if x[0]=='a' and x[3]==0: return ('m',x[1],x[2],0)
        if x[0]=='D' and x[2]==0: return ('e',x[1],0)
        if x[0]=='N' and x[2]==0: return ('z',x[1],0,x[3])
        return x
    def op(self,x,overwrite=None):
        ds=[self.canon(y) for y in self.deps(x)]
        if overwrite is not None: overwrite=self.canon(overwrite)
        assert all(y in self.mem for y in ds), ('dependency',x,ds)
        assert x not in self.mem
        if overwrite is not None:
            assert overwrite in ds and overwrite in self.mem
            self.mem.remove(overwrite)
        self.mem.add(x); self.check()
    def store(self,x):
        assert x in self.mem and x[0] in ('o','e'), ('store',x)
        self.hbm.add(x); self.w+=1
    def done(self):
        assert all(('o',i,t) in self.hbm for i in range(self.n) for t in range(self.p))
        return self.r,self.w,self.peak,self.cr*self.r+self.cw*self.w

def run(n,s,d,p,M,cr=1,cw=1,b=None):
    # Initial reductions are aliases, not extra computation vertices.
    b=b or (M-d-1)//(d+p+2)
    assert b>=1
    c=Checker(n,s,d,p,M,cr,cw)
    for base in range(0,n,b):
        rows=range(base,min(base+b,n))
        for i in rows:
            for k in range(d): c.load(('q',i,k))
        for j in range(s):
            for k in range(d): c.load(('k',j,k))
            for i in rows:
                for k in range(d):
                    m=('m',i,j,k); a=('a',i,j,k)
                    c.op(m)
                    if k>0:
                        old=('a',i,j,k-1); c.op(a,old); c.drop(m)
                last=c.canon(('a',i,j,d-1)); c.op(('e',i,j),last)
            for k in range(d): c.drop(('k',j,k))
            for i in rows:
                if j>0:
                    old=('D',i,j-1); c.op(('D',i,j),old)
            for t in range(p):
                v=('v',j,t); c.load(v)
                for i in rows:
                    z=('z',i,j,t); c.op(z)
                    if j>0:
                        old=('N',i,j-1,t); c.op(('N',i,j,t),old); c.drop(z)
                c.drop(v)
            if j>0:
                for i in rows: c.drop(('e',i,j))
        for i in rows:
            for t in range(p):
                old=c.canon(('N',i,s-1,t)); o=('o',i,t)
                c.op(o,old); c.store(o); c.drop(o)
            c.drop(c.canon(('D',i,s-1)))
            for k in range(d): c.drop(('q',i,k))
    result=c.done()
    expected=(n*d+math.ceil(n/b)*s*(d+p),n*p)
    assert result[:2]==expected,(result,expected)
    return b,result

def materialized(n,s,d,p,M,cr=1,cw=1):
    bq=(M-d-2)//d
    ba=(M-2)//(p+2)
    assert bq>=1 and ba>=1
    c=Checker(n,s,d,p,M,cr,cw)
    for base in range(0,n,bq):
        rows=range(base,min(base+bq,n))
        for i in rows:
            for k in range(d): c.load(('q',i,k))
        for j in range(s):
            for k in range(d): c.load(('k',j,k))
            for i in rows:
                for k in range(d):
                    m=('m',i,j,k); c.op(m)
                    if k>0:
                        old=('a',i,j,k-1); c.op(('a',i,j,k),old); c.drop(m)
                last=c.canon(('a',i,j,d-1)); e=('e',i,j)
                c.op(e,last); c.store(e); c.drop(e)
            for k in range(d): c.drop(('k',j,k))
        for i in rows:
            for k in range(d): c.drop(('q',i,k))
    for base in range(0,n,ba):
        rows=range(base,min(base+ba,n))
        for j in range(s):
            for i in rows: c.load(('e',i,j))
            for i in rows:
                if j>0:
                    old=('D',i,j-1); c.op(('D',i,j),old)
            for t in range(p):
                v=('v',j,t); c.load(v)
                for i in rows:
                    z=('z',i,j,t); c.op(z)
                    if j>0:
                        old=('N',i,j-1,t); c.op(('N',i,j,t),old); c.drop(z)
                c.drop(v)
            if j>0:
                for i in rows: c.drop(('e',i,j))
        for i in rows:
            for t in range(p):
                old=c.canon(('N',i,s-1,t)); o=('o',i,t)
                c.op(o,old); c.store(o); c.drop(o)
            c.drop(c.canon(('D',i,s-1)))
    result=c.done()
    expected=(n*d+math.ceil(n/bq)*s*d+n*s+math.ceil(n/ba)*s*p,n*s+n*p)
    assert result[:2]==expected,(result,expected)
    return (bq,ba),result

if __name__=='__main__':
    cases=[(2,3,2,2,20),(64,128,16,16,128),(64,128,16,16,256),
           (65,13,7,11,80),(64,128,16,9,128),(256,512,16,16,128),(256,512,16,16,256)]
    for args in cases:
        for costs in [(1,1),(2,5)]: print(args,costs,run(*args,*costs))
    for args in cases:
        for costs in [(1,1),(2,5)]: print('materialized',args,costs,materialized(*args,*costs))
    for M in (117,118,119,120,151,152,153,154,254,255,256):
        print('boundary',M,run(7,4,16,16,M))
    for kind in ('capacity','dependency'):
        c=Checker(1,1,2,1,1 if kind=='capacity' else 8)
        try:
            if kind=='capacity': c.load(('q',0,0)); c.load(('q',0,1))
            else: c.op(('m',0,0,0))
        except AssertionError as e: print('REJECTED',kind,e)
        else: raise AssertionError('illegal trace accepted')
