import unittest

from tournament_results import (
    CURRENT_BOUT_NUMBER,
    TOURNAMENT_RESULTS,
    result_for_bout,
    result_for_bout_or_pair,
    result_for_pair,
    result_winner_is,
)


class TournamentResultsTests(unittest.TestCase):
    def test_current_bout_is_next_unfinished_combat(self) -> None:
        self.assertEqual(CURRENT_BOUT_NUMBER, 13)

    def test_reported_results_are_hard_coded(self) -> None:
        self.assertEqual(len(TOURNAMENT_RESULTS), 12)
        self.assertEqual(
            [result.method for result in TOURNAMENT_RESULTS],
            [
                "Décision", "Soumission", "Décision", "Décision", "Décision",
                "Décision", "Soumission", "Soumission", "Soumission",
                "Soumission", "Annulé", "Soumission",
            ],
        )
        self.assertEqual(
            [result.bout_number for result in TOURNAMENT_RESULTS],
            list(range(1, 13)),
        )

    def test_results_can_be_retrieved_by_official_bout_number(self) -> None:
        result = result_for_bout(2)
        self.assertIsNotNone(result)
        assert result is not None
        self.assertEqual(result.winner, "DAM Daven")
        self.assertEqual(result.method, "Soumission")

    def test_canceled_bout_has_no_winner(self) -> None:
        result = result_for_bout(11)
        self.assertIsNotNone(result)
        assert result is not None
        self.assertIsNone(result.winner)
        self.assertEqual(result.method, "Annulé")
        self.assertFalse(result_winner_is(result, "DAVEZAC MEVIZOU Noemie"))

    def test_result_lookup_falls_back_to_the_pair(self) -> None:
        result = result_for_bout_or_pair(
            99,
            "DE YZAGUIRRE Tom",
            "SOLER Kalvyn",
        )
        self.assertIsNotNone(result)
        assert result is not None
        self.assertEqual(result.winner, "DE YZAGUIRRE Tom")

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
