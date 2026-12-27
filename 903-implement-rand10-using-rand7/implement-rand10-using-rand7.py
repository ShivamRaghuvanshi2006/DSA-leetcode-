class Solution:
    def rand10(self):
        while True:
            v=(rand7()-1)*7+(rand7()-1)
            if v<40: return v%10+1