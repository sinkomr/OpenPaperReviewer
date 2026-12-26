# Phase 5: Methods deep-dive

Topics are numbered M-1 to M-8; the group files refer to them by these numbers.

## Topic 1 (M-1): Biased-tip SPM as a proxy for device behaviour

**What the paper does.** Bare YHO surfaces "adjacent to" leaky or ferroelectric W electrodes are scanned with a grounded Pt-coated tip (EZ-75) while the LSMO is biased, in a bipolar sequence of increasing amplitude (Figs. 2A, 3A; Methods p. 13). Topography, current (2K, S4) and PFM (4C–D) are recorded. Not stated: scan size (≈4.5 µm read from scale bars), scan rate, pixel count, contact force, ambient and humidity, current-amplifier range, slow-scan direction, the "threshold" voltage of 2I–K, the bias for S4 and the protocol for 4B. One area per film is shown.

**What standard practice requires.** Under a biased conductive tip, ionic motion and electrochemical reactions can be activated at high field even in poor ionic conductors, and charge injection produces electrostatic artefacts in PFM [C-006]. Separating film electrochemistry from tip-specific processes needs polarity-resolved series, environment control (dry N2 or vacuum) and, for device claims, measurements on the devices themselves.

**Assessment.** Gap, in two parts. (i) Reporting: without scan rate and environment, the experiments cannot be repeated, and the charge per area (M-2) cannot be fixed. (ii) Design: the bipolar protocol mixes polarities, and the roughening onset falls in a −9 V scan (B-01), which the mechanism does not address. The open surface lets oxygen and water be exchanged with the ambient, which a W-capped device does not, so transfer to devices is an assumption (B-03, C-01). The contrast between the two films is large (≈10× in RMS at equal or harsher bias) and is the method's sound core (B-07).

**Claims affected.** B-01, B-03, B-04, B-05, B-07, C-01, C-05, E-03, E-04, E-06, F-05, F-06.

**What would close it.** Unipolar biased-scan series on fresh areas, in dry N2 and in ambient; AFM of capacitors after cycling with W removed; full scan parameters.

## Topic 2 (M-2): Faradaic charge budget for the claim that reaction electrons produce the leakage

**What the paper does.** It attributes the 30–50 nA current in Fig. 2K to the electrons released by O_O^x → ½O2 + V_O^•• + 2e′ at the LSMO/YHO interface (p. 11–12, Abstract S7).

**What standard practice requires.** A Faradaic attribution is checked against the amount of reactant available: charge Q = n F × (moles reacted), here 2 e⁻ per lattice oxygen.

**Assessment.** Gap: the current is 4 to ~5,000 times too large to be carried by lattice-oxygen reaction electrons (calculation, below).

Derivation. Available charge if all lattice oxygen in the stack under the tip reacted:
- LSMO: 3 O per pseudocubic cell, a = 0.389 nm → 3/(0.389 nm)³ = 51 O/nm³; × 30 nm = 1.53 × 10³ O/nm².
- YHO: ρ = 9.68 g/cm³, M = 210.5 g/mol → 2.77 × 10²² f.u./cm³ = 27.7 f.u./nm³ → 55 O/nm³; × 10 nm = 5.5 × 10² O/nm².
- Maximum Faradaic charge: 2 × (1.53 + 0.55) × 10³ = 4.2 × 10³ e⁻/nm².

Charge per area delivered by a moving tip. A tip of contact radius a moving at speed v dwells for a time 2a/v over a point, so one pass delivers σ = I·(2a/v)/(π a²) = 2I/(π a v) [C/m², with I in A, a in m, v in m/s]. Dividing by e = 1.602 × 10⁻¹⁹ C and by 10¹⁸ nm²/m² gives e⁻/nm².

| I (nA) | a (nm) | v (µm/s) | σ (e⁻/nm², one pass) | σ / capacity |
|---|---|---|---|---|
| 10 | 50 | 45 | 1.8 × 10⁴ | 4 |
| 10 | 25 | 10 | 1.6 × 10⁵ | 38 |
| 10 | 10 | 1 | 4.0 × 10⁶ | 950 |
| 30 | 50 | 22.5 | 1.1 × 10⁵ | 25 |
| 30 | 25 | 4.5 | 1.1 × 10⁶ | 250 |
| 30 | 10 | 1 | 1.2 × 10⁷ | 2,900 |
| 50 | 50 | 45 | 8.8 × 10⁴ | 21 |
| 50 | 25 | 4.5 | 1.8 × 10⁶ | 420 |
| 50 | 10 | 1 | 2.0 × 10⁷ | 4,800 |

