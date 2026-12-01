def solution(arr):
    st=[]
    ans=[]
    
    for i in arr:
        if not st or st[-1]!=i:
            st.append(i)
        
    while st:
        ans.append(st.pop())

    return ans[::-1]