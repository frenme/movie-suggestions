import os
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "src"))

from movies import load_ratings, popularity, top_movies

FRAME = load_ratings(os.path.join(ROOT, "data", "ratings.csv"))


class TopMoviesTest(unittest.TestCase):
    def test_follows_popularity_order(self):
        self.assertEqual(list(popularity(FRAME).index[:3]), top_movies(FRAME, 3))

    def test_limit_above_movie_count(self):
        self.assertEqual(len(popularity(FRAME)), len(top_movies(FRAME, 1000)))