v = 4.5 µm/s corresponds to a 4.5 µm line at 1 Hz (trace only), and 45 µm/s to 10 Hz, faster than c-AFM is normally run. The ratio scales as I/(a v). It is most sensitive to the unstated scan speed and contact radius, and nowhere in the swept box (one order of magnitude in v and five-fold in a) does it fall below 4. Overlapping lines (line spacing below 2a) multiply σ further. Validity: the estimate assumes the current flows through the contact area. If conduction were spread over a larger area, σ would fall in proportion, but the current streaks in Fig. 2K are narrow (one line wide), which argues against that. A Faradaic process with an unlimited outside reactant (surface water) escapes the limit, but it is not the interfacial lattice reaction the paper proposes. What would falsify this: an integrated charge per area for the strip below ~4 × 10³ e⁻/nm², i.e. scan speeds or currents far outside the box.

**Claims affected.** E-07, E-08, E-06 (alternatives).

**What would close it.** Report scan rate, pixel count and the integrated charge through the strip, and compare with the oxygen lost (EELS O-K before and after).

## Topic 3 (M-3): Height budget: sign and size of LSMO chemical expansion

**What the paper does.** It says oxidation of LSMO is "manifested experimentally as a uniform increase in the height" (p. 11–12), with Δh ≈ 2.8 nm (Fig. 4B) and Δthickness = 2.80 nm (S6).

**What standard practice requires.** Oxygen vacancies expand perovskite manganites. Ref. 25 reports virgin LSMO c′ = (384 ± 5) pm and brownmillerite (Δδ = 0.5) c′ alternating 375/445 pm, mean ≈ 410 pm, and states that vacancies "cause some lattice expansion" [C-001].

**Assessment.** Gap (calculation). Taking the expansion as linear in δ, the coefficient is (410 − 384)/384/0.5 ≈ 0.14 per unit δ. Oxidizing 30 nm of LSMO by Δδ changes its thickness by Δt ≈ −0.14 × Δδ × 30 nm:

| Δδ (oxidation) | Δt of 30 nm LSMO (nm) |
|---|---|
| 0.02 | −0.08 |
| 0.05 | −0.2 |
| 0.1 | −0.4 |
| 0.2 | −0.8 |
| 0.5 | −2.0 |

The observed +2.8 nm has the opposite sign. Matching it by LSMO alone would need a reduction of Δδ ≈ 0.7, which the falling L3/L2 rules out. The result depends on the sign of the chemical expansion, which is robust, and only weakly on the coefficient (a factor of 2 either way leaves the sign unchanged). Validity: the coefficient is for LSMO under in-situ bias in Ref. 25 and is used here only as an order of magnitude. Most of the rise therefore has to come from the ≈2 nm dark interfacial layer (S6) or from added material. Its composition is not measured.

**Claims affected.** E-03, E-04, C-01 (interpretation).

**What would close it.** EELS O-K and Hf/Mn profiles across the dark interfacial layer; c′ of LSMO measured before and after cycling on the same lamella.

## Topic 4 (M-4): Statistics and units of replication

**What the paper does.** Yields: 0/9 (leaky), 4/9 (moderate), 6/8 (best), 10/10 (optimized, "on a film"). One scanned area per film in Figs. 2–4. One lamella per sample; 9 and 6 EELS regions. No tests or intervals. The number of films per class is not stated.

**What standard practice requires.** Exact binomial intervals for small-N yields, a test between conditions, and the number of independent films per condition. P-20, P-21, P-28.

