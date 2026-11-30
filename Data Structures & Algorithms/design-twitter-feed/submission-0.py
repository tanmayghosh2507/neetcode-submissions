class Twitter:

    def __init__(self):
        self.capacity = 10
        self.time = 0
        self.tweet_by_user = defaultdict(list) # user -> top 10 tweet []: heap
        self.followees = defaultdict(set) # user -> followee list []

    def postTweet(self, userId: int, tweetId: int) -> None:
        heap = self.tweet_by_user[userId]
        heap.append([self.time, tweetId])
        self.followees[userId].add(userId)
        if len(heap) >= self.capacity:
            heapq.heappop(heap)
        self.time -= 1

    def getNewsFeed(self, userId: int) -> List[int]:
        heap = []
        for followee in self.followees[userId]:
            for time, tweetId in self.tweet_by_user[followee]:
                heapq.heappush(heap, (time, tweetId))
                if len(heap) >= self.capacity:
                    heapq.heappop(heap)
        
        result = []
        while heap:
            result.append(heapq.heappop(heap)[1])
        return result

    def follow(self, followerId: int, followeeId: int) -> None:
        self.followees[followerId].add(followeeId)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        if followerId not in self.followees:
            return
        self.followees[followerId].remove(followeeId)

        
