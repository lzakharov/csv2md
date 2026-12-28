import string


def column_letter(index):
    """Returns the column letter in Excel format."""
    letters = string.ascii_lowercase
    count = len(letters)
    result = []
    while index >= 0:
        index, remainder = divmod(index, count)
        result.append(letters[remainder])
        index -= 1
    return "".join(reversed(result))
