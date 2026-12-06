#!/usr/bin/env python3
"""Independent public-only observation analyzer. Stdlib, Python 3.9+.
This is additive; the repository's historical analyzer/grader stay untouched.
"""
import argparse
import hashlib
import json
import math
import re
import sys
from pathlib import Path

CAP = 200_000
CHECKPOINTS = (10_000, 100_000, 200_000)
LEGACY_PAIRS = [(33,45),(15,43),(16,51),(12,63),(21,58),(0,46),(14,39),(52,61),(27,55),(6,22),(21,32),(16,61),(6,38),(5,37),(26,62),(22,56),(37,61),(42,46),(22,32),(4,56),(42,55),(12,41),(8,27),(1,5),(43,61),(37,42),(7,29),(8,54),(3,24),(18,20),(25,58),(26,57)]
PROFILES = {
    'horner': ('ITPOK-POISSON-ETP-HORNER-V1', [30,30,12], [(0,1),(0,2),(1,2)], 90, str),
    'legacy': ('ITPOK-70X64-TAU-INT', [70]*64, LEGACY_PAIRS, 160, int),
}

def require(ok, message):
    if not ok: raise ValueError(message)

def unique_object(pairs):
    result = {}
    for k,v in pairs:
        require(k not in result, 'Duplicate field')
        result[k] = v
    return result

def parse_line(raw, q, tau_type):
    require(0 < len(raw) < 65536 and '\n' not in raw and '\r' not in raw, 'Expected one compact JSON object per line')
    o = json.loads(raw, object_pairs_hook=unique_object, parse_constant=lambda v: (_ for _ in ()).throw(ValueError('Invalid JSON constant')))
    def keys(v, k): return type(v) is dict and set(v) == set(k)
    require(keys(o,('challenge','response','validation')) and keys(o['challenge'],('nonce','tau','offsets')) and keys(o['response'],('witnesses',)) and keys(o['validation'],('bit','binds')), 'Unexpected or missing public field')
    c,r,v = o['challenge'],o['response'],o['validation']
    field_tokens = [x.group(1) for x in re.finditer(r'("(?:[^"\\]|\\.)*")\s*:',raw)]
    require(sorted(field_tokens)==sorted(json.dumps(x) for x in ('challenge','nonce','tau','offsets','response','witnesses','validation','bit','binds')), 'Duplicate or noncanonical field name')
    outside_strings = re.sub(r'"(?:[^"\\]|\\.)*"','""',raw)
    require(all(re.fullmatch(r'0|[1-9]\d*',x) for x in re.findall(r'-?\d+(?:\.\d+)?(?:[eE][+-]?\d+)?',outside_strings)), 'Only nonnegative decimal integer number tokens are admitted')
    tau = c['tau']
    require(type(tau) is tau_type, 'Timestamp JSON type does not match profile')
    if tau_type is str: require(re.fullmatch(r'[1-9][0-9]*',tau) is not None,'Invalid timestamp string')
    tau = int(tau)
    nonce=c['nonce']; require(0<tau<2**64 and type(nonce) is str and re.fullmatch(r'[0-9a-f]{16}',nonce) is not None and nonce==format(tau,'016x') and raw.count(nonce)==1,'Invalid timestamp, nonce correspondence or nonce occurrence')
    def values(a): return type(a) is list and len(a)==len(q) and all(type(x) is int and 0<=x<m for x,m in zip(a,q))
    require(values(c['offsets']) and values(r['witnesses']), 'Residue width or modulus violation')
    require(type(v['bit']) is int and v['bit']==1 and v['binds']=='challenge.nonce','Expected reported positive nonce-bound validation')
    return nonce,tau,c['offsets'],r['witnesses']

class Corr:
    def __init__(self): self.n=self.x=self.y=self.xy=self.xx=self.yy=0
    def add(self,x,y):
        self.n+=1;self.x+=x;self.y+=y;self.xy+=x*y;self.xx+=x*x;self.yy+=y*y
    def value(self):
        n,x,y,xy,xx,yy=self.n,self.x,self.y,self.xy,self.xx,self.yy
        dx=n*xx-x*x;dy=n*yy-y*y
        return max(-1.,min(1.,(n*xy-x*y)/math.sqrt(dx*dy))) if n>1 and dx>0 and dy>0 else None

