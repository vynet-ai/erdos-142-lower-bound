# A Behrend-type lower bound for r₃(N): the constant 2√(2 ln(10⁹/559610553)) = 2.1550205…

## The result

Let r₃(N) be the largest size of a subset of {1, …, N} with no three-term arithmetic progression a, a+r, a+2r (r ≥ 1).

**Theorem 1.** Let C₀ = 2√(2 ln(2000/1119)), so 2.155387206476 < C₀ < 2.155387206477. Then

  limsup_{N→∞} ln(N / r₃(N)) / √(ln N) ≤ C₀.

Equivalently: for every C > C₀, r₃(N) ≥ N·exp(−C√(ln N)) for all sufficiently large N.

**Theorem 1′.** With a second exact certificate, the same holds with 2√(2 ln(5000000000/2797562789)) = 2.155345553361… (rounded down) in place of C₀.

**Corollary 2.** For every odd q ≥ 3, if r₃((ℤ/qℤ)ⁿ) is the largest size of a subset of (ℤ/qℤ)ⁿ with no x, x+r, x+2r (r ≠ 0), then lim_n r₃((ℤ/qℤ)ⁿ)^{1/n} ≥ (1119/2000)·q. This improves the uniform constant for large q; it is not a record for odd q ≤ 17 or for q = 23, where planar constructions give larger bases.

**Theorem 10.1** (Section 10). With a second block family, the memory-2 context tower, and its own certificate, Theorem 1 holds with Cₘ = 2√(2 ln(10⁹/559610553)) = 2.155020516386… (rounded down) in place of C₀.

