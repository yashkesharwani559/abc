import sys, bisect
from collections import defaultdict, deque

def r1(a,p):
    while p<len(a) and a[p].strip()=="":
        p+=1
    if p>=len(a): return None,p
    return a[p].strip(),p+1

def rK(a,p,k):
    x=[]
    while p<len(a) and len(x)<k:
        s=a[p].rstrip('\n'); p+=1
        if s.strip()=="": continue
        x.append(s.strip())
    return x,p

def lis(b):
    t=[]
    for x in b:
        i=bisect.bisect_left(t,x)
        if i==len(t): t.append(x)
        else: t[i]=x
    return len(t)

def main():
    d=[l.rstrip('\n') for l in sys.stdin]
    p=0
    z,p=r1(d,p)
    if z is None:
        print(0); return
    try:
        n=int(z)
    except:
        ok=False
        for i,s in enumerate(d):
            s=s.strip()
            if s and s.isdigit():
                n=int(s); p=i+1; ok=True; break
        if not ok:
            print(0); return
    while p<len(d):
        t=d[p].strip(); p+=1
        if t!="" and t.lower()=="shuffled": break
    sh,p=rK(d,p,n)
    while p<len(d):
        t=d[p].strip(); p+=1
        if t!="" and t.lower()=="original": break
    orr,p=rK(d,p,n)
    if len(sh)<n:
        need=n-len(sh); ext=[]
        while p<len(d) and len(ext)<need:
            s=d[p].rstrip('\n'); p+=1
            if s.strip()=="": continue
            ext.append(s.strip())
        sh.extend(ext[:need])
    if len(orr)<n:
        need=n-len(orr); ext=[]
        while p<len(d) and len(ext)<need:
            s=d[p].rstrip('\n'); p+=1
            if s.strip()=="": continue
            ext.append(s.strip())
        orr.extend(ext[:need])
    sh=sh[:n]; orr=orr[:n]
    pos=defaultdict(deque)
    for i,s in enumerate(orr):
        pos[s].append(i)
    A=[]
    for s in sh:
        if s not in pos or not pos[s]:
            print(max(0,n-1)); return
        A.append(pos[s].popleft())
    st=[]; i=0
    while i<n:
        u=A[i]
        while i+1<n and A[i+1]==A[i]+1:
            i+=1
        st.append(u); i+=1
    k=len(st); L=lis(st)
    print(k-L)

if __name__=="__main__":
    main()