def entropy(h):
    n=sum(h)
    return -sum(x/n*math.log2(x/n) for x in h if x) if n else None

def chisq(h):
    n=sum(h); e=n/len(h)
    return sum((x-e)**2/e for x in h) if e else None

def maxabs(values): return max((abs(x) for x in values if x is not None),default=None)

def analyze(path, profile='horner'):
    path=Path(path)
    require('grader' not in path.parts and path.name!='enrollment.json' and 'grader' not in path.resolve().parts and path.resolve().name!='enrollment.json','Refusing withheld-field path')
    name,q,pairs,threshold,tau_type=PROFILES[profile]; W=len(q)
    h=[[0]*m for m in q];ch=[[0]*m for m in q];lag=[Corr() for _ in q];pair=[Corr() for _ in pairs]
    seen=set(); N=0;prev=None;first=last=None;consecutive=True;modal=None;matches=whole=0;digest=hashlib.sha256()
    with path.open('rb') as f:
        for line_no,b in enumerate(f,1):
            digest.update(b)
            try:
                require(N<CAP,'Observation cap reached')
                raw=b.decode('utf-8').removesuffix('\n').removesuffix('\r')
                nonce,tau,c,w=parse_line(raw,q,tau_type);require(nonce not in seen,'Duplicate nonce')
            except (ValueError,UnicodeError) as e: raise ValueError(f'Line {line_no}: {e}') from e
            seen.add(nonce);first=tau if first is None else first
            if last is not None and tau!=last+1:consecutive=False
            last=tau
            for j,z in enumerate(w):
                h[j][z]+=1;ch[j][c[j]]+=1
                if prev is not None:lag[j].add(prev[j],z)
            for k,(a,b) in enumerate(pairs):pair[k].add(w[a],w[b])
            if modal is not None:
                hits=sum(a==b for a,b in zip(w,modal));matches+=hits;whole+=int(hits==W)
            N+=1;prev=w
            if N==1000:modal=[a.index(max(a)) for a in h]
    require(N>0,'Empty transcript')
    chi=[chisq(x) for x in h];hs=[entropy(x) for x in h];lr=[x.value() for x in lag];pr=[x.value() for x in pair];lm=maxabs(lr);pm=maxabs(pr);band=8/math.sqrt(N);maxH=sum(math.log2(x) for x in q); H=sum(hs);gate=N in CHECKPOINTS;defined=all(x is not None for x in lr+pr);inside=(defined and max(chi)<=threshold and lm<=band and pm<=band) if gate else None;test=max(0,N-1000)
    return {'profile':name,'N':N,'width':W,'moduli':q,'unique':len(seen),'validationOnes':N,'first':str(first),'last':str(last),'consecutive':consecutive,'hist':h,'chist':ch,'chis':chi,'hs':hs,'maxChi':max(chi),'meanChi':sum(chi)/W,'maxH':maxH,'H':H,'D0':max(0,maxH-H),'lags':lr,'pairs':[{'a':a,'b':b,'r':r} for (a,b),r in zip(pairs,pr)],'lagMax':lm,'pairMax':pm,'band':band,'chiBand':threshold,'scale':math.sqrt(max(q)/N),'gate':gate,'inside':inside,'defined':defined,'adequate':N>=5*max(q),'holdout':{'train':1000,'test':test,'rate':matches/(test*W) if test else None,'whole':whole if test else None,'expected':sum(1/x for x in q)/W,'expectedWhole':math.prod(1/x for x in q)},'sha256':digest.hexdigest(),'schema_ok':True,'root_leakage':'not identifiable from this unlabelled public stream'}

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('log',type=Path);p.add_argument('--profile',choices=PROFILES,default='horner');p.add_argument('--out',type=Path);args=p.parse_args()
    try:
        s=analyze(args.log,args.profile);text=json.dumps(s,indent=2,allow_nan=False)+'\n'
        if args.out:
            with args.out.open('x',encoding='utf-8') as f:f.write(text)
        else:print(text,end='')
    except (OSError,ValueError) as e:print('public analyzer:',e,file=sys.stderr);return 1
    return 0

if __name__=='__main__':sys.exit(main())
