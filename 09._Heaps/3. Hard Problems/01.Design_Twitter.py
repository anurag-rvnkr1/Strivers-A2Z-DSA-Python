# QUESTION:
# Design a simplified Twitter system supporting:
# 1. postTweet(userId, tweetId)
# 2. getNewsFeed(userId)
# 3. follow(followerId, followeeId)
# 4. unfollow(followerId, followeeId)
#
# News feed must return at most 10 most recent tweet IDs
# from the user and the users they follow.
#
# APPROACH:
# 1. Use a set to store each user's followees.
# 2. Every user automatically follows themselves.
# 3. Store tweets as (timestamp, tweetId).
# 4. Use a max-heap to retrieve the most recent tweets.
# 5. Merge the tweet streams from followed users using
#    a heap-based K-way merge.
#
# This implementation retains all tweets rather than limiting
# each user's history to 10, so older tweets can still be
# retrieved when a feed is requested.

import heapq
from collections import defaultdict

class Twitter:

    def __init__(self):
        self.time = 0

        self.following = defaultdict(set)
        self.tweets = defaultdict(list)

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.following[userId].add(userId)

        # Store timestamp and tweet ID.
        self.tweets[userId].append(
            (self.time, tweetId)
        )

        self.time += 1

    def getNewsFeed(self, userId: int) -> list[int]:
        self.following[userId].add(userId)

        max_heap = []

        # Insert the latest tweet from each followed user.
        for followee in self.following[userId]:

            user_tweets = self.tweets[followee]

            if user_tweets:
                index = len(user_tweets) - 1

                timestamp, tweet_id = user_tweets[index]

                heapq.heappush(
                    max_heap,
                    (-timestamp, tweet_id, followee, index)
                )

        result = []

        # Retrieve the 10 most recent tweets.
        while max_heap and len(result) < 10:
            _, tweet_id, followee, index = heapq.heappop(max_heap)

            result.append(tweet_id)

            # Add the preceding tweet from this user.
            previous_index = index - 1

            if previous_index >= 0:
                timestamp, previous_tweet_id = (
                    self.tweets[followee][previous_index]
                )

                heapq.heappush(
                    max_heap,
                    (
                        -timestamp,
                        previous_tweet_id,
                        followee,
                        previous_index
                    )
                )

        return result

    def follow(self, followerId: int, followeeId: int) -> None:
        self.following[followerId].add(followerId)
        self.following[followerId].add(followeeId)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        if followerId == followeeId:
            return

        self.following[followerId].discard(followeeId)

# CODE:
# twitter = Twitter()
#
# twitter.postTweet(1, 5)
# print(twitter.getNewsFeed(1))  # [5]
#
# twitter.follow(1, 2)
# twitter.postTweet(2, 6)
# print(twitter.getNewsFeed(1))  # [6, 5]
#
# twitter.unfollow(1, 2)
# print(twitter.getNewsFeed(1))  # [5]

# TIME COMPLEXITY:
# postTweet() = O(1) amortized
# follow()    = O(1) average
# unfollow()  = O(1) average
# getNewsFeed() = O(F + 10 log F)
# F = number of followed users.
#
# SPACE COMPLEXITY = O(U + T)
# U = users, T = total tweets stored.
