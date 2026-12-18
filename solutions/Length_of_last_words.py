class Solution:
    def lengthofLastWord(self, s: str) -> int:
        words = s.split()  # Split the string into words, ignoring extra spaces
        return len(words[-1])  # Return the length of the last word
