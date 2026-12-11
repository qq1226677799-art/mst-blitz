import sys
def solve():
    d=list(map(int,sys.stdin.buffer.read().split()))
    if len(d)<2: return
    n,m=d[0],d[1]; edges=[]
    i=2
    for _ in range(m):
        if i+2>=len(d): break
        edges.append((d[i+2],d[i],d[i+1])); i+=3
    if n<=1:
        print(0); return
    edges.sort()
    par=list(range(n)); sz=[1]*n
    def find(x):
        while par[x]!=x:
            par[x]=par[par[x]]; x=par[x]
        return x
    tot=0; used=0
    for w,u,v in edges:
        if not (0<=u<n and 0<=v<n): continue
        ru,rv=find(u),find(v)
        if ru!=rv:
            if sz[ru]<sz[rv]: ru,rv=rv,ru
            par[rv]=ru; sz[ru]+=sz[rv]; tot+=w; used+=1
            if used==n-1: break
    print(tot if used==n-1 else -1)
if __name__=='__main__': solve()
