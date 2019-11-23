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
