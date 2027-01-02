# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

Error or could not open; `citations.json` holds the rest. For the unread sources the access level is the most reached.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-001 | Buscema et al. 2015 (arXiv:1506.00679) | full_text | error | unsupported | methods note attributed contact shading and time-constant tests to it; reattributed to the review |
| C-002 | Shahil et al. 2012 (arXiv:1201.5678) | full_text | error | unsupported | A-06 said "disorder activation"; reworded to what the source proposes |
| C-004 | Huang et al. 2017, ref. [9] | full_text | error | unsupported | E-03 range of Table 1 entries corrected |
| C-007 | George et al., ref. [6] | metadata | could not open | none | stays unverified; no finding rests on it |
| C-008 | Yang et al., ref. [3] | metadata | could not open | none | stays unverified; no finding rests on it |
| C-009 | Yaprintseva et al., ref. [10] | metadata | could not open | none | stays unverified; no finding rests on it |
| C-010, C-011, C-012 | refs. [2], [4], [5] | metadata | record check only | none | added to the table as unverified; no statement rests on them |
| C-013 | GUM (JCGM 100) | none | named without being opened | other | mention removed |

Valid: C-003, C-005 (abstract), C-006 (abstract) (3 sources). The supported statements of C-001, C-002 and C-004 were also found in the opened texts. Record lookup (`verify_citations.py`): 12 of 12 entries with an identifier match; for C-005 and C-006 the script did not find the title in the reference text, and the titles were compared by hand and agree. The abstracts of C-005 and C-006 were fetched again from OpenAlex and contain the recorded quotations.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| Extraction, C-02: net photocurrent | 6.96 to 40.4 µA | 6.93 to 40.98 µA | dot centres of Fig. 2(b) against its tick marks (y = 96, 218, 340, 462 px for 40 to 10 µA) | no, corrected |
| C-02, I-5: rise of net signal | 5.8 times | 5.9 | 40.98 / 6.93 | no, corrected |
| C-04: exponent θ | 0.97 ± 0.01 | 0.983 ± 0.012 | log-log least squares on the six re-digitised points; now equals the paper's 0.98 | no, corrected |
| E-01: R from Fig. 2(b) | 8.4 at 600 W/m²; 8.2-8.7 | 8.54; 8.29-8.69 | I / (P × 8×10⁻⁶ m²) | no, corrected; reproduces Fig. 3 |
| E-01: mean of Fig. 3 | 8.52 mA/W | 8.517 | 51.10 / 6 | yes |
| I-1, D-02: flake resistance, emf | 0.48 Ω; 3-20 µV; 0.03-0.2 K | 0.476 Ω; 3.3-19.5 µV; 0.033-0.20 K | ρL/(wt); IR; emf / 100 µV/K | yes |
| I-1: 100 Ω case | 7-40 K | 6.9-41 K | I × 100 Ω / 100 µV/K | yes after update to 7-41 |
| E-04: Johnson = shot noise | 4.0 kΩ | 3.98 kΩ | 4kT / (2eI), 300 K, 13 µA | yes |
| E-04: D* table | 1.3×10⁷ to 1.16×10⁹ | same six values | R√S / √(4kT/R_dev + 2eI) | yes |
| E-04: resistance needed for 10⁹ | "some 10^4 times" the flake | 9.0 kΩ, 1.9×10⁴ times | solve the same formula | yes; wording made explicit |
| D-04: dark currents | 12.8, 15.1, 16.4, 17.6, 16.9, 13.8 µA | 12.7, 15.1, 16.4, 17.6, 16.9, 13.8 | I = S R² / (2e D²) | yes |
| B-03: sheet conductance, layers | 4.2 S, 1.1×10⁵ e²/h, 10⁵ layers | same | t/ρ; 0.1 mm / ~1 nm | yes |
| A-01: mixing entropy | 0.56, 1.05, 0.86, 1.53 R | same | −Σx ln x per sublattice | yes |
| B-04: resistivity | 23.8 µΩ·m | 23.79 | 1/(neμ) | yes |
| A-08: S deficit | 20 %, 2.6 errors | 19.6 %, 2.6 | (12 − 9.65)/12; /7.47 % | yes |
| A-03: peak angles | 17.96, 28.72, 45.94, 42.91, 27.08, 27.23° | same | Bragg, hexagonal cell | yes |

The dark level read from Fig. 2(a) ("12-16 µA") is a plot reading; the values inverted from Fig. 3 reach 17.6 µA. No finding depends on the difference.

## 3. Quotations

