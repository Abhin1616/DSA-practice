class Solution:
    def generate(self, numRows: int) -> list[list[int]]:
        pascalsTriangle=[]
        for i in range(1,numRows+1):
            temp=[]
            if pascalsTriangle:
                prev=pascalsTriangle[-1]
            else:
                prev=[]
            for j in range(i):
                if j==0 or j==i-1:
                    temp.append(1)
                else:
                    temp.append(prev[j-1]+prev[j])
            pascalsTriangle.append(temp)
        return pascalsTriangle