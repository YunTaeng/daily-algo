def solution(arr):
    st=[]
    ans=[]
    
    for i in arr:
        if not st or st[-1]!=i:
            st.append(i)

    return st