All 33 claim texts were matched against `paper.txt` by `build_claims.py`: 28 exact, 4 as words only (A-03, A-04, C-04, E-04: symbols, a page break and superscripts; checked by eye against the layout text), 1 not found (A-06: a line break splits "Te-Se"; verbatim on p. 4). The p. 1 definition quoted in A-01 and the source quotations in the blocks were compared and agree.

## 4. Consistency

`claims.json` was built from the registry and blocks. The synthesis table was updated for B-03, C-02 and E-01. No other difference found. The synthesis heading of I-1 listed C-05 (Major) under "Critical" without saying so; it is now labelled.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-01 (Critical) | p. 2 says openly that TI character is assumed by analogy with [7] | yes: title, abstract and Conclusion drop the caveat | none | — |
| D-02 (Critical) | zero-bias current, linear I-V and θ≈1; a uniform flake would have little thermal gradient (C-001 says so for focused light on a uniform channel) | partly | answered: without asymmetry neither mechanism gives an emf; sentence added to D-02 | — |
| D-03 (Critical) | signal grows with photon flux | yes: absorbed heat does too | none | — |
| E-04 (Critical) | the shot-noise formula is common practice (ref. [9] uses it); device resistance may be large | yes: ref. [9] is biased; at zero bias Johnson noise must be shown small; resistance is not reported | none | — |
| E-07 (Critical) | worded cautiously ("can be considered as promising") | yes: no photovoltaic quantity is measured | none | — |
| A-01 (Major) | "high-entropy" is often used loosely for multicomponent tetradymites | yes: p. 1 definition requires one shared site | none | — |
| B-03 (Major) | nothing later uses the 2D description | no | severity lowered, Major → Minor | Abstract (p. 1) and Conclusion (pp. 5-6) describe a "thick-filmed" ~0.1 mm crystal and draw nothing from 2D or surface states, so all conclusions stand without the p. 2 sentence |
| C-02 (Major) | p. 4 defines net Iph separately from Ip; the quoted values are the current under light | partly | answered in the block; verdict and severity kept because the abstract calls the total "the photocurrent"; confidence High → Medium, as experts might weigh this differently | — |
| C-05 (Major) | p. 4 defines "ideal" only as θ=1, which the data meet | yes: θ≈1 holds for thermal signals too, so the sentence must be withdrawn or narrowed | none | — |
| E-01 (Major) | "~8.7" is approximate; Fig. 2(b) and the sample face reproduce Fig. 3; 2 % is below the cycle-to-cycle spread | no | verdict raised, Partially Supported → Supported (severity removed); confidence High → Medium | p. 5 ("weakly P-dependent and randomly scatters around average value R≈8.7 mA/W"), Fig. 3, Fig. 2(b), p. 2 dimensions: the six values lie at 8.3-8.7 and the conclusion survives; the mean (8.5), missing uncertainty and single device are a note |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Fig. 2(b) values read low by up to 0.6 µA | 6.9-41.0 µA, ratio 5.9, signal 7-41 µA | 00, 03 C, 03 D, 06 | C-02, D-01, D-02 | no |
| 2 | θ = 0.97 from those values | 0.98 | 03 C, 03 D, 03 E, 06 | C-04, D-03, E-02 | no |
| 3 | R from Fig. 2(b) given as 8.2-8.7; area called assumed | 8.3-8.7, reproduces Fig. 3 | 03 E, 06 | E-01 | yes (with item 8) |
| 4 | C-001 credited with tests it does not describe | reattributed | 05 | D-02 | no |
| 5 | C-002 "disorder activation" | symmetry-breaking activation in thin films | 03 A | A-06 | no |
| 6 | Ref. [9] Table 1 lower bound 0.22 A/W | 3×10⁻⁵ A/W | 03 E | E-03 | no |
| 7 | B-03 rated Major | Minor | 03 B, 06 | B-03 | severity only |
| 8 | E-01 Partially Supported, Major | Supported | 03 E, 06 (I-5, §2, §4, §9, App. A) | E-01 | yes |
| 9 | C-02 confidence High | Medium | 03 C, 06 | C-02 | confidence only |
| 10 | GUM named unopened | removed | 05 | none | no |
| 11 | X-ray line energies unlabelled in synthesis | marked "from memory" | 06 | A-08 | no |
| 12 | Refs. [2], [4], [5] and GUM absent from the citations table | C-010 to C-013 added | citations.json, 06 App. B | none | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error for the statement that was in error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: refs. [3] (C-008), [6] (C-007) and [10] (C-009) were not read, so what the paper cites them for (TI photodetector values, HEA properties, HEA thermoelectrics) is unjudged; refs. [2], [4], [5] (C-010 to C-012) were checked as records only. No Critical or Major finding and no Contradicted verdict rests on any of them. Ref. [7] and ref. [8] were read as abstracts only.
