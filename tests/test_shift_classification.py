"""SC1–SC5 checks using elementary polynomial expansion and the ICV reference."""

from itertools import permutations, product
import unittest

from src import homometry
from src.pell_shadows import (
    allowed_sizes,
    history_support,
    pell_history,
    product_sizes,
    support,
)


def multiply(history, word, k):
    coefficients = [1] * k
    for j, (a, b) in enumerate(history):
        result = [0] * (len(coefficients) + a + b)
        for t, c in enumerate(coefficients):
            result[t] += c
            result[t + (b if word & (1 << j) else a)] -= c
            result[t + a + b] += c
        coefficients = result
    return coefficients


class TestShiftClassification(unittest.TestCase):
    def test_new_sizes_and_reference(self):
        self.assertEqual(allowed_sizes(pell_history(4)), (41, 58, 65, 68))
        words = [support(4, w, 65) for w in range(16)]
        self.assertEqual(len({homometry.icv(xs, 269) for xs in words}), 1)
        self.assertEqual(len({homometry.dihedral_canon(xs, 269) for xs in words}), 8)
        for k in (40, 57, 59, 64, 66, 67):
            with self.assertRaises(ValueError):
                support(4, 0, k)

    def test_all_flips_and_sizes(self):
        for history in ((), ((1, 6),), ((3, 7), (10, 18), (28, 38)), pell_history(4)):
            sizes = allowed_sizes(history)
            for word, k in product(range(1 << len(history)), range(1, sizes[-1] + 4)):
                poly = multiply(history, word, k)
                legal = set(poly) <= {0, 1}
                self.assertEqual(legal, k in sizes or k > sizes[-1])
                if legal:
                    self.assertEqual(
                        history_support(history, word, k),
                        tuple(i for i, c in enumerate(poly) if c),
                    )
                else:
                    with self.assertRaises(ValueError):
                        history_support(history, word, k)

    def test_history_validation(self):
        for bad in (
            ((2, 2),),
            ((2, 1),),
            ((0, 1),),
            ((1, 2), (2, 3)),
            pell_history(4) + ((64, 68),),
        ):
            with self.assertRaises(ValueError):
                allowed_sizes(bad)
        self.assertEqual(
            allowed_sizes(pell_history(4) + ((65, 68),)), (133, 174, 191, 198, 201)
        )
        self.assertEqual(history_support((), 0, 4), (0, 1, 2, 3))

    def test_arbitrary_order(self):
        for factors in permutations(pell_history(4)):
            self.assertEqual(product_sizes(factors), (41, 58, 65, 68))
        self.assertEqual(product_sizes(((3, 4), (1, 2))), (7, 10))
        self.assertEqual(product_sizes(((1, 2), (1, 3))), ())
        self.assertEqual(product_sizes(((3, 4), (1, 2), (3, 4))), ())
        with self.assertRaises(ValueError):
            product_sizes(((1, 1),))

    def test_unrestricted_direct_expansion(self):
        pairs = [(a, b) for b in range(2, 6) for a in range(1, b)]
        for factors in product(pairs, repeat=3):
            degree = sum(a + b for a, b in factors)
            actual = set(multiply(factors, 5, degree)) <= {0, 1}
            self.assertEqual(bool(product_sizes(factors)), actual)

    def test_cyclic_completeness_needs_span_condition(self):
        a = history_support(((1, 2), (4, 5)), 0)
        b = (0, 1, 3, 4, 6, 7, 20, 32, 35)
        self.assertEqual(a[-1], 20)
        self.assertEqual(homometry.icv(a, 42), homometry.icv(b, 42))
        classes = {
            homometry.dihedral_canon(history_support(((1, 2), (4, 5)), w), 42)
            for w in range(4)
        }
        self.assertEqual(len(classes), 2)
        self.assertNotIn(homometry.dihedral_canon(b, 42), classes)

    def test_spacing_boundary(self):
        # h=5=p+b at the second step. The second pair is illegal.
        history = ((2, 3), (1, 2))
        with self.assertRaises(ValueError):
            allowed_sizes(history)
        for word in range(4):
            self.assertFalse(set(multiply(history, word, 8)) <= {0, 1})

    def test_unsorted_product_outside_spacing(self):
        # The product works, but the given order fails the two-step rule.
        history = ((3, 4), (1, 2))
        with self.assertRaises(ValueError):
            allowed_sizes(history)
        self.assertEqual(allowed_sizes(history[::-1]), (7, 10))
        self.assertTrue(set(multiply(history, 0, 7)) <= {0, 1})


if __name__ == "__main__":
    unittest.main()
