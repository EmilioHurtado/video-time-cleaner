import unittest

from time_cleaner import extract_time_ranges, format_time_ranges


def clean(text: str) -> str:
    return format_time_ranges(extract_time_ranges(text))


class TimeCleanerTests(unittest.TestCase):
    def test_extracts_simple_labeled_ranges(self) -> None:
        raw = "L 202-95 3:02.7-3:05.7, L 212-18 8:03.7-8:09.0, L 106-152 8:18.0-8:19.7"

        self.assertEqual(
            clean(raw),
            "\n".join(
                [
                    "3:02.7-3:05.7",
                    "8:03.7-8:09.0",
                    "8:18.0-8:19.7",
                ]
            ),
        )

    def test_extracts_hospital_example_and_ignores_labels_without_times(self) -> None:
        raw = (
            "hospital, R 162-P24 9:39.5-9:45.0, L1, R2, L2, "
            "R4 162-P24 12:25.9-12:27.9, L4, R5, "
            "R10 162-P24 14:20.3-14:22.8, L10 162-P24 14:28.1-14:33.0"
        )

        self.assertEqual(
            clean(raw),
            "\n".join(
                [
                    "9:39.5-9:45.0",
                    "12:25.9-12:27.9",
                    "14:20.3-14:22.8",
                    "14:28.1-14:33.0",
                ]
            ),
        )

    def test_keeps_decimal_precision_and_fixes_common_typos(self) -> None:
        raw = "L_106-78 24.15.10-24:16.80, L 201-30 25:33.-25:36.1"

        self.assertEqual(
            clean(raw),
            "\n".join(
                [
                    "24:15.10-24:16.80",
                    "25:33.0-25:36.1",
                ]
            ),
        )

    def test_can_remove_duplicates(self) -> None:
        results = extract_time_ranges("x 1:00.0-1:02.0, y 1:00.0-1:02.0", dedupe=True)

        self.assertEqual(format_time_ranges(results), "1:00.0-1:02.0")

    def test_matches_workbook_tail_example(self) -> None:
        raw = "\n".join(
            [
                "pulls, R 616-4489 14:30.5-14:38.7",
                "pulls, R 616-4489 14:31.8-14:41.3",
                "pulls, R 1101-248 10:16.4-10:22.9",
                "pulls, L2 1102-452 19:50.7-20:01.2, L 504-985 24:10.4-24:16.4, L 209-2501 25:45.4-25:51.3",
                "pulls, L 202-425 3:13.7-3:19.60, L 1102-516 7:14.2-7:18.1",
                "pulls, L 1102-452 17:54.6-18:02.1, L2 1102-452 20:05.2-20:12.1, L 504-985 24:21.1-24:25.1, L 209-2501 26:02.0-26:08.0",
                "pulls, L 202-425 3:23.9-3:27.0, L 1102-516 7:21.0-7:27.7",
            ]
        )

        expected = "\n".join(
            [
                "14:30.5-14:38.7",
                "14:31.8-14:41.3",
                "10:16.4-10:22.9",
                "19:50.7-20:01.2",
                "24:10.4-24:16.4",
                "25:45.4-25:51.3",
                "3:13.7-3:19.60",
                "7:14.2-7:18.1",
                "17:54.6-18:02.1",
                "20:05.2-20:12.1",
                "24:21.1-24:25.1",
                "26:02.0-26:08.0",
                "3:23.9-3:27.0",
                "7:21.0-7:27.7",
            ]
        )

        self.assertEqual(clean(raw), expected)


if __name__ == "__main__":
    unittest.main()
