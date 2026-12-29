# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-009 | Zhang et al. 2022 (ref. 36) | metadata | could not open | — | stays unverified; A-02 rests on Fig. 1d, not on it |
| C-010 | Zhang et al. 2024 (ref. 35) | metadata | could not open | — | stays unverified; no finding rests on it |
| C-012 to C-015 | refs 22–24, 39 | metadata | could not open (not opened) | — | D-03, D-06 stay Cannot Evaluate |
| C-016 | Clarke and Braginski (ref. 19) | none | could not open (not opened) | — | D-06 stays Cannot Evaluate |

Valid: C-001 to C-008, C-017 (9 sources). The recorded quotations of C-001 to C-008 were matched mechanically against the downloaded arXiv texts, ignoring case, spacing and punctuation. Records were looked up with `verify_citations.py`. C-001 gave a year mismatch only because the reference text had no year; the reference was completed from the record. C-017 (the published abstract) was cited without a table entry and has been added. C-008 was correct as a source, but its quotation did not bear on the fabrication statement and was replaced.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-13 sums | 1.43 A, 1.26 A; 1.56 A, 1.37 A; no dip beyond 0.70 µm | same | g(x) = exp(−4 ln2 x²/0.82²); 2σ = 2×0.82/2.355 = 0.696 µm | yes |
| C-01 Fig. 4d | period 276 nm; mean −23.1; −26.2 to −20.1; 2.3 mT; 1.5 mT rms | same | reran the pixel script; 124.1 px of 495 px = 1.1 µm (assumed); dark runs below the mean are 130–160 nm | yes |
| C-01, methods strip estimate | perturbation 0.02–0.15 mT (also 0.01–0.1); d = 20 nm gives 0.5 mT | B0w/Λ = 0.024–0.15 mT; 280 nm fundamental 0.007–0.046 mT at the surface, 0.0005–0.003 mT at 122 nm; d = 20 nm gives 0.01 mT | K = −2B0x/(µ0Λ), Fourier component over a 280 nm period, (µ0/2)K1 e^(−kz) | no: the factor B0w/Λ omitted the geometry and height factors |
| C-01, C-02 decay | 0.065 | 0.0647 | e^(−2π×122/280) | yes |
| Methods, pixel scatter | about 100 times | about 150 times | 1.5 mT / 10 µT | no |
| A-06 inset slope | 25–35 mV/T ("consistent") | 11–19 mV/T at zero; about 26 at most | blue-curve pixels of the embedded figure against its axis ticks | no |
| A-01 inset | minimum −0.019 T, 0.2 mV; 0.3 mV at zero; flat 1.45 mV | −0.020 T, 0.20 mV; 0.30; 1.45 | same pixels | yes |
| A-07 | 100 nT, 2.4 µT; floor bound 80 nT | arithmetic agrees, given 33 mV/T | 3.3/33; 80/33; sqrt(3.3² − 2²)/33 | yes, but see A-06 |
| B-02, methods monopole | 0.57 µm; 2.3 mT; factor 2.3 | 0.575 µm; 2.34 mT; 2.27 | 1.533×375 nm; Φ0/(2πz²) | yes |
| B-05, B-07, A-08 | slopes 2.4, 2.2; mean 140 nm; ratio 24 | same | from Fig. 2c readings | yes |

## 3. Quotations

All 33 claim texts were run through `build_claims.py --paper`: 31 matched exactly; A-01 matched ignoring numbers and symbols (a page number breaks the sentence); A-03 was not matched only because "non-linearity" breaks across a line. Both were checked by hand against the paper text and are verbatim.

## 4. Consistency

No claim differed between block, synthesis table and `claims.json` before the changes. `claims.json` was rebuilt from the registry and blocks. The Phase 0 headline list includes absolute field measurement, which the registry does not mark headline; a note was added (A-09 is Major under either marking, since a narrower form, field contrast, stands).

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-01 | The paper says "nearly" monotonic and images vortices on the working branch | partly | confidence High to Medium; verdict and severity kept | — |
| A-09 | Flux focusing or a remanent field shifts the local field from −10 mT; the paper mentions flux focusing (p. 7) | no | answered in the block and I-2; confidence High to Medium; kept, since no offset is measured and V(B) is two-valued within the plotted range | — |
| A-10 | Fig. 1d shows Ic changing with field up to about 0.3 T, so a lower bias would give a response | no | verdict Unsupported to Partially Supported; severity Major to Minor | Fig. 1d, p. 10: field response is plotted; the envelope appears only in one comparison sentence (p. 6), not in the abstract or Conclusion, so no conclusion changes |
| B-13 | The data do show dips; a dip is not inconsistent with being able to tell vortices apart, only the demonstration is incomplete | no | verdict Contradicted to Unsupported; severity Major to Minor | Fig. 3b, p. 12: measured dips; the resolution conclusions rest on Figs. 2 and 4 (abstract, p. 8) and do not use this statement |
| C-01 | The stripes match the wire pitch and change sign as diamagnetism would; height feedback is off (p. 9) | partly | added to the block; kept (confidence Medium) | — |
| C-02 | A visible 80 nm gap shows 80 nm resolution | yes, I-1 | none | — |
| D-01 | Vortex images alone show an effective probe | yes, narrower form stated | none | — |
| D-02 | Reference values are correctly cited | yes | none | — |
| A-06, A-07 (new) | The slope came from a finer sweep than the small inset | yes, in the blocks and I-4 | raised here; confidence Medium | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | The inset was read as agreeing with 33 mV/T; the curve pixels give a lower slope | A-06 Supported to Contradicted, Major; A-07 Supported to Partially Supported, Major, blocked by A-06; new issue I-4 | group_A, registry, 00, 05, 06 | A-06, A-07 | yes |
| 2 | Thin-strip estimate overstated the expected signal (no geometry or height factor) | Replaced with the Fourier component; the finding is stronger | group_C, 05, 06 | C-01 | no |
| 3 | Pixel-scatter ratio "about 100" | about 150 | 05, 06 | C-01 | no |
| 4 | A-10 overlooked Fig. 1d | see defence pass; D-05 no longer blocked by A-10 | group_A, group_D, 06 | A-10, D-05 | yes |
| 5 | B-13 verdict stronger than the rubric allows; 5 and 7 mT cut direction not noted | see defence pass; note added | group_B, 06 | B-13 | yes |
| 6 | B-12 said the 1–3 mT profiles fit an unchanged width; at 3 mT the closest pair dips below the sum | narrowed to 1 mT in the reasoning and synthesis | group_B, 06 | B-12 | no |
| 7 | Published abstract cited without a citation entry; C-008 quotation off the point; C-001 reference incomplete | C-017 added; quotation replaced; reference completed | citations, ref_28, 00, 06 | A-11 | no |

Final sweep: no source is marked as an error, so none remains in use.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-009 (NbN films above 1 T, A-02); C-010 (source of the nanowire sample, C-01 background); C-012 to C-014 (single-junction coupling, D-03); C-015 and C-016 (noise theory, D-06). No Contradicted verdict and no Major finding rests on any of them.
