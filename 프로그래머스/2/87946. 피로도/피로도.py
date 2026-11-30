import itertools

def solution(k, dungeons):
    answer = -1
    n=len(dungeons)
    nPr = itertools.permutations(dungeons,n)

    for dlist in list(nPr): #N팩토리얼만큼
        ck=k
        cnt=0
        for i in range(n):
            if ck>=dlist[i][0]:
                ck-=dlist[i][1]
                if ck>=0:
                    cnt+=1
            
        #다돌고 ck가 0 이상일 경우
        if cnt>answer:
            answer=cnt
            
        
    return answer