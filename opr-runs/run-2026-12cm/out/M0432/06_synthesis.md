# Review of "Excess noise and electron-phonon energy transfer in Au wires: Length and temperature effects"

| | |
|---|---|
| Paper | arXiv:2611.31519v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-27 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper measures current noise in Au nanowires from 0.45 to 30 µm on SiO2/Si, and one 30 µm wire on Si. The main trends hold: effective excess noise falls strongly with temperature, long wires are far below shot-noise levels, and at high bias and temperature they are much noisier than the standard electron-phonon model with a low-temperature coupling predicts. The deposited dV/dI data support that last point independently: electron temperatures from the resistance rise agree with the noise temperatures. What does not hold as written concerns what the wires are. Table 1 and the resistance data imply 13-18 Ω of unexplained series resistance, roughly half of the shortest wires, and the argument that contacts must be small does not follow. So the intrinsic Fano factors and the length dependence are not established quantitatively. The substrate comparison rests on one wire each, and the Si wire is attributed to a reference whose preprint and accepted manuscript contain no such wire. The deposited data also show an unexplained zero-bias noise temperature of 8.4 K at a 3.5 K bath in the SiO2 long wire.

**In plain language.** The paper studies how electrical noise in tiny gold wires reveals where the heat goes when current flows. The broad picture, that longer and warmer wires are less noisy than simple shot noise and that the long wires get hot, is supported. The exact numbers for the short wires and the explanation in terms of the oxide layer need more checks.

## 2. What the paper establishes

- Effective Fano factor falls with temperature in all four short wires (B-03).
- The 30 µm wires are far below shot-noise levels (C-01), and the SiO2 values reproduce from raw spectra.
- At high bias and temperature the model with Γ = 5e9 falls short by 15-35 times (C-03); resistance thermometry from the deposit confirms real heating.
- A near-literature Γ follows the Si wire at 3 K (C-04), and a 30 µm wire on SiO2 can show noise that looks like shot noise (E-03).
- Calibration is shown and reproduces to a few percent (A-01); film parameters recompute (A-06); flicker noise appears small in the long wire (A-07).
- Raw spectra, dV/dI and code are deposited, which made these checks possible.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Series resistance in the short wires (A-03, B-01, B-02, B-06)

Same-deposition pairs give 18.0 Ω (1-4, 1-12) and 13.5 Ω (3-8, 3-11) of length-independent resistance; the change of R with temperature shows about 2-8 extra squares of metal in series. The second pair is less secure because its widths differ, but wire 1-4 keeps at least 13 of its 28 Ω unexplained if the pair shares one sheet resistance. The paper argues contacts are small because several ohms would push F above 1; in fact that takes more than 12 Ω (3 Ω gives 0.322 × (28.24/25.24)² = 0.40). If 18 Ω were noiseless, F of wire 1-4 would be about 2.5, so the series part is not a simple noiseless resistor, and the noisy conductor is not just the imaged 449 nm segment. F is therefore an effective value for the two-terminal structure, and across depositions it is not monotonic in length (3-8 above 1-4 from 10 K up; 3-11 above 1-12 at 5-20 K). Resolving it needs a length series or four-probe devices.

#### I-2: Substrate comparison rests on one pair and an undocumented control (D-01, D-02, E-02, D-06)

The 2-7 times larger noise of the SiO2 wire is clear for this pair. Each substrate has one wire. Ref. [26] (preprint and accepted manuscript) reports only a short Au wire and a 30 µm YbRh2Si2 wire, not the 30 µm Au wire of 525 Ω, and the paper does not describe how the Si wire was made. No substrate thermometer was used, so bulk oxide, interface and chip heating are not separated.

#### I-3: Toy model is shown at two temperatures (D-04)

Only 5 and 30 K are shown, each with its own a(T). At 30 K the model puts 3.0 K of the rise into the phonons and 0.06 K into the electron-phonon step, so the agreement does not constrain Γ. Showing all temperatures with one thermal-conductance law would test it.

#### I-4: Novelty of the trend (E-01)

Steinbach et al. (1996) measured the length crossover of current noise in silver resistors against current and temperature; Liefrink et al. (1994) reported reduced shot noise in diffusive wires. Both were read as abstracts.

## 4. Minor and cosmetic points

- A-02: bias resistors must be 22 kΩ, not 220 kΩ.
- A-04: the long-wire excess falls about 15% from 80 to 300 kHz.
- A-05: the SiO2 long wire reads 8.4, 13.8 and 22.4 K at zero bias at 3.5, 10.1 and 20.1 K (30.9 K at 30 K); the low-resistance wires checked read close to the bath. A constant background cancels in the excess noise, and resistance thermometry argues against real heating, but the paper should show and explain it.
- A-08: wire 1-12 raw data are mostly missing from the deposit; per-figure processing settings are not recorded.
- A-09: no data above 40 K are shown.
- B-04: no χ² for the Fano fits.
- B-05: a free-F fit does not show that the electrons are non-thermal, as the paper's own Sec. V suggests.
- B-07: the promised explanation of the higher resistances is absent.
- C-02: at 20-30 K the fitted curves follow the SiO2 data closely.
- C-05: the figures give 2.1 and 6.8, not 2.5 and 9.
- C-06: exponent 4 and 6 fits are not shown.
- D-03, D-05: the interface and SiO2-conductivity arguments are not quantitative; a ratio of 1.5 in a corresponds to 8.8 in conductance G = 2T/a.
- The uniform-temperature formula on p. 7 omits k_B.

## 5. Concerns raised at intake

None (standard review; the run was automated and the question was not asked).

## 6. References

