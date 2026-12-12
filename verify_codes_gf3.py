#!/usr/bin/env python3
"""
Standalone Zero-Dependency Pure-Python Exhaustive Verifier for Release 126:
  - Parent algebraic base: [243, 11, 153]_3 (ties codetables.de 153..154; NOT a new record)
  - Four NEW LIVE codetables.de records over GF(3) of dimension 11:
      [223, 11, 135]_3 (vs 134..141, +1)
      [211, 11, 126]_3 (vs 125..133, +1)
      [197, 11, 116]_3 (vs 115..124, +1)
      [187, 11, 109]_3 (vs 108..117, +1)
Verifies (using Python stdlib only):
  1. SHA-256 digests of all codes/*.json and codes/*_G.txt against codes/index.json.
  2. Exact GF(3^5) = GF(3)[alpha]/(alpha^5 + 2*alpha + 1) trace reconstruction of G_243
     and exact column-by-column equality G_n == G_243[:, kept_columns].
  3. Exact rank_{GF(3)}(G) = 11 and pairwise projective distinctness of all columns.
  4. Exhaustive self-test of the 2-bit-sliced mod-3 adder across all 9 pairs in GF(3)^2.
  5. Direct zero-shortcut exhaustive u * G enumeration across ALL 88,573 projective
     (= 177,146 nonzero) messages u in GF(3)^11, confirming exact (d, A_d) and 6-weight
     low spectrum for every matrix.
  6. Mandatory negative mutation control: zeroing the last column of each record code
     strictly drops minimum distance below the claimed record d.
"""
import hashlib
import json
import pathlib
import sys
import time

ROOT = pathlib.Path(__file__).resolve().parent
CODES_DIR = ROOT / "codes"
Q = 3
K = 11
P = (Q**K - 1) // (Q - 1)  # 88,573
PRIM5 = [1, 2, 0, 0, 0, 1]


