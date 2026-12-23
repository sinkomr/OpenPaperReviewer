# Phase 5: Methods deep-dive

## Topic 1: Triple-axis configuration and energy resolution

**What the paper does.** Taipan in constant-Ef mode, open-40′-40′-open collimation, closed-cycle cryofurnace (p. 4). Ef, monochromator and analyser, higher-order filter, counting time and the energy resolution are not given.

**What standard practice requires.** The final energy and the calculated or measured resolution width at the energies of interest, so that fitted widths can be compared with resolution (P-4, P-26; unverified judgement of standard triple-axis practice).

**Assessment.** Gap. The narrowing argument (B-09, C-03, E-05) compares fitted widths of ≈1.4–1.5 meV at 650/750 K with 3.2–4.7 meV at 300 K. If the ≈1.5 meV widths are near the instrumental resolution at ≈11 meV energy transfer, they are upper bounds on any intrinsic width, and whether the plotted widths are intrinsic matters. The paper says the models are "resolution-convoluted", which suggests the widths are intrinsic, but it does not state this. Speculation, flagged for an expert: for a thermal triple-axis with Ef in the 14–15 meV range typical of PG-filtered operation, a resolution FWHM of order 1 meV at the elastic line, rising with energy transfer, would be usual. Whether that applies here depends on the Ef actually used.

**Claims affected.** B-09, C-03, E-05.

**What would close it.** Ef and the calculated resolution FWHM at 5, 8 and 11 meV transfer, and a statement that Figs. 2c and 4c are intrinsic (deconvolved) widths.

## Topic 2: Peak fitting and assignment

**What the paper does.** "The experimental spectra were fitted using resolution-convoluted models implemented in the Python packages TasVisAn and InsPy" (p. 4). Fitted curves are drawn over all scans (Figs. 1, 3). Each fitted peak is labelled CF or phonon by its energy and its q dependence.

**What standard practice requires.** Line shape (Lorentzian, DHO, Gaussian), number of components per scan, background model, which parameters were free or shared, and a check that conclusions survive reasonable alternatives (P-2, P-8, P-10, P-21).

**Assessment.** Gap. Several findings depend on fit choices. (a) A broad second-CF component of undiminished weight is fitted at q = 0.1–0.2 at high T where no peak is visible (B-07). (b) The first CF is simply absent from the transverse high-T fits (B-06). (c) Fig. 2b has an unexplained open symbol (4.47k, q = 0.2). (d) In Fig. 4a an unlabelled point at q = 0.1 is the "LA" (D-02). (e) Fig. 4c swaps the temperature colours relative to Figs. 4a,b. Whether Fig. 2b/4b intensities are integrated or amplitude is not stated (Q-2), and the weight-transfer finding (E-07) depends on it. On the sound side, the raw scans are shown together with the fits, which lets a reader check the main features by eye.

**Claims affected.** B-06, B-07, B-09, D-02, E-05, E-07.

**What would close it.** The fit model and constraints for each scan, and a version of Figs. 2 and 4 with the first CF fixed at its 300 K energy, showing how much the second-CF parameters move.

## Topic 3: Separating magnetic (CF) and nuclear (phonon) scattering

**What the paper does.** All data are at one Brillouin zone, (2, 0, 4), along two directions. Assignment is by energy and by comparison with DFT. There is no polarization analysis and no second zone at a different |Q|.

**What standard practice requires.** CF intensity follows the Er3+ magnetic form factor and falls with |Q|; phonon intensity grows roughly as |Q|². Comparing zones at different |Q| at the same reduced q separates them [C-003] (P-23).

**Assessment.** Gap, and the most consequential one. The transverse path has nearly constant |Q| (4.09–4.16 Å⁻¹, calculation in group B), so the q dependence there cannot be used to separate magnetic and nuclear scattering. The longitudinal path changes |Q| by 25%, but only three of its q points carry the high-T features. As a result, the identity of the narrow ≈11 meV peak at q ≥ 0.3 at high T (CF-like hybrid vs a phonon branch, which Fig. 5a suggests exists near 10–13 meV) is untested (B-10). That identity is the crux of E-04, E-05 and E-08. At |Q| ≈ 4 Å⁻¹ the Er3+ form factor is already well below its forward value, while phonon structure factors are large. Calculation: |Q|² at (2, 0, 4) is ≈1.8× that at |Q| = 3.06 Å⁻¹. This is a zone that favours phonons. The paper's own earlier work states that CF spectra are best measured at low Q because phonons are "stronger at larger Q" [C-001].

