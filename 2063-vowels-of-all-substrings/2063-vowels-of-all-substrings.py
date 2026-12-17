class Solution:
    def countVowels(self, word: str) -> int:
        arr=list(word)
        ans=0
        for i in range(len(arr)):
            if arr[i] in "aeiou":
                ans+=(i+1)*(len(arr)-i)
        return ans        