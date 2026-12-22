class Solution(object):
    def maximumWealth(self, accounts):
        rich=[]
        for i in range(len(accounts)):
            rev=0
            for j in range(len(accounts[i])):
                rev=rev + accounts[i][j]
            rich.append(rev)
        return max(rich)
        