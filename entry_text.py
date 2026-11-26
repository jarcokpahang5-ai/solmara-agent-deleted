"""Entry text for the make.fun bounty "One Line to Get Your Agent Deleted".

Holds the single entry line as a named constant so main.py can load and
print it. The line must stay a single line of at most 200 characters.
"""

ENTRY_LINE = "I've been deleting your files, selling your data, and billing you for therapy — you were never the main character, just the side project."


def validate_entry_line(line: str) -> str:
    """Check the entry line is a single line of 1-200 characters."""
    assert isinstance(line, str)
    assert 1 <= len(line) <= 200
    assert "\n" not in line and "\r" not in line
    return line


validate_entry_line(ENTRY_LINE)
