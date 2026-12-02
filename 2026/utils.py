"""Utility functions used in multiple days
"""

def read_lines_from_file(filename) -> list[str]:
    """Reads all lines of the given file

    Args:
        filename (str): path to file

    Returns:
        list(str): list of the read lines
    """
    with open(filename, 'r', encoding='utf-8') as f:
        lines = f.readlines()
    return lines
