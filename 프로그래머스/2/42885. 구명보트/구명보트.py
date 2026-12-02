def solution(people, limit):
    answer = 0
    people.sort()
    left=0
    right=len(people)-1
    
    while left<=right:
        w=people[left]+people[right]
        if w<=limit:
            answer+=1
            left+=1
            right-=1
        else:
            answer+=1
            right-=1
    return answer