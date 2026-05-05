import re
from app.schemas import ParsedPeak


PEAK_PATTERN = re.compile(
    r"""
    (?P<shift>\d+(?:\.\d+)?(?:\s*-\s*\d+(?:\.\d+)?)?)   # 7.25 or 7.20-7.40
    \s*
    \(                                                       # opening parenthesis
    \s*
    (?P<multiplicity>[a-zA-Z]+)                              # s, d, t, q, m
    \s*,\s*
    (?P<integration>\d+(?:\.\d+)?)                           # 1, 2, 3, 5, 0.5
    \s*H?
    \s*
    \)                                                       # closing parenthesis
    """,
    re.VERBOSE,
)


def normalize_shift(shift: str) -> str:
    return shift.replace(" ", "")


def parse_peak_list(peak_string: str) -> list[ParsedPeak]:
    parsed_peaks = []

    for match in PEAK_PATTERN.finditer(peak_string):
        shift = normalize_shift(match.group("shift"))
        multiplicity = match.group("multiplicity").lower()
        integration = float(match.group("integration"))

        parsed_peaks.append(
            ParsedPeak(
                shift=shift,
                multiplicity=multiplicity,
                integration=integration,
            )
        )

    return parsed_peaks