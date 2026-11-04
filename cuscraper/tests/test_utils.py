import importlib.util
from pathlib import Path
import unittest


spec = importlib.util.spec_from_file_location(
    'scraper_utils', Path(__file__).resolve().parents[1] / 'utils.py'
)
utils = importlib.util.module_from_spec(spec)
spec.loader.exec_module(utils)


class MeetingDateSortTests(unittest.TestCase):
    def test_sorts_dates_with_unscheduled_meetings(self):
        dates = ['05/12', 'TBA', '10/01', '01/01']

        self.assertEqual(
            sorted(dates, key=utils.get_date_sort_key),
            ['TBA', '01/01', '10/01', '05/12'],
        )

    def test_placeholders_have_the_same_key_type_as_dates(self):
        for value in ['', 'TBA', 'By arrangement', '05/12']:
            with self.subTest(value=value):
                self.assertIsInstance(utils.get_date_sort_key(value), tuple)


if __name__ == '__main__':
    unittest.main()
