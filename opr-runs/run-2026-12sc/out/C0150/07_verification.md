# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009, C-010, C-011 (11 sources).

- The record lookup reports a year mismatch for C-001 only: the arXiv record is 2000, the reference gives the 2001 journal year. Not an error.
- C-011 was added: the synthesis relied on the registry record for Phys. Rev. B 40, 182, which had no entry. Record and abstract opened.
- C-002 and C-008 are valid sources, but one sentence about each went beyond them (section 6).
- Supporting passages were re-read in the downloaded preprints for C-001 to C-010. Published journal versions were not opened.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-01, I-1 mean-square fluctuation | 2.4, 5.6 rad²; depletion 0.40, 0.93 | same | T/0.5 at 1.2, 2.8 K; divided by 6 | yes |
| D-01 line reaches zero | 3.0 K | 3.0 K | 6 × 0.5 | yes |
| D-01 XY ordering | 1.1 K | 1.10 K | 0.5 / 0.454165 | yes |
| D-01 I′_c ratios | 0.80, 0.53, 0.21 | 0.80, 0.53, 0.21 | (1.08, 0.71, 0.28)/1.35, Fig. 2c | yes |
| D-01, I-1 n_s ratios | 0.66, 0.39, 0.22 | 0.66, 0.39, 0.18 | pixel reading of Fig. 3c: 2.44, 1.41, 0.67 ×10²³ at 1.5, 2.1, 2.6 K over 3.66; 0.22 was the 2.5 K value | **no, corrected** |
| D-03 ρ_s/k_B, a | 8.1×10⁷ K/m, 6.2 nm | 8.06×10⁷, 6.2 nm | ħ²/(4µ0e²λ²k_B); 0.5/ρ_s | yes |
| D-03 J at grain cutoff | 4 to 16 K; 10 % to 3 %; 9 to 35 K | same | ρ_s d, d = 50 to 200 nm; 2.5/6J; 2.20 J | yes |
| D-03 grain/cutoff ratio | 10 to 80 | 8 to 82 | 50/6.1, 500/6.1 | **no, corrected** |
| D-05 | 0.72, 0.81 K | 0.72, 0.81 K | ρ_s × 8.9 nm, 10 nm | yes |
| D-08 | 0.78 | 0.78 | 3.74/4.8 | yes |
| D-09 | 2.42 K, 0.817; 0.91 to 0.63 | same | 1.1²/0.5; 1 − T/(12J) at T = 1.1, 0.55, 2.2 | yes |
| D-02 refit | n_s0 ≈ 4.8, J ≈ 0.5 K | 4.81, 0.50 K | line through 2.41 (1.5 K) and 0.81 (2.5 K) | yes |
| B-01 γT | 63 K | 63 K | 140×0.45, 70×0.9, 42×1.5 | yes |
| B-04 | factor about 60 | 62 | 31/0.5 | yes |
| E-02 | n_s 4 to 5 times; T_c 20 to 25 % higher | 4.1, 5.2; 20 %, 23 % | 15, 19 over 3.66; 3.6, 3.7 over 3.0 | yes |
| A-02, §2 (random) | 14 to 50 times | 14 to 57 | (8.8/2.34)², (8.8/1.16)² | **no, corrected** |
| B-03 (random) | 1.3 µA, N ≈ 1200 | 1.32 µA, 1170 | γek_BT/ħ; 1.55 mA/I_c0 | yes |
| D-04 (random) | 9.0 nm | 8.96 nm | (Φ0/2πH_c2)^½ | yes |
| C-02 (random) | 3.65×10²³ | 3.65×10²³ | m_e/(µ0e²λ²) | yes |

## 3. Quotations

The claim check found 9 claim texts exactly, 1 as words only and 26 not mechanically. The claim texts of all Critical and Major claims (B-01, B-04, D-01, D-02, D-03, D-05, D-07, D-08, D-09, E-01, E-02, E-03, E-05) were compared by hand with `paper.txt` and are verbatim apart from symbol rendering. Two locations were wrong: D-01 gave p. 6 and D-07 gave the Abstract, where the quoted words do not appear.

