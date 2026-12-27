# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| none | | | | | |

Valid: C-001 to C-023 (23 sources).

How checked: all 23 records matched in Crossref or arXiv (lookup script, run from a scratch copy with a generic User-Agent; the titles of C-008 and C-013 were compared by hand). The full-text quotations (C-001 to C-004, C-014 to C-019) were found in the files fetched earlier in this run, after the statements attached to them were also read there. The abstract quotations (the other 13) were found in abstracts fetched again in this phase. C-002 was read as the arXiv preprint. Three table entries were tidied without changing any finding: a truncated quotation (C-003), a shortened title (C-013), and trailing colons in `used_for`. Phase 1 also notes the records of a few of the paper's own references ([6], [14], [18], [23]); these are record checks, not sources any verdict relies on.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-06, I-1 | 399 nm | 398.7 nm | 10^7/1326 − 10^7/1400 | yes |
| D-06, I-1 | 574.8 and 572.4 nm | 574.81, 572.37 nm | 10^7/(18797 − 1400), 10^7/(18797 − 1326) | yes |
| D-05, I-2 | 0.47 cm^-1; about 80 times | 0.467 cm^-1; 79 | 2 × 5.788e-5 eV/T × 0.5 T; 74/(2 × 0.467) | yes |
| E-01 | 3.8 meV; 15 000 times | 3.85 meV; 14 800 | 4.136e-15 × 0.93e12; /2.6e-7 | yes |
| E-04, I-3 | 3.0e-7 eV | 2.96e-7 eV | 2π × 2.8e6 × 4.3e-15 × 5.2 × 400/532 | yes |
| E-04 | 2.9e-4 and 4.5e-5 eV | 2.85e-4, 4.53e-5 eV | γ × 1000 with h = 4.136e-15, with and without 2π | yes |
| E-06, I-3 | 13 000 times | 12 700 to 13 000 | 3.8e-3 / 3.0e-7 | yes |
| E-03 | h 4% high | 3.97% | 4.3/4.1357 | yes |
| E-05 | 10 MeV; more than 13 orders | 10 MeV; 13.5 | log10(1e7/3e-7) | yes |
| F-05, I-4 | about 5%; 3000 times | 5.3%; 2980 | 74/1400; 1400/0.47 | yes |
| F-01 | 4e-13; 2e-9 | 3.9e-13; 2.1e-9 | exp(−200/7); exp(−20) | yes |
| A-06 | Fe/Ni about 0.03 against 0.002 | 0.029; 0.0022 | stated densities and thicknesses; 0.1/46.1 | yes |
| D-01 | 80 to 130 cm^-1 low | 83 to 129 | 631, 809, 1001 against C-014 and C-015 | yes |
| A-07 (Fig. 1d, re-read) | 59.06 ± 0.12 px, 52 Oe | 59.06 and 59.09 ± 0.09 px, 51.9 Oe | 41 heights on each branch | yes |
| C-02, C-04 (Fig. 3a, re-read) | shift 0.45 μm, r = 0.999 | 0.43 μm, r = 0.997 to 0.998 | rigid-shift correlation, whole window | no; corrected |
| C-02 (Fig. 3a) | 0.41 to 0.45 μm, r 0.88 to 0.89 in the far windows | 0.41 to 0.45 μm, 0.88 to 0.89 | straight line removed | yes; but with a running mean removed no single shift stands out; text narrowed |
| C-03 (Fig. 3b, re-read) | rms 0.8 nm | 0.8 nm (1.2 to 1.3 nm with cruder dot centres) | line through 20 dot centres | yes |
| D-05, I-2 (Fig. 4, re-read) | r 0.74 to 0.80; at most 0.27 elsewhere; 0.2 unshifted | 0.73 to 0.81; at most 0.38; at most 0.17 | 1850–2380 and 1900–2380 cm^-1, running mean removed, 5 and 9 points | main result yes; bounds corrected |
| D-05 (Fig. 4b) | dashed lines 80 ± 5 cm^-1 apart | 83 cm^-1 | dashed-line columns | yes |

## 3. Quotations

All 44 claim texts were matched against the paper's unformatted text. 41 matched exactly. B-04, C-01 and D-03 did not, only because of hyphenation at line breaks; all three are verbatim by hand check. Locations were checked by PDF page: B-01 gave p. 6 for the Fig. 2 caption, which is on p. 5 (corrected, with the same slip in the extraction's figure list).

## 4. Consistency

