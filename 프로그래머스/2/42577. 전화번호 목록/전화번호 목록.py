def solution(phone_book):
    s=set()
    for a in phone_book:
        s.add(a)
        
    for a in phone_book:
        for i in range(1,len(a)):
            x = a[:i]
            if x in s:
                return False
    return True