**Assessment.** Gap (calculation). Clopper–Pearson 95% intervals: 0/9: 0–34%; 4/9: 14–79%; 6/8: 35–97%; 10/10: 69–100%. Fisher exact, one-sided, optimized vs best 6/8: p = 0.18; vs moderate 4/9: p = 0.011; vs leaky 0/9: p = 1.1 × 10⁻⁵. So the optimized film differs from the leaky and moderate films but not from the best earlier film. The unit of replication for a process claim is the film, and there is one optimized film. For EELS, the variance ratio of pristine leaky to pristine ferroelectric L3/L2 (read values) is F = 9.6 (df 5, 8), one-sided p ≈ 0.003. The spread difference within the two lamellae is real, but n = 1 lamella per class.

**Claims affected.** F-03, F-04, F-06, D-08, D-10, A-06.

**What would close it.** Several films per condition from separate growth runs; yields with intervals; EELS on more than one lamella per class.

## Topic 5 (M-5): STEM-EELS processing and the L3/L2 and c-lattice quantities

**What the paper does.** Spectrum images at 300 kV, 100 meV/channel, no monochromator; power-law background; Hartree–Slater cross-sections with plural-scattering correction; an ~80 eV window; Gaussian fits for L3/L2 (p. 13), with the procedure attributed to Ref. 37. c-lattice maps from atomic-resolution HAADF (Fig. 5E, 5H).

**What standard practice requires.** Valence calibration against reference spectra processed the same way [C-002]; stated region sizes and positions; lamella thickness (t/λ); the meaning of the quoted uncertainty; scan-distortion correction and a noise estimate (e.g. on STO) for lattice maps.

**Assessment.** Gap. The text values (3.45 ± 0.22 → 2.91 ± 0.07) do not match Fig. 5D (D-04). One scanned region (R2) is an outlier (D-06). No references or valence scale are given. The mean c is identical in both samples although the mean L3/L2 differs, so c is not shown to track oxidation state (D-07, D-09). The pristine/scanned status of the c-maps is not stated, and the histograms use different binning. Sound: the white-line method is standard, and the direction of change in the ferroelectric film is consistent across 8 of 9 regions.

**Claims affected.** D-04, D-05, D-06, D-07, D-08, D-09, D-10, E-02.

**What would close it.** Per-region table with uncertainty definition; reference spectra (e.g. LaMnO3, SrMnO3 or MnO2/Mn2O3) processed identically; t/λ maps; c-maps with drift correction for pristine and scanned areas of both films.

## Topic 6 (M-6): XRD phase identification and sample sameness

**What the paper does.** θ–2θ (Fig. 1A, S1), a {111} pole figure and 2θ scans of 13 poles (Fig. 1B–C). Rocking curves and XRR are said to have been measured (p. 13) but are not shown.

**What standard practice requires.** For epitaxial hafnia, the 1:3 {111} split excludes undistorted O/T/C cells [C-003], but separating R3m from strain-distorted Pca21 needs further reflections or STEM [C-004]. Minor m-phase appears near 28.3° above ~9 nm on this platform [C-003].

**Assessment.** Sound for orientation, domain structure and the 1:3 split (A-02 recomputed). Gap for phase purity (a ≈28.2° feature in Fig. 1A and S1, A-03) and for sameness across samples (θ–2θ only, two of four films, A-09).

**Claims affected.** A-01, A-03, A-09, F-04 ("without altering the optimized ferroelectric phase").

**What would close it.** θ–2θ with Laue-fringe fitting, rocking curves and XRR for every film, including the optimized one.

## Topic 7 (M-7): PFM spectroscopy after tip cycling

**What the paper does.** Off-field PFM loops in pristine and cycled areas (Fig. 4C–D), 0.65 V ac at ≈380 kHz contact resonance (p. 13). Amplitudes are given in pm without a stated calibration at resonance.

**What standard practice requires.** After charge injection, on-field/off-field comparison or contact-KPFM to separate electrostatic and ionic contributions from piezoresponse [C-006].

**Assessment.** Gap. No electrostatic control in a region scanned at ±10 V. The device P–E/PUND data independently show that the film is ferroelectric (S2B, S3, S5B), so the gap affects only the local wake-up link (C-04, C-05).

**Claims affected.** C-04, C-05.

**What would close it.** cKPFM loops, or PFM loops at several V_ac, in the cycled area.

## Topic 8 (M-8): Internal consistency, process description and availability

