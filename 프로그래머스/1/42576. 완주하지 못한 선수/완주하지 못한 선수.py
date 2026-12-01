def solution(participant, completion):
    pdict={}
    cdict={}
    
    for p in participant:
        pdict[p]=pdict.get(p,0)+1
    for p in completion:
        pdict[p]=pdict.get(p)-1
        if pdict[p]==0:
            del pdict[p]
            
    return list(pdict.keys())[0]