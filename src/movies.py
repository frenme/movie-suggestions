import numpy
import pandas


def load_ratings(path):
    return pandas.read_csv(path)


def popularity(frame):
    grouped = frame.groupby("movie")["rating"]
    means = grouped.mean()
    counts = grouped.count()
    score = means * numpy.log1p(counts)
    return score.sort_values(ascending=False)


def similar_movies(frame, title, limit):
    pivot = frame.pivot_table(index="user", columns="movie", values="rating")
    if title not in list(pivot.columns):
        return []
    filled = pivot.fillna(0.0)
    target = filled[title].values
    found = []
    for name in filled.columns:
        if name == title:
            continue
        other = filled[name].values
        denom = float(numpy.linalg.norm(target) * numpy.linalg.norm(other))
        if denom == 0.0:
            score = 0.0
        else:
            score = float(numpy.dot(target, other) / denom)
        found.append((name, score))
    found.sort(key=lambda item: (-item[1], item[0]))
    return found[:limit]


def recommend_for_user(frame, user, limit):
    user_rows = frame[frame["user"] == user]
    if len(user_rows) == 0:
        return list(popularity(frame).index[:limit])
    best = user_rows.sort_values(["rating", "movie"], ascending=[False, True]).iloc[0]["movie"]
    seen = set(user_rows["movie"].tolist())
    picks = []
    for name, score in similar_movies(frame, best, 20):
        if name not in seen:
            picks.append(name)
        if len(picks) >= limit:
            break
    return picks


def popularity_gap(frame):
    scores = popularity(frame)
    if len(scores) < 2:
        return 0.0
    return float(scores.iloc[0] - scores.iloc[1])


def top_movies(frame, limit):
    return list(popularity(frame).index[:limit])
