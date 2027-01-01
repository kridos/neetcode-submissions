import heapq
from collections import defaultdict

class Twitter:

    def __init__(self):
        self.postHeap = []
        self.following = defaultdict(set)
        self.tweetCounter = 0

    def postTweet(self, userId: int, tweetId: int) -> None:
        heapq.heappush_max(self.postHeap, (self.tweetCounter, tweetId, userId))
        self.tweetCounter += 1

    def getNewsFeed(self, userId: int) -> List[int]:
        ret = []
        redoHeap = []

        while self.postHeap and len(ret) < 10:
            potentialTweet = heapq.heappop_max(self.postHeap)

            if potentialTweet[2] == userId or potentialTweet[2] in self.following[userId]:
                ret.append(potentialTweet[1])

            heapq.heappush_max(redoHeap, potentialTweet)

        for tweet in redoHeap:
            heapq.heappush_max(self.postHeap, tweet)
        return ret

    def follow(self, followerId: int, followeeId: int) -> None:
        self.following[followerId].add(followeeId)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        self.following[followerId].discard(followeeId)
