# Unreleased

* Keep the Markdown table separator intact when an entire CSV column is empty
* Reject descending ranges in `--columns` instead of silently skipping them
* Pad short rows with empty cells in `--compact` output too, so every row has the same number of columns on ragged CSV input
* Ignore out-of-range column numbers in `--center-aligned-columns` and `--right-aligned-columns` instead of failing
* Separate the tables of multiple input files with a blank line so they don't render as one table

# 1.9.0 (December 20, 2026)

* Add `--newline-replacement` option to customize newline replacement in cells
* Add `pad` option to `Table.markdown()` and `--compact` CLI flag for compact
  table output: unpadded rows with minimal `---` separators, for leaner source
  files. Alignment markers still apply
* Fix column loss on ragged CSV input: pad short rows with empty cells instead of sizing columns by the narrowest row
* Escape backslashes in cells so a literal backslash before a pipe or other punctuation (e.g. a regex like `a\|b`) survives GFM rendering

# 1.8.0 (November 10, 2026)

* Migrate from `setup.py` to Poetry (`pyproject.toml`)
* Move tests from the package to the `tests/` directory
* Drop support for Python older than 3.10
* Handle file opening exceptions

# 1.7.1 (June 21, 2026)

* Fix replacing `\r\n` with `<br>` before `\n` in cells

# 1.7.0 (June 21, 2026)

* Replace newlines with `<br>` in cells (#34)

# 1.6.0 (April 25, 2026)

* Fix narrow columns alignment (#32)

# 1.5.0 (November 20, 2025)

* Handle empty lines in CSV files (#29)
* Fix `DeprecationWarning`: invalid escape sequence in tests (#25)
* Switch CI from Travis to GitHub Actions (#27)

# 1.4.0 (November 5, 2024)

* Escape pipes in markdown output (#21)

# 1.3.0 (January 6, 2024)

* Support `--columns` flag for filtering columns (#15)

# 1.2.0 (September 8, 2023)

* Support `--no-header-row` flag (#12)
* Pass delimiter and quotechar from parameters (#9)

# 1.1.1 (December 9, 2019)

* Fix setup configuration (#5)

# 1.1.0 (December 9, 2019)

* Add alignment support and do refactoring (#3)

# 1.0.1 (January 8, 2019)

* Make small fixes

# 1.0.0 (February 5, 2018)

* Add support for custom delimiter and quotechar characters
* Add help information into README
* Add Travis CI and Codecov, publish to PyPI

# 0.1.1 (February 5, 2018)

* Fix `main` function
* Add tests for `main` function with standard input

# 0.1.0 (February 4, 2018)

* Initial release: convert CSV files into Markdown tables
