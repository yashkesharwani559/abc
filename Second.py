import sys

def pn(s):
    t=s.strip().split()
    if len(t)==2 and all(u.isdigit() for u in t): return int(t[0]),int(t[1])
    d="".join(ch for ch in s if ch.isdigit())
    for k in range(1,len(d)):
        a,b=d[:k],d[k:]
        if a and b:
            n,m=int(a),int(b)
            if 4<=n<=20 and 4<=m<=20: return n,m
    v=int(d) if d.isdigit() else 0
    if 4<=v<=20: return v,v
    return 0,0

def rg(n,m,a,p):
    g=[]
    for _ in range(n):
        while p<len(a) and a[p].strip()=="":
            p+=1
        if p>=len(a): break
        r=a[p].strip().replace(" ",""); p+=1
        r="".join(ch for ch in r if ch in ".CR")
        if len(r)<m: r+="."*(m-len(r))
        else: r=r[:m]
        g.append(list(r))
    while len(g)<n: g.append(list("."*m))
    return g,p

def main():
    a=[l.rstrip("\n") for l in sys.stdin]
    p=0
    while p<len(a) and a[p].strip()=="":
        p+=1
    if p>=len(a): print(0); return
    n,m=pn(a[p]); p+=1
    if not (4<=n<=20 and 4<=m<=20): print(0); return
    g,p=rg(n,m,a,p)

    vc=[]
    for j in range(m):
        col=[g[i][j] for i in range(n)]
        if all(c in "RC" for c in col) and "R" in col: vc.append(j)

    hr=[]
    for i in range(n):
        row=g[i]
        if all(c in "RC" for c in row) and "R" in row: hr.append(i)

    ans=0
    for j in vc:
        c=r=0
        for i in range(n):
            if j-1>=0 and j+1<m and g[i][j-1]=="C" and g[i][j+1]=="C":
                if g[i][j]=="C": c+=1
                elif g[i][j]=="R": r+=1
        ans+=min(c,r)

    for i in hr:
        c=r=0
        for j in range(m):
            if i-1>=0 and i+1<n and g[i-1][j]=="C" and g[i+1][j]=="C":
                if g[i][j]=="C": c+=1
                elif g[i][j]=="R": r+=1
        ans+=min(c,r)

    print(ans)

if __name__=="__main__":
    main()