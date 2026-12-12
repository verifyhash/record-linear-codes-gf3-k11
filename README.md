# Four New Record Ternary Linear Codes over GF(3) of Dimension 11: `[223, 11, 135]_3`, `[211, 11, 126]_3`, `[197, 11, 116]_3`, and `[187, 11, 109]_3`

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25135753.svg)](https://doi.org/10.5281/zenodo.25135753)

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

Explicit $11 \times n$ generator matrices, compact algebraic trace-code specifications, and standalone exhaustive verifiers for **four new ternary linear error-correcting codes** over $\mathbb{F}_3 = \mathbb{Z}/3\mathbb{Z}$ of dimension $k = 11$—**`[223, 11, 135]_3`**, **`[211, 11, 126]_3`**, **`[197, 11, 116]_3`**, and **`[187, 11, 109]_3`**—each strictly improving a 22-to-23-year-old lower bound in **Markus Grassl's `codetables.de`** (prior entries last modified `2003-11-25` and `2004-08-22`, checked live `2026-12-12`) by **`+1`**.

All four record codes are constructed by **pure coordinate puncturing** of the canonical Construction X parent code **`[243, 11, 153]_3`** (built from the cyclic ternary BCH code `[242, 11, 152]_3`, its cyclic subcode `[242, 10, 153]_3`, and `[1, 1, 1]_3`; included for full reproducibility and **not** claimed as a new record) at explicitly specified coordinate subsets. Notably, **`[211, 11, 126]_3`** and **`[197, 11, 116]_3`** retain the Construction X coordinate (`col 242`) of `[243, 11, 153]_3`, whereas **`[223, 11, 135]_3`** and **`[187, 11, 109]_3`** delete `col 242` and are therefore also pure puncturings of the classical cyclic BCH code `[242, 11, 152]_3` directly.

Every claimed minimum Hamming distance $d$ and exact nonzero minimum-weight multiplicity $A_d$ (divisible by $q - 1 = 2$) is **100% exhaustively verified** directly on the explicit $11 \times n$ generator matrix across **all** $3^{11} - 1 = 177,146$ nonzero codewords ($88,573$ projective codewords). None of these four codes is claimed to be globally optimal; every verified distance remains strictly below the corresponding `codetables.de` upper bound.

## 1. Four New Live `codetables.de` Record Ternary Linear Codes (Checked `2026-12-12`)

| Field | Parameters $[n, k]_q$ | `codetables.de` (`lo..hi`, 2026-12-12) | Prior `codetables.de` Construction | **Our Verified $d$** | Improvement | Exact Nonzero $A_d$ | Codewords Verified | Artifact |
| :---: | :---: | :---: | :--- | :---: | :---: | :---: | :---: | :--- |
| $\mathbb{F}_3$ | **`[223, 11]_3`** | `134..141` | Puncturing of BCH `[242, 11, 152]_3` via `[227, 11, 138]_3` (`2003-11-25`) | **`135`** | **`+1`** | `276` | `177,146` (all) | [`codes/gf3_n223_k11_d135.json`](codes/gf3_n223_k11_d135.json) |
| $\mathbb{F}_3$ | **`[211, 11]_3`** | `125..133` | Puncturing of BCH `[242, 11, 152]_3` via `[214, 11, 128]_3` (`2004-08-22`) | **`126`** | **`+1`** | `222` | `177,146` (all) | [`codes/gf3_n211_k11_d126.json`](codes/gf3_n211_k11_d126.json) |
| $\mathbb{F}_3$ | **`[197, 11]_3`** | `115..124` | ExtendCode of punctured BCH `[196, 11, 115]_3` (`2004-08-22`) | **`116`** | **`+1`** | `168` | `177,146` (all) | [`codes/gf3_n197_k11_d116.json`](codes/gf3_n197_k11_d116.json) |
| $\mathbb{F}_3$ | **`[187, 11]_3`** | `108..117` | ExtendCode of punctured BCH `[186, 11, 108]_3` (`2004-08-22`) | **`109`** | **`+1`** | `132` | `177,146` (all) | [`codes/gf3_n187_k11_d109.json`](codes/gf3_n187_k11_d109.json) |

### Exact 6-Weight Low Nonzero Spectra
- **`[223, 11, 135]_3`** (`20` punctured coords from $C_{243}$, punctures col `242` (pure `BCH(242,11,152)_3` puncture)): $A_{135} = 276$, $A_{136} = 1,272$, $A_{137} = 2,988$, $A_{138} = 6,018$, $A_{139} = 9,176$, $A_{140} = 11,204$.
- **`[211, 11, 126]_3`** (`32` punctured coords from $C_{243}$, keeps Construction X col `242`): $A_{126} = 222$, $A_{127} = 694$, $A_{128} = 1,598$, $A_{129} = 2,980$, $A_{130} = 5,012$, $A_{131} = 7,324$.
- **`[197, 11, 116]_3`** (`46` punctured coords from $C_{243}$, keeps Construction X col `242`): $A_{116} = 168$, $A_{117} = 500$, $A_{118} = 1,012$, $A_{119} = 2,010$, $A_{120} = 3,154$, $A_{121} = 4,726$.
- **`[187, 11, 109]_3`** (`56` punctured coords from $C_{243}$, punctures col `242` (pure `BCH(242,11,152)_3` puncture)): $A_{109} = 132$, $A_{110} = 452$, $A_{111} = 898$, $A_{112} = 1,458$, $A_{113} = 2,540$, $A_{114} = 3,562$.

### Exact Propagation Audit (No Unclaimed Derived Beats)
- **`[223, 11, 135]_3`:** best 1-coord puncture gives `[222, 11, 134]_3` (ties `codetables.de` `134..140`); 1-coord extension gives `[224, 11, 135]_3` (ties `codetables.de` `135..142`); best 1-coord shortening gives `[222, 10, 135]_3` (ties `codetables.de` `135..141`).
- **`[211, 11, 126]_3`:** best 1-coord puncture gives `[210, 11, 125]_3` (ties `codetables.de` `125..133`); 1-coord extension gives `[212, 11, 126]_3` (ties `codetables.de` `126..133`); best 1-coord shortening gives `[210, 10, 126]_3` (below `codetables.de` `127..134`).
- **`[197, 11, 116]_3`:** best 1-coord puncture gives `[196, 11, 115]_3` (ties `codetables.de` `115..123`); 1-coord extension gives `[198, 11, 116]_3` (ties `codetables.de` `116..124`); best 1-coord shortening gives `[196, 10, 116]_3` (below `codetables.de` `117..124`).
- **`[187, 11, 109]_3`:** best 1-coord puncture gives `[186, 11, 108]_3` (ties `codetables.de` `108..116`); 1-coord extension gives `[188, 11, 109]_3` (ties `codetables.de` `109..118`); best 1-coord shortening gives `[186, 10, 109]_3` (below `codetables.de` `111..117`).

Hence these **four** parameter sets (`[223, 11, 135]_3`, `[211, 11, 126]_3`, `[197, 11, 116]_3`, `[187, 11, 109]_3`) are the exact four new `codetables.de` records yielded by this release.

## 2. Parent Algebraic Code (Not a New Record — Included for Reproducibility)

| Field | Parameters $[n, k]_q$ | `codetables.de` (`lo..hi`, 2026-12-12) | Prior `codetables.de` Construction | **Verified $d$** | Exact Nonzero $A_d$ | Structural Properties | Artifact |
| :---: | :---: | :---: | :--- | :---: | :---: | :--- | :--- |
| $\mathbb{F}_3$ | **`[243, 11]_3`** | `153..154` | Construction X of BCH `[242, 11, 152]_3`, `[242, 10, 153]_3`, and `[1, 1, 1]_3` (`2001-12-17`) | **`153`** *(tie)* | `58,806` | Explicit trace-form Construction X over $\mathbb{F}_{3^5}$; all 243 columns projectively distinct | [`codes/gf3_n243_k11_d153_parent.json`](codes/gf3_n243_k11_d153_parent.json) |

- **Low-weight nonzero spectrum of `[243, 11, 153]_3`:** $A_{153} = 58,806$.

## 3. Exact Algebraic Construction (Self-Contained Trace Form)

1. **Extension Field $\mathbb{F}_{3^5}$:** Let $\alpha$ be a root of the primitive polynomial
   $$f(x) = x^5 + 2x + 1 \in \mathbb{F}_3[x],$$
   so $\alpha$ has multiplicative order $3^5 - 1 = 242$ and $\alpha^{121} = 2 \in \mathbb{F}_3$. Let $\operatorname{Tr}_5(z) = \sum_{j=0}^{4} z^{3^j} \in \mathbb{F}_3$ denote the field trace from $\mathbb{F}_{3^5}$ to $\mathbb{F}_3$.
2. **Parent Construction X Matrix $G_{243} \in \mathbb{F}_3^{11 \times 243}$:**
   - **Row 0:** $(1, 1, \dots, 1)$ across all $243$ coordinates $c \in \{0, \dots, 242\}$.
   - **Rows $1 + i$ ($0 \le i \le 4$):** $\operatorname{Tr}_5(\alpha^{i + t})$ at columns $t = 0, \dots, 241$, and $0$ at column $242$.
   - **Rows $6 + i$ ($0 \le i \le 4$):** $\operatorname{Tr}_5(\alpha^{i + 10t})$ at columns $t = 0, \dots, 241$, and $0$ at column $242$.
   Restricting to columns $0 \dots 241$ yields a cyclic BCH code `[242, 11, 152]_3` (exact $A_{152} = 37,026$): its trace exponent set is $C_0 \cup C_1 \cup C_{10} = \{0, 1, 3, 9, 10, 27, 28, 30, 81, 84, 90\}$, so every codeword polynomial $c(x) = \sum_{t=0}^{241} c_t x^t$ vanishes at the $151$ consecutive roots $\alpha^1, \dots, \alpha^{151}$ (and its coordinate reversal vanishes at $\alpha^{91}, \dots, \alpha^{241}$, matching the equivalent $b = 91, \delta = 152$ BCH code in `codetables.de`); rows $1 \dots 10$ span its cyclic subcode `[242, 10, 153]_3`; and appending column $242 = (1, 0, \dots, 0)^T$ realizes Construction X `[243, 11, 153]_3` (lifting every weight-152 codeword to weight 153).
3. **Punctured Coordinate Sets (0-indexed in `0..242`):**
- **`[223, 11, 135]_3`** (delete 20 columns from $G_{243}$): `[2, 6, 17, 22, 33, 60, 66, 71, 81, 92, 97, 100, 120, 134, 160, 194, 215, 222, 238, 242]`
- **`[211, 11, 126]_3`** (delete 32 columns from $G_{243}$): `[2, 3, 14, 28, 30, 38, 46, 47, 49, 54, 58, 67, 68, 70, 75, 76, 77, 78, 86, 91, 95, 106, 109, 117, 124, 154, 163, 182, 184, 194, 214, 239]`
- **`[197, 11, 116]_3`** (delete 46 columns from $G_{243}$): `[0, 1, 2, 8, 12, 24, 26, 28, 30, 32, 33, 35, 36, 42, 52, 53, 65, 74, 80, 83, 84, 107, 125, 126, 148, 149, 152, 154, 156, 161, 164, 170, 171, 173, 177, 183, 185, 192, 198, 204, 213, 220, 221, 229, 233, 237]`
- **`[187, 11, 109]_3`** (delete 56 columns from $G_{243}$): `[0, 5, 8, 10, 14, 15, 22, 25, 31, 32, 45, 49, 50, 54, 57, 58, 64, 66, 71, 75, 79, 82, 90, 94, 109, 113, 118, 123, 126, 130, 131, 133, 136, 139, 143, 144, 147, 156, 157, 161, 178, 181, 182, 183, 185, 190, 191, 193, 198, 201, 212, 225, 227, 232, 235, 242]`

Every generator matrix $G_n$ has exact $\operatorname{rank}_{\mathbb{F}_3}(G_n) = 11$ and pairwise projectively distinct columns.

## 4. Independent Verification (Pure Python, C++20, SageMath, & Magma)

### Zero-Dependency Pure Python Exhaustive Verifier (`< 2s`)
```bash
sha256sum -c SHA256SUMS
python3 verify_codes_gf3.py
```
`verify_codes_gf3.py` uses **only the Python standard library** (no NumPy or external packages) to verify:
- SHA-256 digests of all `codes/*.json` and `codes/*_G.txt` against `codes/index.json`;
- exact $\mathbb{F}_{3^5}$ trace reconstruction of $G_{243}$ and exact column-by-column equality $G_n = G_{243}[:, K_n]$;
- exact $\operatorname{rank}_{\mathbb{F}_3}(G_n) = 11$ and pairwise projective distinctness of all columns;
- **direct zero-shortcut exhaustive $u \cdot G$ enumeration** across all $88,573$ projective ($177,146$ nonzero) codewords using an exhaustively self-tested one-hot 2-bit-sliced mod-3 adder, confirming exact $(d, A_d)$ and the 6-weight low spectrum for every code;
- a mandatory negative mutation control on every record code (zeroing the last column strictly drops $d$ below the claimed record distance).

### Standalone Zero-Shortcut C++20 Direct `u * G` Odometer Verifier
```bash
g++ -O3 -std=c++20 verify_codes_gf3.cpp -o verify_codes_gf3 && ./verify_codes_gf3
```
Directly multiplies all $88,573$ projective messages $u \in \mathbb{F}_3^{11}$ against `codes/*_G.txt` using 2-bit-sliced mod-3 arithmetic with zero shortcuts.

### Native SageMath & Magma Scripts
- **SageMath:** [`verify_sage.sage`](verify_sage.sage) (`sage verify_sage.sage`)
- **Magma:** [`verify_magma.m`](verify_magma.m) (`magma verify_magma.m`)

## 5. References

- M. Grassl, *Bounds on the minimum distance of linear codes and quantum codes*, `https://www.codetables.de` (checked `2026-12-12`; prior `[223, 11, 134]_3` entry last modified `2003-11-25`, prior `[211, 11, 125]_3`, `[197, 11, 115]_3`, and `[187, 11, 108]_3` entries last modified `2004-08-22`, and parent `[243, 11, 153]_3` entry last modified `2001-12-17`).
- N. J. A. Sloane, S. M. Reddy, and C.-L. Chen, *New binary codes*, IEEE Transactions on Information Theory **18**(4), 503–510 (1972) (Construction X).
- F. J. MacWilliams and N. J. A. Sloane, *The Theory of Error-Correcting Codes*, North-Holland (1977).
- VerifyHash, *Three New Record Linear Codes over GF(8) and GF(9): `[86, 8, 63]_8`, `[107, 8, 80]_8`, and `[110, 8, 84]_9`*, `doi:10.5281/zenodo.25116500` (2026).
- VerifyHash, *Five New Record Linear Codes over GF(5) of Dimension 9: `[57, 9, 36]_5` and Derived `[54, 9, 33]_5`, `[55, 9, 34]_5`, `[56, 9, 35]_5`, `[58, 9, 36]_5`*, `doi:10.5281/zenodo.25123506` (2026).
- VerifyHash, *Two New Record Linear Codes over GF(4) of Dimension 10: `[211, 10, 140]_4` and `[210, 10, 139]_4`*, `doi:10.5281/zenodo.25129895` (2026).
- VerifyHash, *New Record Linear Code over GF(7) of Dimension 7: `[91, 7, 68]_7`*, `doi:10.5281/zenodo.25134362` (2026).

## Citation

If you use these generator matrices or incorporate `[223, 11, 135]_3`, `[211, 11, 126]_3`, `[197, 11, 116]_3`, or `[187, 11, 109]_3` into code tables, please cite this release using [`CITATION.cff`](CITATION.cff).
