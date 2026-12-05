# QUESTION:
# Given accounts where each account contains a name
# followed by email addresses, merge accounts that share
# at least one email.
#
# Return each merged account with sorted unique emails.


from collections import defaultdict


# APPROACH:
# Use DSU to group account indices.
# Map each email to the first account that contains it.
# If another account contains the same email, union them.
# Finally, group emails by DSU component and sort them.


class DisjointSet:

    def __init__(self, n: int):
        self.parent = list(range(n))
        self.size = [1] * n

    def find(self, node: int) -> int:
        if self.parent[node] != node:
            self.parent[node] = self.find(self.parent[node])
        return self.parent[node]

    def union(self, u: int, v: int) -> None:
        ru, rv = self.find(u), self.find(v)

        if ru == rv:
            return

        if self.size[ru] < self.size[rv]:
            ru, rv = rv, ru

        self.parent[rv] = ru
        self.size[ru] += self.size[rv]


def accounts_merge(
    accounts: list[list[str]]
) -> list[list[str]]:

    n = len(accounts)
    dsu = DisjointSet(n)

    email_owner = {}

    for i, account in enumerate(accounts):
        for email in account[1:]:
            if email in email_owner:
                dsu.union(i, email_owner[email])
            else:
                email_owner[email] = i

    merged_emails = defaultdict(set)

    for i, account in enumerate(accounts):
        root = dsu.find(i)

        for email in account[1:]:
            merged_emails[root].add(email)

    answer = []

    for root, emails in merged_emails.items():
        name = accounts[root][0]
        answer.append([name] + sorted(emails))

    return answer


# CODE:
# accounts = [
#     ["John", "johnsmith@mail.com", "john_newyork@mail.com"],
#     ["John", "johnsmith@mail.com", "john00@mail.com"],
#     ["Mary", "mary@mail.com"],
#     ["John", "johnnybravo@mail.com"]
# ]
# print(accounts_merge(accounts))
#
# One valid result:
# [
#   ["John", "john00@mail.com", "john_newyork@mail.com",
#    "johnsmith@mail.com"],
#   ["John", "johnnybravo@mail.com"],
#   ["Mary", "mary@mail.com"]
# ]


# TIME COMPLEXITY:
# O(A * E * alpha(A) + E log E), where:
# A = number of accounts, E = total email occurrences.
# Sorting merged email groups contributes to the sorting term.

# SPACE COMPLEXITY:
# O(A + E), DSU, email mapping and merged groups.
