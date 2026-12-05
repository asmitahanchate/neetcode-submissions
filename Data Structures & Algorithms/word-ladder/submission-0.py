import string
class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        # BFA approach because shorted path
        q = deque()
        # Put word,level in the q
        q.append((beginWord,1))
        wordList = set(wordList) # for O(1) lookup

        while q:
            word,level = q.popleft()
            for i in range(len(word)):
                # Gives a to z 
                for ch in string.ascii_lowercase:
                    # Skip the same char
                    if ch == word[i]:
                        continue
                    new_word = word[:i] + ch + word[i+1:]
                    if new_word in wordList:
                        if new_word == endWord:
                            return level + 1
                        q.append((new_word,level+1))
                        wordList.remove(new_word)
        return 0

