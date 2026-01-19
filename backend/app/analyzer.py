def analyze_user(data):
    stats = data["data"]["matchedUser"]["submitStats"]["acSubmissionNum"]

    res = {"easy": 0, "medium": 0, "hard": 0}

    for x in stats:
        if x["difficulty"] == "Easy":
            res["easy"] = x["count"]

        elif x["difficulty"] == "Medium":
            res["medium"] = x["count"]
            
        elif x["difficulty"] == "Hard":
            res["hard"] = x["count"]

    return res
