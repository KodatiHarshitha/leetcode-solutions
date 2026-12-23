class Solution(object):
    def numberOfSteps(self, num):
        d=[]
        while num>0:
            if num%2==0:
                num=num//2
            else:
                num=num-1
            d.append(num)

        return len(d)



        

        

        