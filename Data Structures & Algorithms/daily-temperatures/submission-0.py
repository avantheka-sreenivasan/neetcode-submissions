class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        stack=[]
        answer = [0]*len(temperatures)

        for i in range(len(temperatures)):
            while stack and temperatures[i] > stack[-1][1]:
                prev_i, prev_twmp = stack.pop()
                answer[prev_i] = i - prev_i
            
            stack.append((i, temperatures[i]))

        return answer
        