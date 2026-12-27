# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source was found in error or could not be opened.

Valid: C-001 to C-011 (11 sources). `verify_citations.py` on `citations.json`: 11 records match by DOI. It did not find the title in the reference text for C-004, C-008 and C-011; compared by hand with the returned records, they agree. Each recorded quotation was found in the downloaded arXiv text of its source. C-001, C-005 and C-011, which carry the Major findings and the F-03 verdict, were searched again for the specific statements attached to them; C-002, C-003, C-006 and C-007 were also searched for some of theirs. All were read as arXiv versions; published versions were not opened.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-05 splitting from Fig. 2d | 9.0, 8.2, 8.6 meV | about 9.3, 8.2, 8.7 meV | peaks re-read from a 400 dpi render | yes, within reading precision |
| A-05 from the dipole | 7.9-8.6 meV | 7.9-8.6 | 2 x (0.36-0.39 nm) x 11 mV/nm | yes |
| D-10 level at E(iii-iv) = 0.090 | +40 meV above XL | 40.4 | -17.2 + 0.64 x 90 | yes, but 0.090 is valence alignment, not where IXμ+ = IXμ− (correction 1) |
| D-11 crossing field | 0.052 (0.046-0.064) V/nm | 0.052 (0.046-0.064) | 0.027 + 16/(0.85 to 0.43 nm) meV | yes |
| D-01 XL shifts from Eq. (1) | -0.25, -1.7, +1.8, +0.7 meV | -0.25, -1.72, +1.80, +0.64 | diagonalization of the two-level matrix | last value corrected to +0.6 |
| D-07 | 0.027 V/nm | 0.0272 | 17.4/640 | yes |
| Methods, domain size | about 38 nm | 37.6 nm | 0.328 nm / (0.5 degree in radians) | yes |
| F-03 spread | "tenfold" | 0.30/0.03 = 10 only if the field conventions agree | ref. 6 uses gate voltage over BN thickness | wording removed (correction 2) |

## 3. Quotations

All 47 claim texts were matched mechanically against `paper_raw.txt`: 41 exact, 2 as words only (C-03, D-04), 4 not found (B-04, C-04, D-08, D-11). The six unmatched texts were compared by hand; they differ only where symbols, superscripts or line breaks defeat the match. No claim behind a Critical or Major finding was among them.

## 4. Consistency

Verdict, severity, confidence and tier agree for all 47 claims between the scrutiny blocks, the synthesis appendix and `claims.json`, which was rebuilt with `build_claims.py --write` after the block changes.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-06 | Band alignment changes with stacking, 532 nm is near the C resonance (ref. 52), the hysteresis follows the interlayer field and the phonon frequencies do not change (p. 9), so a resonance shift is the natural reading | yes, in E-06 and I-1: none of these measures a shift of the resonance, and other changes give the same single-wavelength amplitudes | none; Major kept, since the stated mechanism must be weakened to a hypothesis while E-05 stands | — |
| F-03 | The values are what was measured; the paper reports threshold variation (p. 6) and asks what controls the coercive field and its variability (p. 10). Ref. 6's 0.30 V/nm device is its exception, and uses another field convention | partly | answered with evidence: ref. 6's other devices and convention added to F-03 and I-2; verdict and Major kept, since the caveat does not withdraw the material comparison, which is stated as a conclusion | — |
| F-04 | The sentence only says that a low threshold, as observed here, is useful | yes, in F-04: a low threshold in this device is what holds | none; Major kept, since the implication must be narrowed to this device | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-10 took the IXμ+ = IXμ− condition to be at E(iii-iv); the paper treats it before the valence-alignment stage | Block rewritten with the range of fields for which the statement would hold and an estimate of the crossing field; the extrapolation is stated | `03_scrutiny/group_D.md`, `06_synthesis.md`, `claims.json` | D-10 | No; confidence High to Medium |
| 2 | F-03 said field conventions could not remove a "tenfold spread" | Wording removed; ref. 6's convention and its smaller coercive fields in other devices, and the paper's p. 10 caveat, added | `03_scrutiny/group_F.md`, `06_synthesis.md` | F-03, F-04 | No |
| 3 | D-11 did not say that the paper notes the field difference itself | Added | `03_scrutiny/group_D.md` | D-11 | No |
| 4 | D-01 gave +0.7 meV for an evaluated shift of 0.64 meV | +0.6 meV | `03_scrutiny/group_D.md` | D-01 | No |
| 5 | Methods Topic 5 stated device spread of coercive fields as established in general | "Reported" added | `05_methods.md` | — | No |

Final sweep: no source was marked as an error, so none remains in use.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. All sources were read as arXiv preprints, as the limits of the review say.
