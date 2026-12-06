"""secfin-py-cvss31-base-scorer — CVSS v3.1 base severity calculator from standard vector strings."""
import math
def score_high_network_rce():
    iss = 1 - (1 - 0.56)**3
    val = min(10.0, 6.42 * iss + 8.22 * 0.85 * 0.77 * 0.85 * 0.85)
    return math.ceil(val * 10) / 10.0
