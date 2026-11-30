def solution(numbers, target):
    return dfs(0,0,numbers,target)



def dfs(idx,k,numbers,target):
    if idx==len(numbers):
        if k==target:
            return 1
        else:
            return 0
    return dfs(idx+1,k+numbers[idx],numbers,target) + dfs(idx+1,k-numbers[idx],numbers,target)
    