def sha256_file(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def pmul_gf3(a, b, mod):
    res = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                if y:
                    res[i + j] = (res[i + j] + x * y) % 3
    deg = len(mod) - 1
    for i in range(len(res) - 1, deg - 1, -1):
        if res[i]:
            c = res[i]
            for j in range(deg + 1):
                res[i - deg + j] = (res[i - deg + j] - c * mod[j]) % 3
    return res[:deg]


def reconstruct_G243():
    alphas = []
    v = [1, 0, 0, 0, 0]
    seen = set()
    for _ in range(242):
        tv = tuple(v)
        assert tv not in seen, "x^5 + 2*x + 1 not primitive over GF(3)"
        seen.add(tv)
        alphas.append(v)
        v = pmul_gf3(v, [0, 1], PRIM5)
    assert v == [1, 0, 0, 0, 0]
    t2l = {tuple(a): i for i, a in enumerate(alphas)}

    def gf_add(i, j):
        if i == -1:
            return j
        if j == -1:
            return i
        s = tuple((alphas[i][r] + alphas[j][r]) % 3 for r in range(5))
        return -1 if all(x == 0 for x in s) else t2l[s]

    def tr5(lx):
        if lx == -1:
            return 0
        acc = -1
        cur = lx
        for _ in range(5):
            acc = gf_add(acc, cur)
            cur = (cur * 3) % 242
        if acc == -1:
            return 0
        assert acc in (0, 121)
        return 1 if acc == 0 else 2

    rows = [[1] * 242 + [1]]
    for e in (1, 10):
        for i in range(5):
            rows.append([tr5((i + e * t) % 242) for t in range(242)] + [0])
    return rows


def gf3_rank(G):
    R = [row[:] for row in G]
    rows, cols = len(R), len(R[0])
    r = 0
    for c in range(cols):
        piv = next((i for i in range(r, rows) if R[i][c] != 0), None)
        if piv is None:
            continue
        R[r], R[piv] = R[piv], R[r]
        inv = R[r][c]
        R[r] = [(x * inv) % 3 for x in R[r]]
        for i in range(rows):
            if i != r and R[i][c] != 0:
                f = R[i][c]
                R[i] = [(R[i][j] - f * R[r][j]) % 3 for j in range(cols)]
        r += 1
        if r == rows:
            break
    return r


def check_projectively_distinct(G):
    rows, cols = len(G), len(G[0])
    seen = set()
    for c in range(cols):
        col = [G[r][c] for r in range(rows)]
        nz = next((x for x in col if x != 0), 0)
        if nz == 0:
            return False
        norm = tuple((x * nz) % 3 for x in col)
        if norm in seen:
            return False
        seen.add(norm)
    return True


def self_test_bitsliced_mod3():
    """Exhaustively verify one-hot 2-bit-sliced mod-3 addition on all 9 pairs in GF(3)^2."""
    mask = 1
    for a in range(3):
        a0, a1 = (1 if a == 1 else 0), (1 if a == 2 else 0)
        az = mask ^ (a0 | a1)
        for b in range(3):
            b0, b1 = (1 if b == 1 else 0), (1 if b == 2 else 0)
            bz = mask ^ (b0 | b1)
            r0 = (a0 & bz) | (az & b0) | (a1 & b1)
            r1 = (a1 & bz) | (az & b1) | (a0 & b0)
            assert (r0 & r1) == 0
            val = 1 if r0 else (2 if r1 else 0)
            assert val == (a + b) % 3, f"mod-3 self-test failed on {a}+{b}"


def exhaustive_direct_gf3_spectrum(G):
    """
    Direct zero-shortcut exhaustive enumeration of ALL 88,573 projective (= 177,146 nonzero)
    messages u in GF(3)^11 using exact 2-bit-sliced one-hot mod-3 arithmetic.
    """
    k = len(G)
    n = len(G[0])
    assert k == K
    mask = (1 << n) - 1

    # Precompute scaled rows (row * 1) and (row * 2) as (b0, b1, bz) triples
    row_1 = []
    row_2 = []
    for r in range(k):
        b0 = b1 = 0
        for c, v in enumerate(G[r]):
            if v == 1:
                b0 |= (1 << c)
            elif v == 2:
                b1 |= (1 << c)
        bz = mask ^ (b0 | b1)
        row_1.append((b0, b1, bz))
        # Multiplying by 2 mod 3 swaps 1 <-> 2!
        row_2.append((b1, b0, bz))

    hist = [0] * (n + 1)
    checked = 0

    def dfs(r, a0, a1):
        nonlocal checked
        if r == k:
            hist[(a0 | a1).bit_count()] += 1
            checked += 1
            return
        # u[r] == 0
        dfs(r + 1, a0, a1)
        az = mask ^ (a0 | a1)
        # u[r] == 1
        b0, b1, bz = row_1[r]
        dfs(r + 1, (a0 & bz) | (az & b0) | (a1 & b1), (a1 & bz) | (az & b1) | (a0 & b0))
        # u[r] == 2
        c0, c1, cz = row_2[r]
        dfs(r + 1, (a0 & cz) | (az & c0) | (a1 & c1), (a1 & cz) | (az & c1) | (a0 & c0))

    for lead in range(k):
        b0, b1, _ = row_1[lead]
        dfs(lead + 1, b0, b1)

    assert checked == P, f"Expected {P} projective codewords, checked {checked}"
    min_d = next(w for w, c in enumerate(hist) if c > 0)
    a_d_proj = hist[min_d]
    a_d_nz = a_d_proj * 2
    low_spec = {
        str(w): hist[w] * 2
        for w in range(min_d, min(n + 1, min_d + 6))
        if hist[w] > 0
    }
    return min_d, a_d_nz, a_d_proj, low_spec


def main():
    t0 = time.time()
    self_test_bitsliced_mod3()
    G243 = reconstruct_G243()

    idx = json.loads((CODES_DIR / "index.json").read_text())
    assert idx["field"] == "GF(3)" and idx["dimension"] == K
    assert idx["total_nonzero_codewords_per_code"] == Q**K - 1

    for entry in idx["codes"]:
        slug = entry["slug"]
        jp = ROOT / entry["json_file"]
        gp = ROOT / entry["g_txt_file"]
        assert sha256_file(jp) == entry["json_sha256"], f"SHA256 mismatch: {jp}"
        assert sha256_file(gp) == entry["g_txt_sha256"], f"SHA256 mismatch: {gp}"

        data = json.loads(jp.read_text())
        G = data["G"]
        n = entry["n"]
        assert len(G) == K and all(len(row) == n for row in G)

        # Cross-check _G.txt matches JSON G entry-by-entry
        txt_rows = [
            [int(x) for x in line.strip().split()]
            for line in gp.read_text().strip().splitlines()
        ]
        assert txt_rows == G, f"{gp} != JSON G"

        # Cross-check exact puncturing reconstruction from G243
        kept = data["construction"]["kept_columns_in_G243"]
        punc = data["construction"]["punctured_columns_in_G243"]
        assert len(kept) == n and len(punc) == 243 - n
        assert set(kept) | set(punc) == set(range(243))
        assert not (set(kept) & set(punc))
        G_rec = [[G243[r][c] for c in kept] for r in range(K)]
        assert G == G_rec, f"Algebraic reconstruction mismatch for {slug}"

        # Rank & pairwise projective distinctness
        assert gf3_rank(G) == K, f"Rank != {K} for {slug}"
        assert check_projectively_distinct(G), f"Duplicate projective col in {slug}"

        # Direct exhaustive u * G enumeration over ALL 177,146 nonzero codewords
        d, a_nz, a_proj, low_spec = exhaustive_direct_gf3_spectrum(G)
        assert d == entry["d"], f"{slug}: d={d} != {entry['d']}"
        assert a_nz == entry["A_d_nonzero"], f"{slug}: A_d={a_nz} != {entry['A_d_nonzero']}"
        assert a_proj == entry["A_d_projective"], f"{slug}: A_d_proj mismatch"
        assert low_spec == entry["low_weight_spectrum_nonzero"], f"{slug}: low spectrum mismatch"

        tag = "NEW RECORD" if entry["is_new_record"] else "PARENT BASE"
        print(f"  [EXHAUSTIVE PASS | {tag:11s}] [{n:3d}, 11, {d:3d}]_3 | A_{d}={a_nz:5d} (proj={a_proj:5d}) | all {Q**K-1:,} nonzero codewords verified")

        # Mandatory negative mutation control on every record code
        if entry["is_new_record"]:
            G_mut = [row[:] for row in G]
            for r in range(K):
                G_mut[r][-1] = 0
            d_mut, _, _, _ = exhaustive_direct_gf3_spectrum(G_mut)
            assert d_mut < d, f"Mutation control failed for {slug}: d_mut={d_mut} >= {d}"
            print(f"    [MUTATION CONTROL PASS] zeroing last col of [{n},11,{d}]_3 drops d -> {d_mut} (< {d})")

    print(f"[VERIFY PASS] All {len(idx['codes'])} GF(3) k=11 codes (4 new live codetables.de records + 1 parent base) exhaustively verified in {time.time()-t0:.2f}s.")


if __name__ == "__main__":
    main()
