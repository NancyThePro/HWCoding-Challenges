
# Leetcode-3: Longest Substring Without Repeating Characters


class Solution(object):

    def lengthOfLongestSubstring(self, s):
        store = ""
        ans = 0
        for c in s:
            if c not in store:
                store += c
            else:
                index = store.index(c)
                store = store[index+1:len(store)+1]
                store += c

            if len(store) > ans:
                ans = len(store)
        return(ans)