[10] supports the physics but contradicts the novelty sentence (abstract read). [11] supports the thermal forms (preprint read), and also shows the monitor-wire method the paper lacks. [13] read as abstract only; the Γ value was not seen there. [26] does not support the use for the Au control wire (preprint and accepted manuscript read; published version not opened). [38] could not be accessed.

## 7. Methods

Calibration and the model solutions are sound, and the deposit is extensive. Gaps: series resistance, zero-bias check, one device per substrate, no substrate thermometer, no goodness-of-fit, and unrecorded processing settings.

A second thermometer is available in the data. At 169 µA on the SiO2 wire:

| Bath (K) | 3.4 | 5 | 10 | 20 | 30 |
|---|---|---|---|---|---|
| T from noise (K) | 17.0 | 17.0 | 18.6 | 24.7 | 33.2 |
| T from resistance rise (K) | 18.5 | 18.6 | 19.5 | 24.7 | 32.9 |

The noise values are the bath temperature plus the excess of the plotted Fig. 8 points over 4k_B R. Adding the zero-bias excess of A-05 would raise the 3-10 K values to about 22 K, further from the resistance values. Below 10 K the resistance is nearly flat, so that column is less precise.

## 8. What would settle the open questions

1. Length series or four-probe wires from one deposition (I-1).
2. Zero-bias noise against temperature for all wires (I-2).
3. Document the origin and fabrication of the Si wire; co-fabricate several wires on both substrates with monitor thermometers (I-2).
4. Fit all temperatures with one G(T) law and report parameters with errors (I-3).

There are no Critical findings.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: F close to 1/3 in the shortest wires | established in part |
| B-02: suppressed with length | established in part |
| B-03: suppressed with temperature | established |
| C-03: model underpredicts at high bias and temperature | established |
| D-01: more severe on SiO2 | established in part |
| D-04: toy model agreement | established in part |
| D-06: interfacial conduction must be considered | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | amplifier calibration | 1 | Supported | none | High |
| A-02 | bias resistors | 1 | Contradicted | Minor | High |
| A-03 | contact resistance small | 2 | Contradicted | Major | High |
| A-04 | flat spectrum | 1 | Partially Supported | Minor | Medium |
| A-05 | zero-bias temperature | 2 | Contradicted | Minor | Medium |
| A-06 | film parameters | 1 | Supported | none | High |
| A-07 | flicker noise negligible | 1 | Supported | none | Medium |
| A-08 | data deposit | 1 | Partially Supported | Minor | High |
| A-09 | temperature range | 1 | Partially Supported | Minor | High |
| B-01 | F near 1/3 | 2 | Partially Supported | Major | Medium |
| B-02 | suppression with length | 1 | Partially Supported | Major | Medium |
| B-03 | suppression with temperature | 1 | Supported | none | High |
| B-04 | one-parameter form fits | 1 | Partially Supported | Minor | Medium |
| B-05 | non-thermal distribution | 2 | Unsupported | Minor | High |
| B-06 | several ohms would give F > 1 | 2 | Contradicted | Major | High |
| B-07 | higher resistivity explains | 1 | Contradicted | Minor | High |
| C-01 | long wires strongly suppressed | 1 | Supported | none | High |
| C-02 | model shape fails on SiO2 | 2 | Partially Supported | Minor | Medium |
| C-03 | model underpredicts at high T | 2 | Supported | none | High |
| C-04 | Si wire close to the model | 2 | Supported | none | Medium |
| C-05 | substrate ratios | 2 | Contradicted | Minor | High |
| C-06 | other exponents do not fit | 2 | Unsupported | Minor | High |
| D-01 | more severe on SiO2 | 2 | Partially Supported | Major | High |
| D-02 | difference must come from SiO2 | 2 | Partially Supported | Major | High |
| D-03 | not purely interfacial | 2 | Unsupported | Minor | Medium |
| D-04 | toy model agreement | 2 | Partially Supported | Major | High |
| D-05 | a(T) matches SiO2 conductivity | 2 | Unsupported | Minor | Medium |
| D-06 | interface must be considered | 2 | Partially Supported | Major | High |
| E-01 | trend not shown before | 2 | Contradicted | Major | Medium |
| E-02 | bare-Si wire from Ref. 26 | 1 | Unsupported | Major | Medium |
| E-03 | SiO2 can mimic shot noise | 1 | Supported | none | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Steinbach et al., PRL 76, 3806 (1996) | abstract | confirmed |
| C-002 | Liefrink et al., PRB 49, 14066 (1994) | abstract | confirmed |
| C-003 | Henny et al., PRB 59, 2871 (1999) | full_text | confirmed |
| C-004 | Chen et al., Science 382, 907 (2023), arXiv v4 and accepted manuscript | full_text | confirmed |
| C-005 | Zenodo data deposit | full_text | confirmed |
| C-006 | Henny et al., APL 71, 773 (1997) | abstract | confirmed |
| C-008 | Wellstood et al., PRB 49, 5942 (1994) | abstract | confirmed |
| C-009 | Pohl et al., RMP 74, 991 (2002) | metadata | unverified |

## Appendix C: Limits of this review

- [38] not opened (OpenAlex and arXiv searches gave no copy); [13], [10] and Liefrink et al. read as abstracts; [11] read as a preprint, [26] as preprint and accepted manuscript. The published [26] and its supplement were not opened.
- The Si-wire raw data sit in a nested archive that was not read; Si values come from Fig. 9.
- Only samples of the raw spectra were processed, with a median over 80-300 kHz; the authors' cuts were not reproduced. Long-wire points agree with the figures to about 5-10%.
- Short-wire refits used about half the bias points.
- Readings from Fig. 4(b) are ±0.005.
- The zero-bias temperatures use this review's own band median and calibration.
