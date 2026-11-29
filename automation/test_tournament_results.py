import unittest

from tournament_results import (
    TOURNAMENT_RESULTS,
    result_for_pair,
    result_winner_is,
)


class TournamentResultsTests(unittest.TestCase):
    def test_four_reported_results_are_hard_coded(self) -> None:
        self.assertEqual(len(TOURNAMENT_RESULTS), 4)
        self.assertEqual(
            [result.method for result in TOURNAMENT_RESULTS],
            ["Dec", "Sub", "Dec", "Dec"],
        )

    def test_pair_lookup_ignores_name_case_accents_and_order(self) -> None:
        result = result_for_pair("dam daven", "POLLET Lucas")
        self.assertIsNotNone(result)
        assert result is not None
        self.assertEqual(result.winner, "DAM Daven")
        self.assertTrue(result_winner_is(result, "Dam Daven"))

    def test_unknown_pair_has_no_result(self) -> None:
        self.assertIsNone(result_for_pair("Unknown A", "Unknown B"))


if __name__ == "__main__":
    unittest.main()