**Claims affected.** B-10, C-04, D-08, D-14, E-01, E-04, E-05, E-08.

**What would close it.** The same transverse cut at an equivalent reduced q in a zone of smaller |Q| (e.g. around (0, 0, 2) or (1, 0, 1)), or polarization analysis, showing whether the narrow ≈11 meV peak scales with the Er3+ form factor or with |Q|².

## Topic 4: Temperature series, controls and the Fe ordering temperature

**What the paper does.** Three temperatures: 300, 650 and 750 K (p. 4, 7). The paper places Fe canted-AFM ordering "below approximately 670 K" (p. 3). No measurement below 300 K was taken in this work, and no non-magnetic analogue was measured. The expected thermal factors are not computed.

**What standard practice requires.** A baseline in which the coupling should be absent (P-5, P-27). Thermal factors computed from the CF scheme and the Bose factor (P-24). Where the temperature series crosses a magnetic transition, its effect on the CF levels has to be separated (P-30, [C-001]).

**Assessment.** Gap. (a) The 300 K data serve as a partial baseline. They are a reasonable control for the q-dependent effects, and the paper uses them that way, which is sound. (b) The largest change, a ≈1.0–1.8 meV downward shift of the second CF from 300 K to high T, is present at transverse q = 0.1, far from the phonon (E-01). The internal-field dependence of the Er3+ levels reported in [C-001] and the crossing of T_N between 650 and 750 K offer a temperature mechanism the paper does not discuss. (c) Calculation: with the levels of [C-001], thermal depopulation reduces ground-state CF intensity by only 20–34% between 300 and 650/750 K (B-05). The paper's narrative of "strong suppression" followed by "re-emergence" is not tested against this number. Sensitivity: the ratio p₀(650)/p₀(300) moves only from 0.70 to 0.80 as the three unlisted upper doublets go from 30–40 meV to infinity, so the conclusion is insensitive to them.

**Claims affected.** B-05, B-06, B-09, C-03, E-01, E-03, E-04, E-07.

**What would close it.** Scans at the key q values at 5–10 temperatures between 300 and 750 K, densest around T_N, plus one low-temperature (e.g. 100–200 K) reference, with intensities compared with computed thermal factors.

## Topic 5: DFT phonon calculation and its use

**What the paper does.** GGA+U (PBEsol) phonons from finite displacements, with neutron-weighted spectra via Euphonic (p. 4, Fig. 5). The results are overlaid on the measured dispersions (Figs. 2a, 4a).

**What standard practice requires.** The calculated branches validated against the measured phonons, with discrepancies discussed, before they are used to assign or exclude features (P-28) [C-003]. The magnetic configuration and supercell stated (P-29).

**Assessment.** Gap. The DFT transverse branch exceeds the measured TA by ≈2–3 meV (≈60%) at q = 0.1–0.2 (E-06). The DFT LA at q = 0.1 (≈6.9 meV) disagrees with the assigned LA (3.7 meV; D-02). The paper does not comment on either. The DFT is used to exclude a phonon contribution near 11–12 meV ("very weak", "extremely weak"; D-08, D-14), whereas Fig. 5 shows weak but present branches there. On the sound side, using neutron-weighted spectra (Euphonic) rather than bare dispersions is appropriate for intensity arguments.

**Claims affected.** D-02, D-08, D-14, E-06.

**What would close it.** A table of calculated vs measured phonon energies at each q, the DFT magnetic state and supercell, and calculated intensities on the measured count scale.

## Topic 6: Uncertainties, replication and statistics

**What the paper does.** Error bars are plotted on fitted parameters in Figs. 2 and 4. Energies quoted in the text carry no uncertainties. There is one crystal and one scan per (q, T), with no repeats stated (P-3, P-19, P-20).

**What standard practice requires.** Stated uncertainties on the quantities the argument compares, and effect sizes relative to them.

**Assessment.** Gap, of moderate consequence. Several key effects are 1–2σ: the 300 K narrowing (B-03), the 650 vs 750 K difference (E-03), and the q = 0.4→0.5 rise (B-11). Text values differ from the fitted ones by 0.25–0.9 meV (B-03, B-08, D-09). The scatter of the fitted values is broadly in line with their error bars (P-22). The plotted error bars are a sound feature.

