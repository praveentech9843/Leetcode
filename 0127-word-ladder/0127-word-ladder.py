from collections import deque
class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: list[str]) -> int:
        words=set(wordList)
        if endWord not in words:
            return 0
        q=deque([(beginWord,1)])
        words.discard(beginWord)
        while q:
            word,step=q.popleft()
            if word==endWord:
                return step
            for i in range(len(word)):
                for ch in "abcdefghijklmnopqrstuvwxyz":
                    newword=word[:i]+ch+word[i+1:]
                    if newword in words:
                        q.append((newword,step+1))
                        words.remove(newword)   
        return 0