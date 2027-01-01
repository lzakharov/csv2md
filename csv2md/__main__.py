import argparse
import sys

from .exceptions import BaseError, ColumnIdentifierError
from .table import Table


def single_character(value):
    if len(value) != 1:
        raise argparse.ArgumentTypeError("expected a single character")
    return value


def main():
    parser = argparse.ArgumentParser(
        description="Parse CSV files into Markdown tables."
    )
    parser.add_argument(
        "files",
        metavar="CSV_FILE",
        type=str,
        nargs="*",
        help="One or more CSV files to parse",
    )
    parser.add_argument(
        "-d",
        "--delimiter",
        metavar="DELIMITER",
        type=single_character,
        default=",",
        help="delimiter character. Default is ','",
    )
    parser.add_argument(
        "-q",
        "--quotechar",
        metavar="QUOTECHAR",
        type=single_character,
        default='"',
        help="quotation character. Default is '\"'",
    )
    parser.add_argument(
        "-C",
        "--columns",
        dest="columns",
        type=str,
        default=None,
        help='comma-separated list of column indices or ranges (from zero) to be processed, e.g. "0,3-5,7". Indices out of range will be ignored',
    )
    parser.add_argument(
        "-c",
        "--center-aligned-columns",
        metavar="CENTER_ALIGNED_COLUMNS",
        nargs="*",
        type=int,
        default=[],
        help="column numbers with center alignment (from zero)",
    )
    parser.add_argument(
        "-r",
        "--right-aligned-columns",
        metavar="RIGHT_ALIGNED_COLUMNS",
        nargs="*",
        type=int,
        default=[],
        help="column numbers with right alignment (from zero)",
    )
    parser.add_argument(
        "-H",
        "--no-header-row",
        dest="no_header_row",
        action="store_true",
        help="specify that the input CSV file has no header row. Will create default headers in Excel format (a,b,c,...)",
    )
    parser.add_argument(
        "--newline-replacement",
        dest="newline_replacement",
        default="<br>",
        help=r"replace newlines ('\n' and '\r\n') in cells with this string. "
        r"Use '&#10;' for renderers that sanitize HTML",
    )
    parser.add_argument(
        "--compact",
        dest="compact",
        action="store_true",
        help="emit unpadded rows with minimal '---' separators for a leaner "
        "source file. Alignment markers still apply",
    )
    args = parser.parse_args()

    try:
        columns = parse_columns(args.columns)
    except BaseError as e:
        parser.error(str(e))

    if not args.files:  # read from stdin
        process_file(args, columns, sys.stdin)
        return

    for i, file in enumerate(args.files):
        try:
            with open(file, "r") as f:
                if i > 0:
                    print()  # a blank line keeps adjacent tables separate
                process_file(args, columns, f)
        except FileNotFoundError:
            sys.exit(f"Error: file '{file}' not found")
        except PermissionError:
            sys.exit(f"Error: open '{file}': permission denied")
        except OSError as e:
            sys.exit(str(e))
        except BaseException as e:  # noqa: BLE001
            sys.exit(str(e))


def parse_columns(columns):
    if not columns:
        return None

    result = []

    for c in columns.split(","):
        if "-" in c:
            try:
                a, b = map(int, c.split("-", 1))
            except ValueError:
                raise ColumnIdentifierError(c)

            if a > b:
                raise ColumnIdentifierError(c)

            result.extend(range(a, b + 1))
        else:
            if not c.isdecimal():
                raise ColumnIdentifierError(c)

            column = int(c)
            result.append(column)

    return result


def process_file(args, columns, file):
    table = Table.parse_csv(file, args.delimiter, args.quotechar, columns)
    print(
        table.markdown(
            args.center_aligned_columns,
            args.right_aligned_columns,
            args.no_header_row,
            args.newline_replacement,
            pad=not args.compact,
        )
    )


if __name__ == "__main__":
    main()
