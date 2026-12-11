import sys, os
def solve():
    i=os.listdir('/input')[0]
    d=list(map(int,open('/input/'+i,'rb').read().split()))
    if len(d)<2: return
    n,m=d[0],d[1]; edges=[]
    j=2
    for _ in range(m):
        if j+2>=len(d): break
        edges.append((d[j+2],d[j],d[j+1])); j+=3
    if n<=1:
        open('/output/'+i[:-3]+'.out','w').write('0\n'); return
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
    open('/output/'+i[:-3]+'.out','w').write(str(tot if used==n-1 else -1)+'\n')
if __name__=='__main__': solve()