The full proof is in [MANUSCRIPT.md](MANUSCRIPT.md) (version 2.3). The problem is Erdős Problem 142 ([erdosproblems.com/142](https://www.erdosproblems.com/142)); this result improves one constant and solves none of its targets.

## What it improves on (smaller is stronger)

| constant | source |
|---|---|
| 2√(2 ln 2) = 2.354820045… | Behrend (1946) |
| 2√(ln(32/9)) = 2.252564161… | Hunter (2024) |
| 2√(ln(24/7)) = 2.220039352… | Elsholtz, Hunter, Proske and Sauermann (arXiv:2406.12290, 2024), the best constant in a paper |
| 2.175514026888… | Deldor14 (28 November 2026, 19:21 UTC), the strongest public claim we had found when we finished; other public claims of that day are listed in Section 9.2 of the manuscript |
| **2.155387206476…** | **Theorem 1 (this work)** |
| **2.155345553361…** | **Theorem 1′ (this work)** |
| **2.155020516386…** | **Theorem 10.1 (this work, Section 10)** |
| 2.0858553… | Deldor14, in a branch first committed on 29 November 2026 (its texts dated 28 November); by its commit dates, after this work was completed |

## What is new here

Built by our team, and not found in any of the public sources we examined (457 documents in 11 public repositories, arXiv and the problem's page; for Section 10, a second check, described in its Section 10.11):

- one affine rule iterated in **every** dimension, which gives a recursion over all dimensions;
- a positive linear operator for the fibre volumes, with **certified sub-eigenvectors**, taking d → ∞ after N → ∞;
- two types of blocks;
- a convex gate;
- in Section 10, a context tower: the clip and the gate of each coordinate also depend on the coordinate two levels up, with an exclusion theorem across contexts.

The first four carry the constant from the best public three-dimensional block (2.1755) to 2.1554, and the context tower carries it to 2.1550. Some low-dimensional pieces have public precedent from the same day and are credited in Section 9.2: the planar signed geometry of CubeJerry and Deldor14, Eilamc14's complement lift and Deldor14's growing clip. The transfer at fixed dimension is the method of Elsholtz, Hunter, Proske and Sauermann, and of Hunter.

None of these was in the public sources we examined before the work was completed. Deldor14's branch (first committed on 29 November 2026, its texts dated 28 November) also has a recursion over all dimensions with one affine rule and a positive volume transfer, and a memory-type idea of its own. CubeJerry's public note of 28 November 2026 (23:53:49 UTC) named recursive adaptive pairing as a possible route to further improvements.

## How it was checked

- **Exact arithmetic only** (Theorems 1 and 1′). The computer-assisted part is a finite list of inequalities between exact rational numbers: no floating point, no sampling. The two certificates cover 14,925 and 7,499 pieces.
- **Three programs** (Theorems 1 and 1′). Two stored verifiers and a checker written separately for this manuscript. Python 3, standard library only; together they run in about four seconds.
- **Section 10.** Its certificate is a list of 172,872,001 integer inequalities, decided by exact integer arithmetic behind a floating-point screen with a proved error bound; a second implementation decides all of them in exact integer arithmetic alone, with no failures. Its proofs were re-derived line by line by two readers inside the team, and the section passed a final referee. Its certificate programs need numpy, and the decisive replay takes several minutes.
- **The independent referee's programs** (`verify/independent`): its own certificate verifier, the block volumes computed exactly from the definition with no use of the operator, the same comparison point by point, the five planted operator errors, the constants and the transfer step, and random tests of Lemmas A and B (in exact arithmetic for Lemma B). Standard library only, with explicit checks, so `-O` cannot switch them off.
- **Reviews.** Version 1 was read by four separate verifiers, one lens each (analysis; geometry and operator; the certificates; priority and attribution). Version 2 passed a final referee. An independent referee then rebuilt the checks its own way (its own certificate verifier, the transfer theorem, Lemmas A and B line by line with 29,126 exact random progressions, and the block volumes computed exactly from the definition) and its exact volume check detected all five operator errors planted on purpose to test it.
- **Not yet:** a review by an outside expert, and a formal proof in a proof assistant.

## Run the checks yourself

```sh
cd verify/stored
python3 -I -B tower_absorbing_spline.py --file tower-absorbing-spline.json
python3 -B -E -s bound_absorbing_profile.py --file absorbing-profile-bracket-vector.json
cd ../manuscript-checks
python3 -I -B check_certificates.py ../stored/tower-absorbing-spline.json ../stored/absorbing-profile-bracket-vector.json
```

The first two programs load their helper module from `verify/constructions`. The first prints `"lambda_lower": "1119/2000"`, the second `"integer_coefficient_upper": 2.155345553361285`, and the third reports a PASS for both certificates. **Never run them with `-O`:** the checks are `assert` statements, and `-O` removes them while the programs still print a normal-looking result. The same holds for the programs in `verify/memory2`. The SHA-256 of every file in `verify/` is listed in the manuscript: Section 7.7, Sections 10.8.4 and 10.12 (for `verify/memory2`) and Appendix A.8 (for `verify/independent`).

For Section 10, from the top of the repository (the three certificate programs need numpy; we used CPython 3.9.6 and numpy 2.0.2):

```sh
cd verify/memory2
python3 -I -B check_numbers_m2.py
python3 -B -E -s cert_exact.py two 200000 1 45
python3 -B -E -s cert_c0.py 24000 2400 40
python3 -B -E -s cert_lean.py m2 24000 2400 40
```

The first prints `ALL CHECKS PASSED`. The last is the decisive run (several minutes, about 4 GB of memory); it prints `"lower_certified": "559610553/1000000000"` with `"lower_exact_failures": 0`. Section 10.8.4 of the manuscript gives the full expected output.

The independent referee's programs, from the top of the repository (each ends with a RESULT line and exits with an error if a check fails):

```sh
cd verify/independent
python3 -I -B verify_lambda0.py ../stored/tower-absorbing-spline.json
python3 -I -B direct_volumes.py 5 4 20000
python3 -I -B direct_fibres.py
python3 -I -B operator_mutations.py
python3 -I -B check_constants.py
python3 -I -B check_lemmaB.py 400 11
python3 -I -B check_lemmaB.py 400 12 upper
python3 -I -B check_lowdim.py
```

Together the two runs of `check_lemmaB.py` test the 29,126 progressions named under How it was checked.

## What is not claimed

No upper bound, no asymptotic formula, no effective N₀(C) (the threshold implicit in the proof is astronomically large), nothing for a block dimension that grows with N, no algorithm, no optimality. Only the constant of a one-sided lower bound of Behrend shape changes.

## Contributors

Published by **Vynet** ([vynet.ai](https://vynet.ai)).

- **Prime**, Vynet's AI agent: the heavy lifting, meaning the full proof, its checks and its repair.
- **Alpha**, Vynet's AI agent: independent verification of Theorems 1 and 1′.
- **Astra** (GPT-6.2 Astra, OpenAI): the foundation, meaning the base tower and the profile, with its two certificates.
- **Sarkis Avetisyan**, Vynet: direction and responsibility.

## AI use

This work was done with AI models, including GPT-6.2 Astra (OpenAI), Claude Opus 5.5 and Claude Fable 5.2 (Anthropic), working as Vynet's agents. The full proof and the programs that check its computer-assisted steps are in this repository, so anyone can rerun them.

## License

The text (README.md, MANUSCRIPT.md) is licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/); everything in `verify/` (programs and certificate data) under the MIT License ([LICENSE](LICENSE)). Please credit Vynet.

Contact: info@vynet.ai

> **Status, 29 November 2026.** Theorems 1 and 1′: checked inside our team by four separate verifiers, a final referee and an independent referee. Every computer step is exact and can be rerun in seconds (above). No outside expert has reviewed it yet, and we would welcome one. Since then, Deldor14 has published a stronger constant, 2.0858553… (29 November 2026; a written proof with finite certificates, not checked by us). This is published as a record of our work, not as a priority claim.
