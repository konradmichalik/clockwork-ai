"""Tests for the holiday and festive season logic of batch.py.

    python3 tools/test_occasions.py
"""

import sys
import unittest
from datetime import date, timedelta
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import batch


class EasterTest(unittest.TestCase):
    def test_known_easter_sundays(self):
        self.assertEqual(batch.easter(2025), date(2025, 4, 20))
        self.assertEqual(batch.easter(2026), date(2026, 4, 5))
        self.assertEqual(batch.easter(2027), date(2027, 3, 28))


class AdventTest(unittest.TestCase):
    def test_first_advent(self):
        self.assertEqual(batch.first_advent(2025), date(2025, 11, 30))
        self.assertEqual(batch.first_advent(2026), date(2026, 11, 29))
        # Christmas on a Saturday: the fourth Advent is the Sunday before
        self.assertEqual(batch.first_advent(2027), date(2027, 11, 28))
        # Christmas on a Sunday: the fourth Advent is a week earlier
        self.assertEqual(batch.first_advent(2022), date(2022, 11, 27))


class OccasionTest(unittest.TestCase):
    def check(self, day, expected):
        self.assertEqual(batch.occasion(day), expected, day.isoformat())

    def test_pre_christmas_season(self):
        self.check(date(2026, 11, 28), None)
        self.check(date(2026, 11, 29), "Vorweihnachtszeit, 1. Advent")
        self.check(date(2026, 12, 2), "Vorweihnachtszeit, 1. Advent")
        self.check(date(2026, 12, 6), "Nikolaustag")
        self.check(date(2026, 12, 13), "Vorweihnachtszeit, 3. Advent")
        self.check(date(2026, 12, 23), "Vorweihnachtszeit, 4. Advent")

    def test_christmas_and_new_year(self):
        self.check(date(2026, 12, 24), "Heiligabend")
        self.check(date(2026, 12, 25), "erster Weihnachtsfeiertag")
        self.check(date(2026, 12, 26), "zweiter Weihnachtsfeiertag")
        self.check(date(2026, 12, 27), "zwischen den Jahren")
        self.check(date(2026, 12, 31), "Silvester")
        self.check(date(2027, 1, 1), "Neujahr (Feiertag)")

    def test_easter_season_2026(self):
        self.check(date(2026, 3, 20), "wenige Wochen vor Ostern")
        self.check(date(2026, 3, 29), "Palmsonntag")
        self.check(date(2026, 3, 31), "Karwoche")
        self.check(date(2026, 4, 3), "Karfreitag (Feiertag)")
        self.check(date(2026, 4, 5), "Ostersonntag")
        self.check(date(2026, 4, 6), "Ostermontag (Feiertag)")
        self.check(date(2026, 4, 7), None)
        self.check(date(2026, 5, 14), "Christi Himmelfahrt (Feiertag)")
        self.check(date(2026, 5, 25), "Pfingstmontag (Feiertag)")

    def test_other_holidays_in_saxony(self):
        self.check(date(2026, 5, 1), "Tag der Arbeit (Feiertag)")
        self.check(date(2026, 5, 10), "Muttertag")
        self.check(date(2026, 10, 3), "Tag der Deutschen Einheit (Feiertag)")
        self.check(date(2026, 10, 31), "Reformationstag (Feiertag)")
        self.check(date(2026, 11, 18), "Buß- und Bettag (Feiertag)")
        self.check(date(2026, 11, 22), "Totensonntag")

    def test_ordinary_days_have_no_occasion(self):
        self.check(date(2026, 7, 15), None)
        self.check(date(2026, 11, 15), None)


class ImagesTest(unittest.TestCase):
    def test_every_occasion_of_the_year_has_images(self):
        day = date(2026, 1, 1)
        names = set()
        while day.year == 2026:
            name = batch.occasion(day)
            if name:
                names.add(name)
            day += timedelta(days=1)
        for name in names:
            self.assertTrue(batch.occasion_images(name), f"keine Bilder für {name}")

    def test_images_fit_the_occasion(self):
        self.assertIn("Plätzchen", batch.occasion_images("Vorweihnachtszeit, 2. Advent"))
        self.assertIn("Osterhase", batch.occasion_images("Ostersonntag"))
        # Good Friday is a quiet day, no Easter eggs
        self.assertNotIn("Osterhase", batch.occasion_images("Karfreitag (Feiertag)"))
        self.assertNotIn("Osterhase", batch.occasion_images("Karwoche"))

    def test_unknown_occasion_has_no_images(self):
        self.assertEqual(batch.occasion_images("Unbekannter Tag"), [])


if __name__ == "__main__":
    unittest.main()
