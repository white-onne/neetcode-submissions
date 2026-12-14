class Twitter:

    def __init__(self):
        self.feed_cnt = 0
        self.tweet = defaultdict(list) # (usr_idx: [(tweet_id, feed_cnt)])
        self.followQ = defaultdict(set) # (usr_idx: [id, id, ...])
    def postTweet(self, userId: int, tweetId: int) -> None:
        self.tweet[userId].append((tweetId, self.feed_cnt))
        self.feed_cnt +=1

    def getNewsFeed(self, userId: int) -> list[int]:
        lst = []
        tmp = []
        heapq_lst = []

        for feedID, cnt in self.tweet[userId]:
            heapq.heappush(heapq_lst, (cnt, feedID))
        for k in self.followQ[userId]:
            for feedID, cnt in self.tweet[k]:
                heapq.heappush(heapq_lst, (cnt, feedID))

        while len(heapq_lst)>10:
            heapq.heappop(heapq_lst)

        while len(heapq_lst):
            tmp.append(heapq.heappop(heapq_lst)[1])
        for i in range(len(tmp)-1, -1, -1):
            lst.append(tmp[i])

        return lst

    def follow(self, followerId: int, followeeId: int) -> None:
        if followerId == followeeId: return
        self.followQ[followerId].add(followeeId)
        
    def unfollow(self, followerId: int, followeeId: int) -> None:
        if followerId == followeeId: return
        self.followQ[followerId].discard(followeeId)