After correction, verdict, severity, confidence and tier agree for all 44 claims between the scrutiny blocks, the synthesis table and `claims.json` (built from the blocks).

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-02 | A mid-infrared photodiode recorded the spectra (pp. 4–5) | yes: no source at those wavelengths is described | baseline evidence narrowed | — |
| C-03 | A fit can locate a broad peak very precisely; the plateau shows a real saturation | partly | caveat added to the block | — |
| C-04 | Figs. 3a and 3b give the same number | yes | shift corrected to 0.43 μm | — |
| C-06 | Two techniques agree | yes, D-05 and D-06 | none | — |
| D-05 | A field can change exchange through magnetostriction, so the Zeeman bound does not apply | partly | answered: none proposed or estimated, and the shared noise remains | — |
| D-08 | Only the 2M region moves, which excludes an axis offset | yes, in the block | none | — |
| E-04 | Sign and unit typos | yes | none | — |
| E-05 | Dropped minus signs | yes | none | — |
| E-06 | With γ in MHz/Oe the value is 0.3 meV, near NiO's zone-centre energies | partly: the block called the splitting the smallest magnon scale, which the 0.14 THz mode is not | wording fixed, reply answered, confidence High to Medium; verdict kept, since the paper compares with the splitting (p. 5) | — |
| F-02 | The thickness estimate excludes Py spin currents | yes: that is F-01, not the origin of an established effect | none | — |
| F-05 | Figs. 3 and 4 show the control directly | yes | none | — |
| A-07 | Loop shapes can be alike; the shift is what is claimed | yes: two samples agreeing to 0.1 pixel is not shown to be two measurements | none; kept Major, as it is the paper's only direct evidence of antiferromagnetic order in its films | — |
| C-05 | The effect saturates at 5 kOe, which drift would not do | no | answered in the block; confidence High to Medium | — |
| C-08 | The text only "suggests" the analogy | no | severity lowered, Major to Minor | p. 6 words it as a suggestion; the Abstract and Summary (p. 9) do not use it, so every conclusion stands without it |
| D-06 | 400 nm is the wavelength equivalent of 74 cm^-1, and Fig. 3 was measured in the mid-infrared | partly | verdict lowered, Contradicted to Unsupported; confidence High to Medium; severity Major kept | pp. 4–5 (mid-infrared photodiode) and p. 8: the conversion is arithmetically right, so nothing is inconsistent with it; the independence of Fig. 3 is what is not shown |
| E-01 | A typo in the exponent | yes: no sign change gives 3.8 meV | none | — |
| E-02 | Kilo-oersted printed for oersted | yes: the energy analysis still has to be redone | none | — |
| E-07 | A larger shift means a stronger interaction | yes: no model is given | none | — |
| F-03 | p. 5 argues that the magnons are generated within NiO | yes: no current is measured | none | — |
| F-04 | p. 5 and Fig. 2b give the non-degeneracy | yes: no link to the shift | none | — |
| F-06 | It is only a prospect | yes: it rests on F-05 | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-06 called a correct unit conversion contradicted | Unsupported: agreement with Fig. 3 is not independent | group_D, synthesis, claims.json | D-06 | yes |
| 2 | C-08 severity overstated | Minor; moved to the minor list | group_C, synthesis, claims.json | C-08 | no (severity) |
| 3 | Fig. 3a shift and correlation slightly off; noise-level match implied | 0.43 μm, 0.998; only broad undulations said to move | extraction, group_C, methods, synthesis | C-02, C-04 | no |
| 4 | Fig. 4 correlation bounds too tight | at most about 0.4 elsewhere, below 0.2 unshifted | group_D, methods, synthesis | D-05 | no |
| 5 | Saturation argument not answered | answered; confidence Medium | group_C, synthesis | C-05 | no |
| 6 | "Smallest magnon scale" wrong in E-06; γ-corrected reading not discussed | wording fixed, reading discussed, confidence Medium | group_E, synthesis | E-06 | no |
| 7 | Magnetostriction not considered | one sentence added | group_D | D-05 | no |
| 8 | Fig. 2 page wrong | p. 5 | registry, extraction | B-01 | no |
| 9 | Scatter "under 1 nm" overstated as a bound; C-03 argument stated too strongly | "about 1 nm"; caveat added | group_C, methods, synthesis | C-03 | no |
| 10 | Draft citation statuses and verification line | all confirmed; line set to all | citations.json, synthesis, run.json | — | no |

Final sweep: no source was marked as an error, so none is in use.

Not rechecked in this phase: the arXiv notice status; the search for other reports of such a shift; the statements the review marks as recollection or assumption (NiO powder intensities, densities); and the agreement between the two zero-field Raman traces.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Thirteen sources were read only as abstracts, as marked in `citations.json`.
