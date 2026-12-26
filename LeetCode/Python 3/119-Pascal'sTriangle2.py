class Solution:
    def getRow(self, rowIndex: int) -> list[int]:
        pascalRow=[]
        for i in range(1,rowIndex+2):
            temp=[]
            for j in range(i):
                if(j==0 or j==i-1):
                    temp.append(1)
                else:
                    temp.append(pascalRow[j-1]+pascalRow[j])
            pascalRow=temp
        return pascalRow