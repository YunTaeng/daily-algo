from collections import deque
def solution(board):
    n=len(board)
    m=len(board[0])
    cnt=0
    
    for i in range(n):
        for j in range(m):
            if board[i][j]=='R':
                x,y=i,j
    return bfs(x,y,n,m,board)


def bfs(x,y,n,m,board):
    #1.선언
    dx=[0,0,1,-1]
    dy=[1,-1,0,0]
    visited=[[False]*m for _ in range(n)]
    
    q=deque()
    
    visited[x][y]=True
    q.append((x,y,0))
    
    #2.bfs시작
    while(q):
        cx,cy,cdist = q.popleft()
        if board[cx][cy]=='G':
            return cdist
        for i in range(4):
            nx,ny=cx,cy
            while 0<=nx+dx[i]<n and 0<=ny+dy[i]<m and board[nx+dx[i]][ny+dy[i]]!='D':
                nx+=dx[i]
                ny+=dy[i]
            if visited[nx][ny]==False:
                visited[nx][ny]=True
                q.append((nx,ny,cdist+1))
    
    return -1
    