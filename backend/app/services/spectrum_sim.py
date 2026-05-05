import math


def lorentzian(x: float, center: float, width: float, height: float) -> float:
    return height * (width**2 / ((x - center) ** 2 + width**2))


def get_peak_centers(shift: str, multiplicity: str | None = None) -> list[float]:
    if "-" in shift:
        left, right = shift.split("-", 1)
        start = float(left)
        end = float(right)

        if multiplicity and multiplicity.lower() == "m":
            return [
                start,
                start + (end - start) * 0.25,
                start + (end - start) * 0.50,
                start + (end - start) * 0.75,
                end,
            ]

        return [(start + end) / 2]

    return [float(shift)]


def multiplicity_offsets(multiplicity: str | None) -> list[float]:
    """
    Very rough visual offsets in ppm.
    """
    if multiplicity is None:
        return [0.0]

    m = multiplicity.lower()

    if m == "s":
        return [0.0]
    if m == "d":
        return [-0.015, 0.015]
    if m == "t":
        return [-0.025, 0.0, 0.025]
    if m == "q":
        return [-0.035, -0.012, 0.012, 0.035]
    if m == "m":
        return [-0.04, -0.02, 0.0, 0.02, 0.04]

    return [0.0]


def simulate_spectrum(parsed_peaks: list[dict]) -> list[dict]:
    """
    Returns points from 0 to 10 ppm.
    Frontend should reverse the x-axis for NMR display.
    """
    points = []
    min_ppm = 0.0
    max_ppm = 10.0
    step = 0.01
    width = 0.006

    x = min_ppm
    while x <= max_ppm:
        intensity = 0.0

        for peak in parsed_peaks:
            
            centers = get_peak_centers(peak["shift"], peak.get("multiplicity"))
            if "-" in peak["shift"] and peak.get("multiplicity") == "m":
                offsets = [0.0]
            else:
                offsets = multiplicity_offsets(peak.get("multiplicity"))

            integration = peak.get("integration") or 1
            height = float(integration)

            for center in centers:
                for offset in offsets:
                    intensity += lorentzian(
                        x=x,
                        center=center + offset,
                        width=width,
                        height=height / len(offsets),
                    )

        points.append({
            "ppm": round(x, 2),
            "intensity": round(intensity, 4),
        })

        x += step

    return points