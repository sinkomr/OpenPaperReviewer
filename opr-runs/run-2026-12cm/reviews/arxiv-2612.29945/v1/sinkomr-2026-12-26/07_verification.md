# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-010 | Lin et al., Nature 658, 365 (2026), the paper's ref. [22] | metadata (Phase 4) | could not open | — | stays unverified; no finding or verdict rests on it |

Valid: C-001, C-002, C-003, C-004, C-005, C-007, C-008, C-009 (8 sources). All nine records matched in `verify_citations.py`. Quotations of C-001 to C-008 were found in the copies read; C-009's was checked against the abstract at OpenAlex. The paper's ref. [61] mismatch was confirmed: Crossref gives Phys. Rev. Lett. 127, 116402 as a paper by Zhou et al. on kink states. Passages behind C-001, C-003, C-005 and C-007 were reread. C-007 proves its Fermi-point result for one-band systems; its use here is by analogy and is backed by the recomputation.

## 2. Numbers

Recomputed with new code written in this phase (not part of this folder), from Eq. (1), P = (I + H(k)/E_occ)/2, k = 2πm/L, and eigenvalues of the LA-cell block.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| Topic 2, W = 1/2, t3 = 0, cut 0 and π | ξ 0.247/0.753, 0.357/0.643; S_A 1.17–1.36, 1.48–1.62 | same | L = 15, LA = 7; S at LA = 3–7 | yes |
| Topic 2, W = 1/2, t3 = 0.5 t2 | 0.233/0.767; 0.111, 0.352, 0.648, 0.889 | same | L = 21, LA = 10 | yes |
| Topic 2, W = 3/2 | 0.242, 0.50, 0.50, 0.758; 0.367, 0.50 ± 0.02i, 0.633 | same | L = 21, LA = 10 | yes |
| C-04 | 0.498/0.502; 0.50002/0.49998 at L = 201 | same | LA = 10; LA = 100 | yes |
| D-02, large size | 0.333 in all three cases | 0.329–0.334 | fit against ln[(L/π) sin(πLA/L)], L = 201, 401, two windows | approximately; wording changed |
| D-02, paper sizes | theory 0.37, 0.35, 0.33 | 0.365, 0.349, 0.333 | LA = 3–7 or 3–10 | yes |
| D-02, plot values | 0.36 (t3 = 0) | 0.360; rms 0.002 (log), 0.003 (1/LA) | values 1.15, 1.23, 1.29, 1.32, 1.34 | yes |
| D-03, E-02, C-02, C-05 | Hermitian 0.334, 0.41; 0.265/0.735; 0.201, 0.495, 0.505, 0.799 | 0.334, 0.405; same | γ = 0 | yes |
| A-05, topic 1 | t2 < 2.2 × 10³ s⁻¹, C0 > 0.9 µF | 2182 s⁻¹, 0.92 µF | π/(3.0 × 0.48 ms); 1/(t2 × 500 Ω) | yes |

The topological step was also checked: half-integer W = (w+ − w−)/2 means w+ + w− is odd, so E = ±√(q+q−) cannot be chosen continuously and periodically. With no exceptional point on the real k axis, any one-state-per-momentum filling has an odd number of jumps. It does not force one jump: a three-jump filling gives slope about 1.0.

## 3. Quotations

All 22 claim texts were compared with the paper. 20 matched mechanically. D-03 and E-04 did not, because of page breaks; both were checked by hand and are verbatim. Five locations were wrong (A-03, C-03, C-05, D-02, D-03) and were corrected.

## 4. Consistency

No claim differed between its scrutiny block and the synthesis table before the changes below. `claims.json` was built from the registry and the blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-04 (Partially Supported, Major) | The paper says the entanglement is reconstructed from voltage dynamics and states the filling rule; its conclusions concern scaling and midgap count, which hold under that rule, and a logarithm appears under any one-state-per-momentum filling | no | verdict raised to Supported; Major removed; filling dependence kept as a Minor point in synthesis section 4 | Abstract ("By reconstructing the time-evolution operator from measured voltage dynamics"); p. 4, Eq. (5) paragraph (filling rule) and after Eq. (6) ("corresponding fermionic Gaussian states"); p. 5 repeats the reconstruction next to "experimentally observed". The conclusions survive because the half-integer winding forces a jump, and the continuity rule, the minimal choice, gives one |
| E-01 (Partially Supported, Major, blocked by D-04) | "Can extend" is an existence statement, shown by the model and its circuit | no | verdict raised to Supported; block removed | p. 4 (filling rule); p. 5 (conclusion); same reason as D-04 |

The rubric does not allow a headline claim judged Partially Supported to be Minor, and on the severity tests alone the gap leaves every conclusion standing. The narrower statement offered before (reconstructed matrix under a stated filling) is what the paper describes, so the verdict became Supported.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Major finding repeated a limitation the paper states, with conclusions that stand | see section 5 | group_D, group_E, 05, 06, claims.json | D-04, E-01 | yes |
| 2 | Filling dependence did not say that the coefficient depends on the number of jumps, or that the π cut equals Re E < 0 | added | 05, 06, group_D | D-04, E-01 | no |
| 3 | "Point-gap ground states are not uniquely defined" was stronger than the source wording | now "it is not clear which state to use" | group_D, 05, 06 | D-04 | no |
| 4 | Large-size slope given as exactly 0.333 | given as a range | group_D | D-02 | no |
| 5 | Five claim locations and one page reference wrong | corrected | 00, 02, claims.json | A-03, C-03, C-05, D-02, D-03 | no |
| 6 | C-005 now used in D-04 | use and quotation updated | citations.json | D-04 | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-010 (ref. [22]); only the note on what [22] is cited for. C-05 rests on recomputation and C-001.
