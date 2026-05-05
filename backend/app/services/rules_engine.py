def assign_fragments(parsed_peaks):
    fragments = []

    for peak in parsed_peaks:
        shift = peak.shift
        multiplicity = peak.multiplicity
        integration = peak.integration

        # convert range or single shift to midpoint
        if "-" in shift:
            left, right = shift.split("-", 1)
            ppm = (float(left) + float(right)) / 2
        else:
            ppm = float(shift)

        if 6.5 <= ppm <= 8.5:
            fragments.append("aromatic protons")

            if integration and integration >= 5:
                fragments.append("possible monosubstituted phenyl group")

        elif 3.3 <= ppm <= 4.2:
            if multiplicity == "s" and integration == 3:
                fragments.append("possible methoxy group")
            else:
                fragments.append("protons near oxygen or another electronegative atom")

        elif 1.8 <= ppm <= 2.4:
            fragments.append("methyl/alkyl protons near carbonyl, aromatic ring, or alkene")

        elif 0.8 <= ppm <= 1.5:
            fragments.append("simple alkyl protons")

        elif 9.0 <= ppm <= 10.5:
            fragments.append("possible aldehyde proton")

        elif 10.0 <= ppm <= 13.0:
            fragments.append("possible carboxylic acid or phenol proton")

    return list(dict.fromkeys(fragments))