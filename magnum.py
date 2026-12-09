"""
MagNum (Magnitude Number Format) - Reference Implementation
Human-readable and lexicographically sortable magnitude number format (EE#M).

Copyright (c) 2013-2026 [MartinHeier68]
Licensed under the MIT License.
"""

from decimal import Decimal
import math


def to_magnum(value: float | int | str, precision: int = 1, mode: str = "standard") -> str:
    """
    Convert a non-negative number into its MagNum string representation.

    Args:
        value: Number >= 0 (int, float, or numeric string).
        precision: Number of significant digits in the mantissa M (default: 1).
        mode:
            - "standard": Values >= 0 up to 10^99 (format: EE#M).
            - "subunit":  Values 0 < x < 1 (format: EE!M, EE = decimal places).
            - "offset":   Mixed values across 0..10^49 with zero-point 50 (format: EE#M).

    Returns:
        Formatted MagNum string (e.g., "02#5", "03!1", "52#5").
    """
    if precision < 1:
        raise ValueError("Precision must be at least 1.")

    num = Decimal(str(value))
    if num < 0:
        raise ValueError("MagNum supports non-negative values (>= 0) only.")

    # Handle exact zero
    if num == 0:
        zero_mantissa = "0" * precision
        if mode == "standard":
            return f"00#{zero_mantissa}"
        if mode == "offset":
            return f"00#{zero_mantissa}"
        raise ValueError("Sub-unit mode requires 0 < value < 1.")

    # Extract significant digits and base-10 exponent from Decimal
    sign, digits, exp = num.as_tuple()
    # Order of magnitude (position of the most significant digit)
    magnitude = exp + len(digits) - 1

    # Build mantissa M with requested precision (right-padded with zeros if needed)
    raw_digits = "".join(str(d) for d in digits)
    mantissa = (raw_digits + "0" * precision)[:precision]

    if mode == "standard":
        if magnitude < 0 or magnitude > 99:
            raise ValueError("Standard mode supports magnitudes from 10^0 to 10^99.")
        return f"{magnitude:02d}#{mantissa}"

    elif mode == "subunit":
        if magnitude >= 0 or abs(magnitude) > 99:
            raise ValueError("Sub-unit mode supports values strictly between 10^-99 and 1.")
        decimal_places = abs(magnitude)
        return f"{decimal_places:02d}!{mantissa}"

    elif mode == "offset":
        biased_exp = 50 + magnitude
        if biased_exp < 0 or biased_exp > 99:
            raise ValueError("Offset mode supports magnitudes from 10^-50 to 10^49.")
        return f"{biased_exp:02d}#{mantissa}"

    else:
        raise ValueError(f"Unknown mode '{mode}'. Use 'standard', 'subunit', or 'offset'.")


def from_magnum(magnum_str: str, mode: str = "standard") -> tuple[float, float]:
    """
    Parse a MagNum string back into its numeric lower and upper bounds [min, max).

    Args:
        magnum_str: MagNum formatted string (e.g., "02#5", "04#12", "03!1").
        mode: "standard", "subunit", or "offset".

    Returns:
        A tuple (lower_bound, upper_bound) representing the numeric range.
    """
    if "#" in magnum_str:
        sep = "#"
    elif "!" in magnum_str:
        sep = "!"
    else:
        raise ValueError(f"Invalid MagNum format: '{magnum_str}' (missing '#' or '!').")

    exp_str, mantissa_str = magnum_str.split(sep, 1)
    if len(exp_str) != 2 or not exp_str.isdigit() or not mantissa_str.isdigit():
        raise ValueError(f"Invalid MagNum components in '{magnum_str}'.")

    ee = int(exp_str)
    m_val = int(mantissa_str)
    precision = len(mantissa_str)

    # Exact zero check
    if m_val == 0:
        return (0.0, 0.0)

    if mode == "standard":
        if sep != "#":
            raise ValueError("Standard mode expects '#' separator.")
        exponent = ee
    elif mode == "subunit":
        if sep != "!":
            raise ValueError("Sub-unit mode expects '!' separator.")
        exponent = -ee
    elif mode == "offset":
        if sep != "#":
            raise ValueError("Offset mode expects '#' separator.")
        exponent = ee - 50
    else:
        raise ValueError(f"Unknown mode '{mode}'.")

    # Calculate exact lower bound and exclusive upper bound
    scale = 10 ** (exponent - (precision - 1))
    lower_bound = m_val * scale
    upper_bound = (m_val + 1) * scale

    return (lower_bound, upper_bound)


if __name__ == "__main__":
    # Quick verification & sorting demonstration
    samples = [0, 1, 5, 12, 19, 500, 599, 12400, 999999]
    encoded = [to_magnum(n) for n in samples]

    print("Original numbers: ", samples)
    print("MagNum encoded:   ", encoded)
    print("Sorted as strings:", sorted(encoded))
    assert encoded == sorted(encoded), "Lexicographical sort order failed!"

    # Range check example: 02#5 -> [500, 600)
    assert from_magnum("02#5") == (500.0, 600.0)
    assert from_magnum("04#12") == (12000.0, 13000.0)
    assert math.isclose(from_magnum("03!1", mode="subunit")[0], 0.001)
    assert math.isclose(from_magnum("49#5", mode="offset")[0], 0.5)
    assert from_magnum("52#5", mode="offset") == (500.0, 600.0)

    print("All assertions passed successfully.")