Not matched mechanically and not checked by hand (Supported or Minor): A-04 to A-09, B-03, C-01, C-02, C-04 to C-07, D-04, D-06, D-10, E-04. C-03 matched as words only.

## 4. Consistency

`claims.json` was rebuilt from the registry and the blocks. No difference in verdict, severity or confidence was found between the scrutiny blocks, the synthesis table and `claims.json`. Each Critical or Major claim is in exactly one synthesis issue heading. Section 3.1 also holds D-02 (Major), grouped with the Critical claims of the same issue.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-01 (Critical) | A linear n_s is the known thermal signature; couplings are broadly distributed, so a uniform XY estimate does not apply | yes, I-1: a broad distribution also removes the uniform formula used | none | — |
| D-02 | The fit is what it is and reproduces | yes, D-02 | none | — |
| D-03 | a is comparable to ξ, a natural cutoff | yes: the film is described as junctions between 50 to 500 nm grains | none | — |
| D-05 | λ(0) alone shows the stiffness is very small | yes: per unit length, not in kelvin | none | — |
| D-07 (Critical) | Dissipative quantum fluctuations predict T², and the paper cites theory and a consistency check | yes: D-06, D-07, D-09. The T² observation stands separately as C-06; the attribution does not follow from the form | none | — |
| D-08 | The ratio of intercepts is simply measured | yes, D-08 | none | — |
| D-09 | The paper says E_c cannot be estimated independently and offers only a consistency check (p. 6) | partly: the paper still calls the agreement remarkably close and relies on it | none; Major kept because it is offered as support for the quantum reading | — |
| B-01 | The text says AH captures the low-voltage rounding (p. 5) | yes; the Abstract states it of transport properties generally | none | — |
| B-04 | Current naturally probes the strongest paths | yes: no calculation for a factor of about 60 | none | — |
| E-01 (Critical) | Both predicted forms are seen | yes, I-1 and I-2 | none | — |
| E-02 (Critical) | Very low stiffness makes phase fluctuations unavoidable | yes: depends on the cutoff, and T_c does not follow n_s across films | none | — |
| E-03 | The other films, more strongly coupled, behave differently (p. 6) | yes: their coupling is not measured | none | — |
| E-05 | The claim is only that the system is suited to study | yes: one film of three shows the form | none | — |

No severity was changed.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | n_s ratio at 2.6 K given as 0.22 (the 2.5 K value) | 0.18; reference temperature of the ratios stated | group_D.md, 06_synthesis.md | D-01 | no: the comparison with I′_c stays a lead |
| 2 | D-01 said Mondal et al. used the exponential form for the linear behaviour and that the failure followed from it | The exponential is their T = 0 suppression; their objection was the high crossover scale (about 75 K) | group_D.md, ref_5.md | D-01 | no |
| 3 | "14 to 50 times" | "about 14 to 57 times" | group_A.md, 06_synthesis.md | A-02 | no |
| 4 | "10 to 80 times smaller" | "8 to 80" | group_D.md, claims.json | D-03 | no |
| 5 | Oripov et al. said to attribute large λ to weak coupling | They offer Josephson screening as a possible explanation | group_A.md | A-02 | no |
| 6 | AH fit range "0.2 to 0.7 mV"; fits in Fig. 2b reach 1 mV | "0.2 to 1 mV" | group_B.md | B-01 | no |
| 7 | Locations of D-01 and D-07 | Abstract; Fig. 3 caption, p. 12 | 02_claims_registry.md, group_D.md, claims.json | D-01, D-07 | no |
| 8 | Registry record relied on without a citations entry | C-011 added | citations.json, 06_synthesis.md | — | no |
| 9 | Garbled note on C-001; doubled "et al." in Appendix B | Rewritten | citations.json, 06_synthesis.md | — | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Published journal versions were not opened where a preprint was read. Paper references named in the synthesis as not read (Raychaudhuri and Dutta, Ambegaokar and Halperin, Tinkham) carry no finding.
