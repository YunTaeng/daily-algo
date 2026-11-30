def solution(k, tangerine):
    answer = 0
    d = {}
    for t in tangerine:
        d[t]=d.get(t,0)+1
    
    a = sorted(d.values(), reverse=True)
    
    num=0
    for i in range(len(a)):
        num+=a[i]
        if num>=k:
            return i+1