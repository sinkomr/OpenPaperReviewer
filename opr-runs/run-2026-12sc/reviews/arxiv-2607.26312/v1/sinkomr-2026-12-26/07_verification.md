# Verification log

Done in a fresh context: yes
Web access: yes (restricted by the session's network policy)

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-007 | [15] US20250015780A1 | none | could not open | - | stays unverified; no verdict rests on it |
| C-009 | US 3,866,154 | none | could not open | - | sentence removed from Phase 1; status removed |
| C-010 | US 4,434,481 | none | could not open | - | sentence removed from Phase 1; status removed |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-008 (7 sources). Records of these match by DOI or arXiv id. Quotations of C-001, C-002, C-003 and C-008 were matched against the downloaded arXiv texts; the C-006 abstract was fetched again from OpenAlex. C-004 and C-005 rest on the quotations recorded in Phase 4 (Minor findings only).

One wrong internal pointer was found: checklist item P-8 cited "C-007 (GUM)", but C-007 is the patent and no GUM document was opened. It now reads "Unverified judgement".

## 2. Numbers

Curves of Fig. 5 were digitized again, independently, from a 600 dpi raster. Figs. 4 and 6 were rechecked on the embedded images and the vector data.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-01, I-5 | power sum >1 on 14 %, max 1.76 | 13 %, max 1.62 (raster); 14 %, 1.76 (vector) | 10^(S11/10)+10^(S21/10); unchanged if the two curves were swapped | yes, within line width |
| D-01 | S11 max +1.4 dB; S21 +0.1 dB | +1.41; -0.6 (raster, sharp peak averaged over line width) | pixel trace | yes |
| Fig. 5 curve identity | (b) S11, (c) S21 | same | panel axis labels; the caption's second "(b)" means (c) | yes |
| D-03 | S21 at 2.05, 5.26, 9.09 GHz: -31, -44, -33 dB | -32.6, -44.1, -31.1 | raster | yes, within 2 dB |
| D-04 | strongest S21 peaks 3.14, 8.13, 11.99; nothing spaced about 3 GHz | peaks also at 5.56 and 10.66 GHz; 2.4-2.6 GHz spacing from 3.14 to 10.66 | peak search by prominence | **no**: corrected |
| A-01 | pitch 0.52 um | 0.516 um | 62.7 px Fourier period; 2 um bar = 243 image px | yes |
| A-01 | axial velocity 1.0e4 m/s | 1.03e4 | 3e8/sqrt(550) x 0.516/640 | yes |
| C-02, C-01 | transducers 0.31 x 0.07 mm, centres 0.57 mm | 0.30-0.33 x 0.07 mm, 0.56 mm | 1 mm = 250 image px | yes |
| B-01 | frequency ratio about 31 | 30.7 | 120/3.91 | yes |
| E-02 | 99.9 % of energy in 5.3-6.2 GHz; same lines | 99.9 % in both windows; lines 5.48, 5.59, 5.93, 6.04 GHz in both; spectral correlation 0.98 | own FFT of each window; step 0.0807 ns, so Nyquist 6.2 GHz | yes |
| E-02 | frequency ratio of about 1.5 expected | not implied | 5900/4000 is a ratio of group velocities | **no**: wording corrected |
| E-03 | packet width about 37 ns | about 20 ns at half maximum | envelope of each window; 35 ns is the expected triangular base | **no**: corrected |
| F-01 | 32 mA at 50 ohm; about 4 mA at 3 kohm; -33 dBm; 47 dB | 31.6 mA; 4.1 mA; -33.1 dBm; 47 dB | I = sqrt(2P/Z); Z = (63 pH / 0.26 um) x 1.28e7 m/s = 3.1 kohm; P = I^2 Z/2 | yes; a mismatched 50 ohm source into 3 kohm still gives about 1 mA |
| C-05 | 56 pH/sq | 56 | hbar Rs / (pi 1.76 k Tc) | yes |
| E-02 | 5900 and 4000 m/s | 5880, 4000 | 500 um / 85 and 125 ns | yes |
| D-02 | Eq. A2 does not follow from A1 | confirmed | expanded the three-term model | yes |

## 3. Quotations

All 33 claim texts were matched against the paper text: 29 exactly, 2 as words only (B-03, B-04: subscripts), 2 not found (B-02, D-01: column and page breaks). All four were checked by eye against the layout text and are verbatim and correctly located.

## 4. Consistency

`claims.json` was rebuilt from the registry and blocks. The synthesis Appendix A was updated by hand for D-03, D-04, F-02 and G-03. No other difference was found.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-01 | The pitch and aperture readings are estimates and meander coupling may slow the wave | partly (other couplings noted) | none; 10 GHz versus 3.9-5.7 GHz added | - |
| B-01 | Sec. III: values scaled for mesh efficiency; physics independent of them. The model does show the meander pattern exciting a SAW | no | answered with evidence; kept Critical, since no passage justifies different source and response frequencies, and the surviving statement is IDT behaviour, not the matching principle | - |
| E-03 | Delays fit SAW velocities and the late packet width fits the transducer size | yes | none; widths corrected | - |
| G-01 | Single-pass electrical delay is only a few ns, so 87-126 ns points to acoustics | yes | none | - |
| G-02 | Sec. II.A: higher EM harmonics relax the pitch limit | yes | none | - |
| G-04 | Outlook statement | yes | none | - |
| B-04 | Fig. 3b shows a transverse higher-order pattern | yes | none | - |
| D-01 | The excess is due to drift, as disclosed | yes | none | - |
| D-03 | "A dip" means the first resonance, which does meet a transmission maximum | no | verdict Contradicted to Unsupported; Major kept | Sec. V, sentence after the claim; Fig. 5b,c near 3.3 GHz. The coincidence exists but does not confirm a SAW |
| D-04 | Transmission and Fig. 7 peaks recur at roughly 3 GHz | no | verdict Contradicted to Unsupported; Major kept | Fig. 5c (3.14, 5.56, 8.13, 10.66 GHz), App. B Fig. 7. A rough comb exists; its attribution to acoustic orders is not shown |
| D-05 | Electrical response was measured over the band | yes | none | - |
| E-02, E-04 | Velocities are typical of this platform | yes | none | - |
| E-05 | A packet at 126 ns is observed | yes | none | - |
| F-01 | 14 dBm may be a source setting with loss before the chip | yes | none | - |
| F-02 | All four Fig. 7 peaks in the VNA range match Fig. 5c | partly | severity Major to Minor | App. B Fig. 7 and Sec. V Fig. 5c: peak positions agree, so the statement survives with a caveat; separating acoustic from electrical features is carried by G-01 |
| G-03 | "Drive frequency" means the electromagnetic resonance, set by the aperture | yes (alternative noted) | confidence High to Medium | - |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-03 judged a sentence about one dip by all dips | Reply answered; verdict lowered | group_D, synthesis, claims.json | D-03 | yes |
| 2 | D-04 omitted two transmission peaks and overstated irregularity | Numbers and verdict revised | group_D, synthesis, claims.json | D-04 | yes |
| 3 | F-02 rated Major for a caveat | Minor; match of four peaks stated | group_F, synthesis, claims.json | F-02 | severity only |
| 4 | Frequency ratio inferred from group velocities | Reworded | group_E, synthesis | E-02 | no |
| 5 | Packet width given as 37 ns | 20 ns at half maximum; early packet as wide as late | group_E, synthesis | E-03 | no |
| 6 | Fig. 4 orientation not considered | Noted as open, with no verdict resting on it | group_C, synthesis | C-02, E-03 | no |
| 7 | EM resonance versus Sec. V's 9 GHz not used; a unit slip in a velocity comparison; excess location | Added or fixed | group_A, group_D, synthesis | A-01, D-01 | no |
| 8 | Unopened [29] described; dropped patents untracked; wrong C-007 pointer | Reworded; C-009, C-010 added as removed | group_G, 01, citations.json | G-04 | no |
| 9 | G-03 confidence High despite a second reading | Medium | group_G, synthesis | G-03 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as removed or unverified beyond the statement that [15] could not be opened.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-007 ([15], patent application): only the paper's statement that the concept was proposed before (G-01 literature note). Priority was not assessed.
