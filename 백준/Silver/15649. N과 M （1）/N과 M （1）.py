def dfs(idx,n,m,visited):
    if idx==m:
        print(*ans)
        return
    for i in range(1,n+1):
        if visited[i]==False:
            ans[idx]=i
            visited[i]=True
            dfs(idx+1,n,m,visited)
            visited[i]=False

N, M = map(int, input().split()) 
ans=[0] * M
visited = [False]*(N+1)

dfs(0,N,M,visited)