def solution(topping):
    answer = 0
    N=len(topping)
    
    Ldict={}
    Rdict={}
    for i in range(N):
        Rdict[topping[i]]=Rdict.get(topping[i],0)+1
    
    for i in range(N):
        if len(Ldict.keys())==len(Rdict.keys()):
            answer+=1
        Ldict[topping[i]]=Ldict.get(topping[i],0)+1
        Rdict[topping[i]]=Rdict.get(topping[i])-1
        if Rdict[topping[i]]==0:
            del Rdict[topping[i]]
        # print("현재 i",i)
        # print("현재 L",Ldict)
        # print("현재 R",Rdict)
    return answer