**What the paper does.** See P-16 to P-19. The process for the variability films is called "identical optimized" (p. 5) but later changed (p. 12). The change is called a cooling-profile change (p. 12) and an annealing treatment (Conclusion). Values differ between text and figures: onset at +9 V vs Fig. 2E (B-01); RMS starts ~2 Å and ~1.8 Å vs ≈1.2 and ≈1.25 Å (B-02, B-06); ~2 nm vs ≈2.8 nm (C-02); L3/L2 (D-04); Ec 3.5 vs ≈4.1 MV/cm (A-07 note); Fig. 3I vs 3H at scans 8–9 (B-07). The abstract's direction of oxygen flow contradicts the Discussion (E-04). The Methods do not contain the STEM preparation that p. 9 refers to. There is no data or code statement. The Supporting Information (S1–S7) is complete.

**What standard practice requires.** One value per quantity throughout; a repeatable process description; data availability (P-1, P-2).

**Assessment.** Gap. Each discrepancy is small on its own, but together they leave the reader unsure which numbers the conclusions rest on, and the process baseline that the yield claim needs is missing.

**Claims affected.** A-05, B-01, B-02, B-06, C-02, D-04, E-04, F-01, F-04.

**What would close it.** A corrected version with one set of values, a process table per film, the STEM preparation, and a data deposit.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 8 |
| P-2 | Analysis described for repetition | departs | Topics 1, 5 |
| P-3 | Uncertainties stated | departs | D-04, A-07, C-02; Topic 5 |
| P-4 | Uncertainties carried through | departs | D-06, E-03; Topic 5 |
| P-5 | STEM/EELS calibration | departs | D-07, E-02; Topic 5 |
| P-6 | Control for tip-induced effects | departs | B-03, C-01; Topic 1 |
| P-7 | Region selection rule | not enough detail to tell | B-04, B-07, D-06; Topic 4 |
| P-8 | Alternatives tested by measurement | departs | C-05, D-02, D-10, E-06; Topic 1 |
| P-9 | Processing steps with parameters | departs | B-02, D-07; Topic 5 |
| P-10 | Raw spectra/images shown | departs | Topic 5 (no raw EELS spectra shown) |
| P-11 | Robustness of L3/L2 to processing | not enough detail to tell | D-04; Topic 5 |
| P-12 | Tier-3 evidence strength | departs | D-10, E-06, E-07; Topics 2, 4 |
| P-13 | Independent lines of evidence | departs | B-03, F-05; Topic 1 (AFM, c-AFM, PFM and STEM-EELS are combined, but none on devices) |
| P-14 | Abstract matched to results | departs | B-03, C-01, F-04, F-06 |
| P-15 | Values beyond limits | departs (Faradaic budget) | E-07; Topic 2 |
| P-16 | Same values everywhere | departs | A-05, B-01, C-02, D-04, E-04; Topic 8 |
| P-17 | Recomputable numbers | complies | A-02, A-06, D-01 |
| P-18 | Figures show what text says | departs | B-01, C-03, C-02 (Fig. 4A protocol), A-01 labels |
| P-19 | Separate panels independent | complies | B-07 (one replot mismatch, Fig. 3I vs 3H) |
| P-20 | Units of replication stated | departs | B-03, D-10, F-04; Topic 4 |
| P-21 | Effect sizes with uncertainty | departs | F-04, D-08; Topic 4 |
| P-22 | Scatter vs stated uncertainty | departs | D-04, D-06 |
| P-23 | PFM electrostatic control | departs | C-04; Topic 7 |
| P-24 | Polarity dependence of tip electrochemistry | departs | B-01, E-06; Topic 1 |
| P-25 | Sign/size of LSMO chemical expansion | departs | E-03, E-04; Topic 3 |
| P-26 | L3/L2 valence calibration | departs | D-04, D-05, E-02; Topic 5 |
| P-27 | Rhombohedral vs distorted-O; minor phases | departs | A-01, A-03; Topic 6 |
| P-28 | Yield intervals and tests | departs | F-03, F-04; Topic 4 |

## Effect on verdicts

No verdict changed. The calculations in Topics 2–4 were done before the Phase 3 verdicts on E-07, E-03/E-04 and F-04 and are already reflected there.
