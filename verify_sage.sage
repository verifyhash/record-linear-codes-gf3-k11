# Standalone SageMath verification script for Release 126 (GF(3) [n, 11, d]_3 codes)
# Run: sage verify_sage.sage
import json
F = GF(3)

for slug, exp_n, exp_d in [
    ("gf3_n243_k11_d153_parent", 243, 153),
    ("gf3_n223_k11_d135", 223, 135),
    ("gf3_n211_k11_d126", 211, 126),
    ("gf3_n197_k11_d116", 197, 116),
    ("gf3_n187_k11_d109", 187, 109),
]:
    data = json.load(open(f"codes/{slug}.json"))
    G = matrix(F, [[F(v) for v in row] for row in data["G"]])
    C = LinearCode(G)
    assert C.length() == exp_n and C.dimension() == 11
    d = C.minimum_distance()
    assert d == exp_d, f"{slug}: expected d={exp_d}, got {d}"
    print(f"[SAGE PASS] [{exp_n}, 11, {d}]_3 verified!")
