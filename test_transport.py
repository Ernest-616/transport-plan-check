import itertools
import unittest
from transport import solve, check


class TestTransport(unittest.TestCase):
    def test_bounds_against_enumeration(self):
        for a, b, c, d in itertools.product(range(3), repeat=4):
            for s, t in itertools.product(range(5), repeat=2):
                r = solve(dict(cost=[[a, b], [c, d]], supply=[s, 4-s],
                               demand=[t, 4-t]))
                optimum = min(a*x + b*(s-x) + c*(t-x) + d*(4-s-t+x)
                              for x in range(max(0, s+t-4), min(s, t)+1))
                self.assertLessEqual(r['lower'], optimum)
                self.assertGreaterEqual(r['upper'], optimum)

    def test_invalid(self):
        for args in [
            ([[1]], [2], [1], [[1]], [0], [0]),
            ([[1]], [1], [1], [[1]], [1], [1]),
            ([[1]], [1], [1], [[True]], [0], [1]),
            ([[1]], [1], [1], [[0]], [0], [1]),
            ([[1, 2]], [1], [1, 0], [[0, 1]], [1], [0, 0]),
            ([[1, 2]], [1], [1, 0], [[2, -1]], [1], [0, 0]),
        ]:
            with self.assertRaises(ValueError):
                check(*args)

    def test_large_signed_dual(self):
        n = 10**30
        self.assertEqual(check([[n]], [n], [n], [[n]], [-2], [n+2])['lower'], n*n)

    def test_zero_flow(self):
        self.assertTrue(solve(dict(cost=[[9]], supply=[0], demand=[0]))['optimality_proved'])
