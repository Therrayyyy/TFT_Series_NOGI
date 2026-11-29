import random
import tempfile
import unittest
from pathlib import Path

from app import (
    ABSOLUTE_OPEN_CATEGORY,
    ABSOLUTE_OPEN_RESULTS,
    absolute_open_bracket,
    build_pdf,
    render_bracket_html,
)
from generate_absolute_open import build_elimination, generate_pdf, read_names


class AbsoluteOpenTests(unittest.TestCase):
    def test_read_names_rejects_duplicate_names(self) -> None:
        with self.assertRaises(ValueError):
            read_names(["Alice\n", "alice\n"])

    def test_read_names_requires_two_participants(self) -> None:
        with self.assertRaises(ValueError):
            read_names(["Alice\n"])

    def test_seeded_bracket_is_reproducible(self) -> None:
        names = ["A", "B", "C", "D", "E"]
        first = build_elimination(names, seed="event")
        second = build_elimination(names, seed="event")
        self.assertEqual(first, second)
        self.assertEqual(len(first), len(names) - 1)

    def test_pdf_is_created_and_contains_every_elimination_bout(self) -> None:
        names = ["A", "B", "C", "D"]
        bouts = build_elimination(names, seed="test")
        with tempfile.TemporaryDirectory() as temporary_dir:
            output = Path(temporary_dir) / "private.pdf"
            count = generate_pdf(output, names, seed="test")
            self.assertTrue(output.exists())
            self.assertGreater(output.stat().st_size, 100)
            self.assertEqual(count, len(bouts))
            self.assertEqual(count, len(names) - 1)

    def test_two_participant_bracket_has_one_bout(self) -> None:
        bouts = build_elimination(["A", "B"], seed="test")
        self.assertEqual(len(bouts), 1)
        self.assertEqual(bouts[0].round_name, "Finale")

    def test_six_person_bracket_honors_forced_first_round_match(self) -> None:
        names = ["Noemie", "Daven", "Benjamin Goin", "Anthony Verrecchia", "Lucas", "Gaspard"]
        bouts = build_elimination(
            names,
            seed="absolute",
            forced_pair=("Noemie", "Daven"),
        )
        opening_bouts = [bout for bout in bouts if bout.round_name == "Quarts de finale"]

        self.assertEqual(len(bouts), len(names) - 1)
        self.assertEqual(len(opening_bouts), 2)
        self.assertTrue(
            any({bout.first, bout.second} == {"Noemie", "Daven"} for bout in opening_bouts)
        )
        opening_participants = {
            name for bout in opening_bouts for name in (bout.first, bout.second)
        }
        self.assertEqual(len(opening_participants), 4)
        self.assertTrue(opening_participants.issubset(set(names)))
        semifinals = [bout for bout in bouts if bout.round_name == "Demi-finales"]
        bye_fighters = set(names) - opening_participants
        self.assertEqual(len(semifinals), 2)
        self.assertTrue(
            bye_fighters.issubset(
                {name for bout in semifinals for name in (bout.first, bout.second)}
            )
        )

    def test_forced_pair_must_contain_two_distinct_registered_people(self) -> None:
        with self.assertRaises(ValueError):
            build_elimination(["A", "B"], seed="test", forced_pair=("A", "C"))
        with self.assertRaises(ValueError):
            build_elimination(["A", "B"], seed="test", forced_pair=("A", "a"))

    def test_public_absolute_open_uses_the_standard_bracket_renderer(self) -> None:
        fighters, rounds = absolute_open_bracket()
        opening_pair = {
            rounds[0][0].first.display_name,
            rounds[0][0].second.display_name,
        }

        self.assertEqual(len(fighters), 6)
        self.assertEqual([len(round_matches) for round_matches in rounds], [4, 2, 1])
        self.assertEqual(opening_pair, {"Daven", "Noémie"})
        self.assertTrue(rounds[0][1].is_bye)
        self.assertTrue(rounds[0][3].is_bye)
        bracket_html = render_bracket_html(
            fighters,
            rounds,
            bout_results=ABSOLUTE_OPEN_RESULTS,
        )
        self.assertIn("Demi-finales", bracket_html)
        self.assertIn("COMBAT #1 · Soumission", bracket_html)
        self.assertIn("COMBAT #3 · Soumission", bracket_html)
        self.assertIn("COMBAT #5 · Soumission", bracket_html)
        self.assertIn("COMBAT #6 POUR LE BRONZE · Soumission", bracket_html)
        self.assertIn("<span>Gaspard</span>", bracket_html)
        self.assertIn("<span>GOIN Benjamin</span>", bracket_html)
        self.assertNotIn("Vainqueur Combat #", bracket_html)
        self.assertNotIn("Perdant Combat #", bracket_html)
        pdf = build_pdf(
            {ABSOLUTE_OPEN_CATEGORY: fighters},
            {ABSOLUTE_OPEN_CATEGORY: rounds},
            global_numbers={"regular-category-bout": 99},
            bout_results=ABSOLUTE_OPEN_RESULTS,
        )
        self.assertTrue(pdf.startswith(b"%PDF"))


if __name__ == "__main__":
    unittest.main()
