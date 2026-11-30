def solution(prices):
    answer = [0] * len(prices)
    st = []
    for i in range(len(prices)):
        while st and prices[st[-1]] > prices[i]:
            tmp = st.pop()
            answer[tmp] = i - tmp
        st.append(i)

    while st:
        tmp = st.pop()
        answer[tmp] = i - tmp

    return answer
