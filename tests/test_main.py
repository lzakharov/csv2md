import io
from unittest import TestCase, mock

from csv2md.__main__ import main


class TestMain(TestCase):
    @mock.patch("sys.argv", ["csv2md", "--compact", "-C", "0-1,3-3"])
    @mock.patch(
        "sys.stdin", io.StringIO("year,make,model,price\n1997,Ford,E350,3000.00\n")
    )
    @mock.patch("sys.stdout", new_callable=io.StringIO)
    def test_inclusive_column_ranges(self, mock_stdout):
        main()
        expected = (
            "| year | make | price |\n| --- | --- | --- |\n| 1997 | Ford | 3000.00 |"
        )
        self.assertEqual(expected, mock_stdout.getvalue().strip())

    @mock.patch("sys.argv", ["csv2md", "--compact"])
    @mock.patch("sys.stdin", io.StringIO("year,make\n1997,Ford\n"))
    @mock.patch("sys.stdout", new_callable=io.StringIO)
    def test_compact_flag(self, mock_stdout):
        main()
        expected = "| year | make |\n| --- | --- |\n| 1997 | Ford |"
        self.assertEqual(expected, mock_stdout.getvalue().strip())

    @mock.patch("sys.argv", ["csv2md", "--compact", "-H"])
    @mock.patch("sys.stdin", io.StringIO("1997,Ford\n1999,Chevy\n"))
    @mock.patch("sys.stdout", new_callable=io.StringIO)
    def test_compact_flag_no_header_row(self, mock_stdout):
        main()
        expected = "| a | b |\n| --- | --- |\n| 1997 | Ford |\n| 1999 | Chevy |"
        self.assertEqual(expected, mock_stdout.getvalue().strip())

    @mock.patch("sys.argv", ["csv2md", "--compact", "-H"])
    @mock.patch("sys.stdin", io.StringIO(",".join(["x"] * 28)))
    @mock.patch("sys.stdout", new_callable=io.StringIO)
    def test_excel_headers_after_z(self, mock_stdout):
        main()
        header = mock_stdout.getvalue().splitlines()[0]
        self.assertTrue(header.endswith("| z | aa | ab |"))

    @mock.patch("sys.argv", ["csv2md", "--compact", "a.csv", "b.csv"])
    @mock.patch("sys.stdout", new_callable=io.StringIO)
    def test_multiple_files_are_separated_by_blank_line(self, mock_stdout):
        files = [io.StringIO("a\n1\n"), io.StringIO("b\n2\n")]
        with mock.patch("builtins.open", side_effect=files):
            main()

        expected = "| a |\n| --- |\n| 1 |\n\n| b |\n| --- |\n| 2 |\n"
        self.assertEqual(expected, mock_stdout.getvalue())


class TestMainExceptions(TestCase):
    @mock.patch("sys.stderr", new_callable=io.StringIO)
    def test_csv_options_must_be_single_characters(self, stderr):
        for flag, value in [("--delimiter", "::"), ("--quotechar", "")]:
            with (
                self.subTest(flag=flag),
                mock.patch("sys.argv", ["csv2md", flag, value]),
            ):
                with self.assertRaises(SystemExit) as cm:
                    main()
                self.assertEqual(cm.exception.code, 2)
                self.assertIn(flag, stderr.getvalue())
                self.assertIn("single character", stderr.getvalue())

    @mock.patch("sys.argv", ["csv2md", "-C", "0,3-1"])
    @mock.patch("sys.stderr", new_callable=io.StringIO)
    def test_descending_column_range(self, mock_stderr):
        with self.assertRaises(SystemExit) as cm:
            main()

        self.assertEqual(cm.exception.code, 2)
        self.assertIn('Invalid column identifier "3-1"', mock_stderr.getvalue())

    @mock.patch("sys.argv", ["csv2md", "missing.csv"])
    def test_missing_file(self):
        with self.assertRaises(SystemExit) as cm:
            main()

        self.assertEqual(
            cm.exception.code,
            "Error: file 'missing.csv' not found",
        )

    @mock.patch("sys.argv", ["csv2md", "secret.csv"])
    @mock.patch("builtins.open", side_effect=PermissionError)
    def test_permission_denied(self, mock_open):
        with self.assertRaises(SystemExit) as cm:
            main()

        self.assertEqual(
            cm.exception.code,
            "Error: open 'secret.csv': permission denied",
        )
