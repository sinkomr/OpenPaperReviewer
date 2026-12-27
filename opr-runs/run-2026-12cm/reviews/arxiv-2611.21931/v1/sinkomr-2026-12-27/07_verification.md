# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

Record lookup on `citations.json`: 16 records match, 1 has no identifier (C-017, a web page).

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-017 | Ted Pella specification [36] | none | could not open | none | kept as unverified; host blocked, not retried. No Major finding rests on it |

Valid: C-001 to C-016 (16 sources).

Opened again in this phase for the Major findings and the Contradicted verdicts that use them: C-001 (abstract; full text not available), C-003 (abstract), C-004, C-005 and C-013 (arXiv versions). The others were not re-opened; their recorded quotations stand. C-005's recorded quotation concerns the binding energy, so the sentence that E-13 relies on (recoil, and homogeneous broadening above 70 K) was checked in the arXiv text and added to the citation note.

## 2. Numbers

Vector curves of Supp. Fig. 7 were read again from the PDF. The review's Eq. (1) code was read line by line (sign and prefactor of the vacuum term, angular average, one-valley Fermi energy, chemical potential, weight integration) and `fit.py` was re-run.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-06 | plotted 8.7 K curve is a 10 meV Gaussian | −18 meV: −3.94; −23 meV: −6.42 (log10) | Gaussian −3.90, −6.37; Lorentzian −1.14, −1.35 | yes |
| E-06, E-07 | Lorentzian tail is at least as large as the data | low side: yes; high side: overshoots | +11 meV: data −1.45, Gaussian −1.46, Lorentzian −0.77 | only in part (correction 1, 2) |
| E-01, E-02, E-05, synthesis I-1 | measured RP/AP 0.0025 … 0.41 | 0.002, 0.006, 0.009, 0.023, 0.065, 0.35 | 4 meV running median; the raw maxima picked noise spikes | no (correction 3) |
| synthesis I-1 | calculated 80 K ≈ 0.06 | 0.051 (εT = 26), 0.081 (24) | peak of plotted curve | no (correction 3) |
| synthesis summary | RP exceeds calculation ≥ 6 times at every temperature | 5–7 times at 50–80 K (εT = 26); about 4 (εT = 24) | 0.023/0.0038, 0.065/0.013, 0.35/0.051; with 24: 4.1, 3.7, 4.4 | no (correction 3) |
| synthesis I-1, E-02 | thermal estimate 10^-19 and 0.04 | 1×10^-19, 0.044 | 4·exp(−31/0.75), 4·exp(−31/6.89) | yes |
| C-05 | constant fit χ² ≈ 150, 5 d.o.f. | 149.4 | weighted mean 0.137 | yes |
| C-05 | scatter about ten times the bars | about five | s.d. 0.070 / median bar 0.0135 | no (correction 4) |
| C-07, synthesis I-2 | χ² ≈ 190 (weights), ≈ 170 (joint best) | 189, 166.7 | paper point n = 0.85, εT = 26; grid minimum | yes |
| C-06 | n ≈ 0.9, 0.8–1.1; εT 25.4–27.5 | 0.90, 0.79–1.14; 25.4–27.5; χ² = 7.2 | bars set to 0.070 | yes |
| C-06 | splitting slope ≈ 5 meV per 10^12 cm^-2 | 3.75 (8 K), 5.0 (90 K); 1.0 meV per meV of εT | finite differences near n = 0.85–0.9 | roughly (correction 5) |
| C-07 | model weight varies < 0.04 | 0.037 | n = 0.85, εT = 26 | yes |
| synthesis I-2 | mass choices about ±0.1 in n | m_X 0.9–1.8 moves weight 0.228→0.192 | at 8 K, n = 0.9 | yes |
| E-11 (random) | E_F 3.19–3.59 meV | 3.19, 3.59 | πħ²n/m_e | yes |
| E-10 (random) | ratio about 63 | 62.6 | 7.2×10^4 / 1.15×10^3 | yes |
| B-10 (random) | power range factor 17.7 | 17.7 | 0.265/0.015 | yes |
| C-04 (random) | means 0.18, 0.16 | 0.182, 0.164 | first and last three | yes |
| B-08 (Contradicted) | pixels below 1.625 eV | confirmed from the map image | Supp. Fig. 2c, E_min = 1.620 eV | yes |

