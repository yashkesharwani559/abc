import sys
from bisect import bisect_left

def sp(s,c=None,lim=50):
    s=s.strip()
    if not s: return []
    t=s.split()
    a=[]
    ok=True
    for w in t:
        if w.isdigit(): a.append(int(w))
        else: ok=False; break
    if ok and (c is None or len(a)==c): return a
    d="".join(ch for ch in s if ch.isdigit())
    if not d: return []
    if c is None:
        r=[]; i=0
        while i<len(d):
            if i+1<len(d) and int(d[i:i+2])<=lim: r.append(int(d[i:i+2])); i+=2
            else: r.append(int(d[i])); i+=1
        return r
    r=[]
    def dfs(i,k):
        if k==c and i==len(d): return True
        if k==c or i>=len(d): return False
        v=int(d[i]); 
        if 0<=v<=lim:
            r.append(v)
            if dfs(i+1,k+1): return True
            r.pop()
        if i+1<len(d):
            v=int(d[i:i+2])
            if 0<=v<=lim:
                r.append(v)
                if dfs(i+2,k+1): return True
                r.pop()
        return False
    dfs(0,0)
    return r

def rd1(L,i):
    while i<len(L) and L[i].strip()=="":
        i+=1
    if i>=len(L): return None,i
    return L[i].rstrip("\n"),i+1

def seg(x1,y1,x2,y2):
    dx,dy=x2-x1,y2-y1
    if abs(dx)!=abs(dy) or dx==0: return None,[]
    sx=1 if dx>0 else -1
    sy=1 if dy>0 else -1
    n=abs(dx)
    P=[(x1+sx*t,y1+sy*t) for t in range(n+1)]
    return sx*sy,P

def build(S):
    p=set(); m=set()
    for x1,y1,x2,y2 in S:
        s,P=seg(x1,y1,x2,y2)
        if s is None: continue
        if s==1:
            for q in P: p.add(q)
        else:
            for q in P: m.add(q)
    cx={}
    for x,y in p|m:
        cx.setdefault(x,[]).append(y)
    for x in cx: cx[x].sort()
    cy={}
    for x,y in p|m:
        cy.setdefault(y,[]).append(x)
    for y in cy: cy[y].sort()
    return p,m,cx,cy

def simY(S,st):
    p,m,cx,cy=build(S)
    def os(x,y):
        a=(x,y) in p; b=(x,y) in m
        if a and not b: return 1
        if b and not a: return -1
        if a and b:
            if (x+1,y-1) in p and (x-1,y-1) not in m: return 1
            if (x-1,y-1) in m and (x+1,y-1) not in p: return -1
            if (x+1,y-1) in p: return 1
            if (x-1,y-1) in m: return -1
            return 1
        return 0
    def drop(x,y):
        a=cx.get(x,[])
        if not a: return 0
        i=bisect_left(a,y)
        if i==0: return 0
        return a[i-1]
    x,y,e=st
    u=0
    while True:
        s=os(x,y)
        if s==1:
            nx,ny=x+1,y-1
            if (nx,ny) in p and e>0:
                x,y,e=nx,ny,e-1
                if y==0: break
                continue
            c=x*y
            if e>=c and c>0: e-=c; u+=1; continue
            break
        elif s==-1:
            nx,ny=x-1,y-1
            if (nx,ny) in m and e>0:
                x,y,e=nx,ny,e-1
                if y==0: break
                continue
            c=x*y
            if e>=c and c>0: e-=c; u+=1; continue
            break
        else:
            ny=drop(x,y)
            if ny==0: y=0; break
            y=ny
    return x,y,u

def simX(S,st):
    p,m,cx,cy=build(S)
    def os(x,y):
        a=(x,y) in p; b=(x,y) in m
        if a and not b: return 1
        if b and not a: return -1
        if a and b:
            if (x-1,y-1) in p and (x-1,y+1) not in m: return 1
            if (x-1,y+1) in m and (x-1,y-1) not in p: return -1
            if (x-1,y-1) in p: return 1
            if (x-1,y+1) in m: return -1
            return 1
        return 0
    def drop(x,y):
        a=cy.get(y,[])
        if not a: return 0
        i=bisect_left(a,x)
        if i==0: return 0
        return a[i-1]
    x,y,e=st
    u=0
    while True:
        s=os(x,y)
        if s==1:
            nx,ny=x-1,y-1
            if (nx,ny) in p and e>0:
                x,y,e=nx,ny,e-1
                if x==0: break
                continue
            c=x*y
            if e>=c and c>0: e-=c; u+=1; continue
            break
        elif s==-1:
            nx,ny=x-1,y+1
            if (nx,ny) in m and e>0:
                x,y,e=nx,ny,e-1
                if x==0: break
                continue
            c=x*y
            if e>=c and c>0: e-=c; u+=1; continue
            break
        else:
            nx=drop(x,y)
            if nx==0: x=0; break
            x=nx
    return x,y,u

def main():
    L=sys.stdin.read().splitlines()
    i=0
    while i<len(L) and L[i].strip()=="": i+=1
    if i>=len(L): print(0,0); return
    n=sp(L[i],1,50)[0]; i+=1
    S=[]
    for _ in range(n):
        while i<len(L) and L[i].strip()=="": i+=1
        if i>=len(L): break
        x=sp(L[i],4,50); i+=1
        if len(x)==4: S.append(tuple(x))
    while i<len(L) and L[i].strip()=="": i+=1
    if i>=len(L): print(0,0); return
    s=sp(L[i],3,50)
    if len(s)!=3: print(0,0); return
    yx=simY(S,tuple(s))
    xx=simX(S,tuple(s))
    gy=yx[1]==0
    gx=xx[0]==0
    if gy and not gx:
        print(yx[0],yx[1]); return
    if gx and not gy:
        print(xx[0],xx[1]); return
    if yx[2]<xx[2]:
        print(yx[0],yx[1]); return
    if xx[2]<yx[2]:
        print(xx[0],xx[1]); return
    print(yx[0],yx[1])

if __name__=="__main__":
    main()