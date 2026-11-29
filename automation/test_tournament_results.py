import unittest

from app import resolve_schedule_participant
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
        self.assertEqual(CURRENT_BOUT_NUMBER, 25)

    def test_reported_results_are_hard_coded(self) -> None:
        self.assertEqual(len(TOURNAMENT_RESULTS), 24)
        self.assertEqual(
            [result.method for result in TOURNAMENT_RESULTS],
            [
                "Décision", "Soumission", "Décision", "Décision", "Décision",
                "Décision", "Soumission", "Soumission", "Soumission",
                "Soumission", "Annulé", "Soumission", "Décision",
                "Soumission", "Décision", "Soumission", "Soumission",
                "Soumission", "Soumission", "Décision", "Soumission",
                "Soumission", "Soumission", "Décision",
            ],
        )
        self.assertEqual(
            [result.bout_number for result in TOURNAMENT_RESULTS],
            list(range(1, 25)),
        )

    def test_results_can_be_retrieved_by_official_bout_number(self) -> None:
        result = result_for_bout(2)
        self.assertIsNotNone(result)
        assert result is not None
        self.assertEqual(result.winner, "DAM Daven")
        self.assertEqual(result.method, "Soumission")

    def test_combat_13_records_tom_as_decision_winner(self) -> None:
        result = result_for_bout(13)
        self.assertIsNotNone(result)
        assert result is not None
        self.assertEqual(result.winner, "DE YZAGUIRRE Tom")
        self.assertEqual(result.method, "Décision")

    def test_combat_14_records_adlai_as_submission_winner(self) -> None:
        result = result_for_bout(14)
        self.assertIsNotNone(result)
        assert result is not None
        self.assertEqual(result.winner, "DAVIS Adlai")
        self.assertEqual(result.method, "Soumission")

    def test_combat_15_records_baptiste_as_decision_winner(self) -> None:
        result = result_for_bout(15)
        self.assertIsNotNone(result)
        assert result is not None
        self.assertEqual(result.winner, "EXILIE Baptiste")
        self.assertEqual(result.method, "Décision")

    def test_combat_16_records_lucas_as_submission_winner(self) -> None:
        result = result_for_bout(16)
        self.assertIsNotNone(result)
        assert result is not None
        self.assertEqual(result.winner, "LE GOFF Lucas")
        self.assertEqual(result.method, "Soumission")

    def test_combat_17_records_hugo_as_submission_winner(self) -> None:
        result = result_for_bout(17)
        self.assertIsNotNone(result)
        assert result is not None
        self.assertEqual(result.winner, "JEAN Hugo")
        self.assertEqual(result.method, "Soumission")

    def test_combat_18_records_colin_as_submission_winner(self) -> None:
        result = result_for_bout(18)
        self.assertIsNotNone(result)
        assert result is not None
        self.assertEqual(result.winner, "ANDALO Colin")
        self.assertEqual(result.method, "Soumission")

    def test_combat_19_records_benjamin_as_submission_winner(self) -> None:
        result = result_for_bout(19)
        self.assertIsNotNone(result)
        assert result is not None
        self.assertEqual(result.winner, "GOIN Benjamin")
        self.assertEqual(result.method, "Soumission")

    def test_combat_20_records_maceo_as_decision_winner(self) -> None:
        result = result_for_bout(20)
        self.assertIsNotNone(result)
        assert result is not None
        self.assertEqual(result.winner, "ZERARGA Macéo")
        self.assertEqual(result.method, "Décision")

    def test_combat_21_records_quentin_as_submission_winner(self) -> None:
        result = result_for_bout(21)
        self.assertIsNotNone(result)
        assert result is not None
        self.assertEqual(result.winner, "DEFLANDRE Quentin")
        self.assertEqual(result.method, "Soumission")

    def test_combat_22_records_anthony_as_submission_winner(self) -> None:
        result = result_for_bout(22)
        self.assertIsNotNone(result)
        assert result is not None
        self.assertEqual(result.winner, "VERRECCHIA Anthony")
        self.assertEqual(result.method, "Soumission")

    def test_combat_23_records_colin_as_submission_winner(self) -> None:
        result = result_for_bout(23)
        self.assertIsNotNone(result)
        assert result is not None
        self.assertEqual(result.winner, "ANDALO Colin")
        self.assertEqual(result.method, "Soumission")

    def test_combat_24_records_hugo_as_decision_winner(self) -> None:
        result = result_for_bout(24)
        self.assertIsNotNone(result)
        assert result is not None
        self.assertEqual(result.winner, "JEAN Hugo")
        self.assertEqual(result.method, "Décision")

    def test_canceled_bout_has_no_winner(self) -> None:
        result = result_for_bout(11)
        self.assertIsNotNone(result)
        assert result is not None
        self.assertIsNone(result.winner)
        self.assertEqual(result.method, "Annulé")
        self.assertFalse(result_winner_is(result, "DAVEZAC MEVIZOU Noemie"))

    def test_schedule_resolves_known_winners_in_later_bouts(self) -> None:
        bouts_by_id = {
            "bout-6": {
                "combattant_1": "DEFLANDRE Quentin",
                "combattant_2": "CORBEL Axel",
            },
            "bout-9": {
                "combattant_1": "ARTHUR Robles",
                "combattant_2": "JEAN Hugo",
            },
            "bout-17": {
                "combattant_1": "Vainqueur du combat bout-6",
                "combattant_2": "Vainqueur du combat bout-9",
            },
        }
        bout_numbers = {"bout-6": 6, "bout-9": 9, "bout-17": 17}
        bout_ids_by_number = {number: bout_id for bout_id, number in bout_numbers.items()}

        resolved = [
            resolve_schedule_participant(
                participant,
                bouts_by_id,
                bout_numbers,
                bout_ids_by_number,
            )
            for participant in bouts_by_id["bout-17"].values()
        ]

        self.assertEqual(resolved, ["DEFLANDRE Quentin", "JEAN Hugo"])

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
