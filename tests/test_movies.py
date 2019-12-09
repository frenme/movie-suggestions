import os
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "src"))

from movies import load_ratings, recommend_for_user, similar_movies


class MovieTest(unittest.TestCase):
    def test_similar_and_cold_start(self):
        frame = load_ratings(os.path.join(ROOT, "data", "ratings.csv"))
        scores = dict(similar_movies(frame, "Star Wars: Episode IV - A New Hope (1977)", 200))
        self.assertTrue(scores["Star Wars: Episode V - The Empire Strikes Back (1980)"] > scores["Pulp Fiction (1994)"])
        picks = recommend_for_user(frame, "u1", 2)
        seen = set(frame[frame["user"] == "u1"]["movie"])
        self.assertEqual(len(picks), 2)
        for name in picks:
            self.assertTrue(name not in seen)
        cold = recommend_for_user(frame, "newkid", 2)
        self.assertEqual(len(cold), 2)


if __name__ == "__main__":
    unittest.main()