**Claims affected.** B-03, B-08, B-11, D-09, E-03.

**What would close it.** Text values from the fits with uncertainties, and repeated scans at the q values that carry the argument.

## Topic 7: Internal consistency of figures and text

**What the paper does.** Five figures carry all results.

**Assessment.** Gap (labelling). The Fig. 1b legend lists q = 0.2 @650K, but no such data are shown. Fig. 4a has an unlabelled orange point. The Fig. 4c legend swaps the temperature colours relative to Figs. 4a,b. Fig. 5b's axis label (2+q, 0, 4+2q) differs from the measured path (2−q, 0, 4−2q). The vertical offsets in Figs. 1 and 3 are not stated. There are typos ("650k", "transversion", "antimagnetic", "hardly to be seen"). A first-CF point at q = 0.4, 650 K is described in the text but not plotted (D-09). The open symbol in Fig. 2b at q = 0.2 is unexplained. No panel appears duplicated: each scan in Figs. 1 and 3 has distinct noise (P-18).

**Claims affected.** B-07, D-02, D-09, E-05, E-06 (none changes verdict on labelling alone).

**What would close it.** Corrected legends and captions.

## Topic 8: Availability

**What the paper does.** No data or code availability statement. The fitting packages are published [16]. The DFT inputs are not provided.

**Assessment.** Gap (P-1, P-2). Reanalysis of the fits would need the raw scans, which are held at ANSTO under proposal P3169 (the paper's acknowledgement names the proposal); the paper does not say they are available.

**Claims affected.** none directly.

**What would close it.** Deposit the reduced scans and the fit configuration files, or state the ANSTO data DOI.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 8 |
| P-2 | Fit model / code detail | departs | Topics 2, 8 |
| P-3 | Uncertainties on values | departs | Topic 6; B-03, B-08 |
| P-4 | Instrument configuration stated | departs | Topic 1; A-02 |
| P-5 | Control where effect absent | complies | Topic 4 (300 K partial baseline); D-04 |
| P-6 | Protection against expectation | not enough detail to tell | not stated; not standard in INS reporting |
| P-7 | Alternatives tested | departs | Topics 3, 4; B-10, E-01 |
| P-8 | Processing steps described | departs | Topic 2 |
| P-9 | Unprocessed data shown | complies | Figs. 1, 3 show scans with fits |
| P-10 | Robustness to fit choices | departs | Topic 2; B-03 |
| P-11 | Tier-3 evidence | not applicable | no tier-3 claims registered |
| P-12 | Independent lines of evidence | departs | E-08 (INS only; DFT does not test coupling) |
| P-13 | Conclusions matched to results | departs | E-08, E-09, E-11 |
| P-14 | Values beyond limits | departs | D-02 (convex "LA", v_LA < v_TA) |
| P-15 | Same values everywhere | departs | B-03, B-08, D-09 |
| P-16 | Recomputable statements | departs | C-02, B-09, E-07 |
| P-17 | Figures match text | departs | Topic 7; B-07 |
| P-18 | Separate data in separate panels | complies | Topic 7 |
| P-19 | Samples and replicates stated | departs | Topic 6 (one crystal, repeats not stated) |
| P-20 | Effect sizes with uncertainties | departs | Topic 6; E-03 |
| P-21 | Analysis choices disclosed | departs | Topic 2; B-06, D-11 |
| P-22 | Scatter vs error bars | complies | Topic 6 |
| P-23 | Magnetic vs nuclear origin | departs | Topic 3; B-10 |
| P-24 | Thermal factors computed | departs | Topic 4; B-05 |
| P-25 | Coupled-mode model and coupling constant | departs | C-01, C-05, E-08 |
| P-26 | Resolution and deconvolution stated | departs | Topic 1 |
| P-27 | Uncoupled baseline | complies | Topic 4 (300 K used; low-T reference absent) |
| P-28 | DFT validated against measured phonons | departs | Topic 5; E-06 |
| P-29 | DFT magnetic state and supercell stated | departs | Topic 5 |
| P-30 | Internal field and Fe order considered | departs | Topic 4; E-01, E-03 |

## Effect on verdicts

No verdict changed.
