class Solution:
    def romanToInt(self, s: str) -> int:
        val = {'I': 1, 'V': 5, 'X':10, 'L': 50, 'C': 100, 'D': 500, 'M': 1000}
        
        res = 0

        for i in range(len(s) - 1):
            if val[s[i + 1]] > val[s[i]]:
                res -= val[s[i]]
                print(i,val[s[i]], res)
            else: 
                res += val[s[i]]
                print(i, val[s[i]], res)
        
        return res + val[s[len(s) - 1]]

        