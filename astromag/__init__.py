import math

C_KMS = 299792.458

def flux_ratio(m1, m2):
    """Brightness ratio F1/F2 from a magnitude difference (Pogson)."""
    return 10 ** (-0.4 * (m1 - m2))

def combine_magnitudes(mags):
    return -2.5 * math.log10(sum(10 ** (-0.4 * m) for m in mags))

def absolute_magnitude(apparent, distance_pc):
    return apparent - 5 * math.log10(distance_pc) + 5

def distance_modulus_to_parsec(mu):
    return 10 ** (mu / 5 + 1)

def redshift_velocity(z):
    """Relativistic radial velocity from redshift z (km/s)."""
    return C_KMS * ((1 + z) ** 2 - 1) / ((1 + z) ** 2 + 1)
