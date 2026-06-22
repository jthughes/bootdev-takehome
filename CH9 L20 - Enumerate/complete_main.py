def get_leaderboard_rank(usernames):
    if len(usernames) == 0:
        return None
    ranked_usernames = enumerate(usernames, 1)
    return list(ranked_usernames)
