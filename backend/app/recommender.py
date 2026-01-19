def recommend(stats):
    rec = []

    if stats["easy"]<50:
        rec.append("Focus on Easy problems")

    if stats["medium"]<stats["easy"]//2:
        rec.append("Start solving Medium problems")

    if stats["hard"] == 0 and stats["medium"]>40:
        rec.append("Try some Hard problems")

    if not rec:
        rec.append("Good progress, stay consistent")

    return rec
