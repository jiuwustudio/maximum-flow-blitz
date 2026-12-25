import os, sys
sys.setrecursionlimit(1000000)
def solve(data):
    nums=list(map(int,data.split())); idx=1; out=[]
    for _ in range(nums[0]):
        n,m,s,d=nums[idx:idx+4]; idx+=4
        g=[[] for _ in range(n)]; to=[]; cap=[]; rev=[]
        for _ in range(m):
            u,v,c=nums[idx:idx+3]; idx+=3
            if c and u!=v:
                g[u].append(len(to)); to.append(v); cap.append(c); rev.append(len(to))
                g[v].append(len(to)); to.append(u); cap.append(0); rev.append(len(to)-1)
        flow=0; INF=1<<62
        while True:
            level=[-1]*n; level[s]=0; q=[s]
            for u in q:
                lu=level[u]+1
                for ei in g[u]:
                    v=to[ei]
                    if cap[ei] and level[v]<0:
                        level[v]=lu; q.append(v)
            if level[d]<0: break
            ptr=[0]*n
            def dfs(u,f):
                if u==d: return f
                gu=g[u]
                for i in range(ptr[u],len(gu)):
                    ptr[u]=i; ei=gu[i]; v=to[ei]
                    if cap[ei] and level[v]==level[u]+1:
                        ret=dfs(v, f if f<cap[ei] else cap[ei])
                        if ret:
                            cap[ei]-=ret; cap[rev[ei]]+=ret; return ret
                level[u]=-1
                return 0
            while True:
                p=dfs(s,INF)
                if not p: break
                flow+=p
        out.append(str(flow))
    return "\n".join(out)+"\n"

def main():
    if os.path.isdir("/input"):
        files=os.listdir("/input")
        if files:
            name=files[0]
            with open(os.path.join("/input",name),"rb") as fh: data=fh.read()
            os.makedirs("/output",exist_ok=True)
            base=name[:-3] if name.endswith(".in") else name
            with open(os.path.join("/output",base+".out"),"w") as fh: fh.write(solve(data))
            return
    sys.stdout.write(solve(sys.stdin.buffer.read()))
if __name__=="__main__":
    main()