## 3. Quotations

`build_claims.py --paper` compared all 50 claim texts: 45 exact, 5 not found (B-06, C-09, D-03, F-01, F-03). None of the five belongs to a Critical or Major finding; they were not checked by hand.

## 4. Consistency

No disagreement found between blocks, synthesis table and `claims.json` before or after the changes; `claims.json` was rebuilt with the script.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-05 | Methods and Note 4 say exactly what the bars cover | in part | none: the conclusions on n and a constant density go on to use the bars as if complete | — |
| C-06 | 0.8–0.9 is an estimate, and only the order of magnitude matters | yes | none: the abstract states the interval as a result | — |
| C-07 | the text says the weight fluctuates without strong trend | yes | none | — |
| D-01 | same transfer and anneal; several islands; nitride films are known to n-dope | yes (one stack, different release route) | none | — |
| D-02 | dielectric constants match and charged defects are the known mechanism [24] | yes | none | — |
| E-02 | slow thermalization is stated (p. 6) | now yes | answered: it covers low temperature only, the gap remains at 60–80 K | — |
| E-03 | AP line agrees near its peak over the whole series | yes | none | — |
| E-04 | features agree qualitatively | yes | none | — |
| E-05 | on the linear scale of Fig. 3 they agree within noise, and weak features are noisy | now yes | answered with a running median: 4–7 times remains | — |
| E-06 | a wording slip: the convolution was Gaussian | no | severity lowered to Minor | Supp. Fig. 7a,b at 8.7 K with its caption: the plotted curves follow the data's high-energy side with a Gaussian, so the comparison and what is drawn from it are unchanged by correcting the Methods sentence (p. 7); a Lorentzian would not fit there |
| E-07 | the line is asymmetric, so no symmetric kernel removes the low-energy excess | no | argument rewritten; severity lowered to Minor; blocked-by removed; confidence Medium | p. 6: disorder is offered as a possibility ("can be attributed") for a discrepancy the authors show; the Concluding remarks (p. 6) rest nothing on it, and the measured asymmetry (Supp. Fig. 7) shows the excess is real |
| E-08 | the RP position moves with εT and is near the calculation for 24–26 meV | now yes | answered: it does not single out a set while heights differ four times or more | — |
| E-09 | reflectance agreement corroborates independently of PL | yes | none | — |
| E-13 | the onset matches the predicted 55–60 K and theory reproduces the broadening | yes (two points; phonons and recoil not separated) | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | E-06 rated Major although correcting the kernel name leaves conclusions unchanged | Minor; moved with its figure to section 4; main problems renumbered | group_E.md, 05_methods.md, 06_synthesis.md | E-06 | no |
| 2 | E-07 argued that the Lorentzian would remove the need for a tail, ignoring the high-energy side | rewritten; Minor, Medium, not blocked | group_E.md, 06_synthesis.md | E-07 | no |
| 3 | RP/AP "measured" values were raw noise maxima; 80 K calculation and "6 times or more" overstated | running-median values and ranges by εT | group_E.md, group_B.md, 06_synthesis.md | E-01, E-02, E-04, E-05, B-11 | no |
| 4 | scatter "ten times" beyond bars | about five times the typical bar | group_C.md | C-05 | no |
| 5 | slope quoted as 5 meV per 10^12 cm^-2 | 4–5 | group_C.md, 06_synthesis.md | C-06 | no |
| 6 | E-08 did not weigh the RP positions | added | group_E.md | E-08 | no |

`claims.json` rebuilt; two citation notes extended (C-004, C-005). The E-07 registry entry still lists E-06 under Depends on.

Final sweep: no source was marked as an error, so no such source is in use.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-017, the supplier's specification (roughness and proprietary composition, as the paper reports them; background to A-02). Sources read only as abstracts or arXiv versions are marked in `citations.json`.
