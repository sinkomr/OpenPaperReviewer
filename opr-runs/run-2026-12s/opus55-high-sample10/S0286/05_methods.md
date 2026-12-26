# Phase 5: Methods deep-dive

## Topic 1: XRD acquisition, indexing and lattice parameters

**What the paper does.** Bragg–Brentano patterns, Co Kα, 10–40° 2θ, one pattern per film (§2.2, p. 3; Fig. 1). The lattice parameter comes from the (111) reflection alone (Table 1), with no uncertainty, no zero-shift or sample-height correction, and no internal standard. Reference sticks are labelled PDF 01-0239 "converted from Cu Kα to Co Kα". Peak broadening is read as microstrain without a width analysis (§3.1, p. 4).

**What standard practice requires.** Refinement of a from all observed reflections, or at least a check that they index to one a, with a displacement correction or internal standard and a stated uncertainty. Microstrain separated from size and instrumental broadening (e.g. Williamson–Hall, using an instrumental profile standard). Standard powder-diffraction practice; no outside source opened here.

**Assessment.** Gap. (i) The plotted reference sticks are not a cubic pattern at any one wavelength and differ between panels (A-03). (ii) The peak labelled (311) at ≈29° is (220) for a ≈ 10.1 Å in Co Kα, and no (311) is observed (A-01). (iii) A sample-height error of 0.1 mm on a 240 mm goniometer shifts (111) by ≈0.05° and a by ≈0.02–0.03 Å (calculation in group A). Differences between Table 1 entries below ≈0.03 Å are therefore not resolved (A-04). (iv) NaCl CoHCF shows split (111) and (222) peaks, i.e. two cubic lattices, contrary to "phase purity" (A-02, A-05). (v) Microstrain and vacancies are asserted without a width analysis (A-06, A-07). The sound part: the cubic PBA phase itself is well established (A-01), and the large LiCl FeHCF contraction exceeds the uncertainty (A-09).

**Claims affected.** A-01 to A-08, A-10, F-05, F-07.

**What would close it.** Full-pattern (Le Bail or Rietveld) refinement with a displacement correction and uncertainties; Williamson–Hall analysis with an instrumental standard; correct reference positions; replicate films.

## Topic 2: Raman acquisition and band fitting

**What the paper does.** 532 nm, 0.4 mW, 600 grooves mm⁻¹, 100 × 0.7 s (§2.2). Positions and FWHM of two ν(CN) components are tabulated without uncertainties or a stated fitting procedure (Table 2).

**What standard practice requires.** Stated line shape, baseline, number of components and constraints; spectral resolution and calibration; fits overlaid on the spectra; a check for laser-induced change (photoreduction of PBAs at 532 nm). The interpretation of widths follows Kettle et al. [C-002].

**Assessment.** Gap. (i) All ten ν values fall on a grid of ≈3.69 cm⁻¹ steps (00_extraction, Table 2), which points to positions read at pixel maxima rather than fitted centres, so differences below ≈4 cm⁻¹ are not resolved. (ii) Several tabulated widths do not match the plotted spectra: NaCl CoHCF 269.2 cm⁻¹ against an envelope of ≈130 cm⁻¹ (B-07); NaCl NiHCF 137.7 against ≈42 cm⁻¹ (B-08). (iii) Third components appear in Fig. 2 but not in Table 2. (iv) For widths of isolated bands, the method reproduces Table 2 to within 1 cm⁻¹, so the narrow-band entries are reliable. The qualitative reading of width as heterogeneity of local environments is standard (B-01, C-002). Comparing widths across different metals is not.

**Claims affected.** B-04, B-07, B-08, B-09, F-01, F-03, F-07.

**What would close it.** State the fitting model; overlay fits and residuals; give uncertainties; recheck the NaCl entries; report all fitted components.

## Topic 3: Film preparation, thickness and transfer between thick and thin films

**What the paper does.** Potentiostatic deposition to 50 mC on ∼0.5 cm² Au/Cr/Si (§2.1). Thick films (0.6–1.7 µm, Table 3) for structure; "∼200 nm" films for electrochemistry, "prepared using the same electrodeposition protocol" (§2.3). The thin films' protocol and thickness measurement are not given.

**What standard practice requires.** The deposition charge (or time) for each film type; a measured thickness or electroactive charge for the films used in electrochemistry; structural characterization of those same films or evidence that structure transfers.

**Assessment.** Gap. 100 mC cm⁻² gives ≈1.66 µm of KFe[Fe(CN)6] (calculation, group D), matching the thick films. The ∼200 nm films need ≈12 mC cm⁻², so the protocols differ in at least the charge, and how is not stated (D-11). The electroactive content of the three KCl electrochemistry films differs ≈80-fold (Fig. 6; D-10). At a fixed charge, thickness varies 0.54–1.73 µm, so faradaic efficiency or density varies, and neither is measured (Q-24; F-10).

**Claims affected.** D-10, D-11, F-01, F-03, F-08, F-10.

**What would close it.** State the thin-film charge; measure thin-film thickness (profilometry or cross-section SEM) and redox charge; Raman and grazing-incidence XRD on the thin films.

## Topic 4: Cyclic voltammetry and b-value extraction

**What the paper does.** Deposition-bath CVs for all ten combinations (Fig. 5). Scan-rate CVs at 10–100 mV s⁻¹ for three KCl films in 1 M KCl (Fig. 6). Peak currents "obtained directly from the corresponding peak maxima without baseline correction" (§2.3); b from log–log slopes (Fig. 7), without uncertainty.

**What standard practice requires.** CVs of rinsed films in precursor-free electrolyte for kinetic comparisons; a substrate blank; true peak currents after background subtraction; iR consideration; at least one decade, ideally two, of scan rate; b with a standard error. The b ≈ 0.5 / 1 reading follows the cited review literature [C-003, record only].

**Assessment.** Gap. (i) The Fig. 5 kinetic comparisons are made in the deposition bath, where solution redox and growth contribute (D-04, D-05). (ii) No substrate blank (D-02). (iii) The stated window (0.0–0.6 V) differs from the plotted one (−0.2–0.6 V) (D-01). (iv) The NiHCF currents in Fig. 7 do not match Fig. 6c, the 100 mV s⁻¹ point is dropped, and refits from Fig. 6c give b ≈ 0.9 (anodic) and ≈ 1.2 (cathodic) instead of 0.29 (D-07). (v) The CoHCF "peak" currents are on a rising branch with no anodic maximum (D-06). Sound part: FeHCF b ≈ 0.7 is roughly reproducible (D-06), and the paper rightly calls b an empirical descriptor.

**Claims affected.** D-01 to D-10, F-01, F-03, F-08.

**What would close it.** Tabulate anodic and cathodic peak currents at all scan rates from the plotted CVs, background-corrected, with b ± SE; add a substrate blank; repeat the electrolyte comparison on rinsed films in a common electrolyte.

## Topic 5: EIS acquisition and equivalent-circuit fitting

**What the paper does.** 100 kHz–0.1 Hz, 5 mV, at the formal potential, in 1 M KCl, for three KCl films (§2.3). Fit to Rs + (R‖CPE) + W [78], with parameters in Table 6, χ² without definition, and no parameter uncertainties or residuals (§3.5).

**What standard practice requires.** Justification of the circuit against alternatives (finite-length diffusion, transmission line); weighting and χ² definition; parameter confidence intervals; residuals or Kramers–Kronig check; fitted lines generated from the tabulated parameters. The CPE reading as an empirical descriptor follows Hirschorn et al. [C-001].

**Assessment.** Gap. (i) Table 6 parameters, simulated, reproduce none of the spectra under either reading of W (E-05). (ii) The NiHCF n = 0.60 caps the model phase at 54°; the measured 67° at 0.1 Hz needs n ≥ 0.74 (E-07). (iii) The Table 5 NiHCF "Z′" is −Z″ (E-04). (iv) Drawn fit lines deviate by 12–18 % at the lowest frequencies (E-05). (v) W is given in Ω s⁻¹ᐟ² at 10⁻⁴–10⁻³, negligible if taken literally (Q-19). Sound part: the qualitative description of the spectra (E-01, E-09), the constant Rs (E-10), the model-free ≈15-fold rise in |Z| (E-03) and the cautious CPE interpretation in §3.5 (E-08).

**Claims affected.** E-04 to E-07, F-01, F-03, F-04, F-08.

**What would close it.** Publish the impedance data; refit with stated weighting; give confidence intervals and residuals; compare with a finite-length diffusion model; correct Table 5.

## Topic 6: Experimental design: what is varied in the transport measurements

**What the paper does.** Structure is measured across four electrolytes and three metals (ten films). Transport is measured only on three KCl films of different metals (§2.3; §3.4.1: "Electrolyte-specific kinetic effects therefore remain outside the scope").

**What standard practice requires.** To support "electrolyte identity induces disorder, which correlates with transport dispersion", transport must be measured on films that differ in electrolyte, with metal held fixed. Ordinary alternatives (metal chemistry, loading, lattice size) must be controlled or tested (P-8).

**Assessment.** Gap, and the one with the widest reach. The design cannot test the headline correlation (F-02). In the only transport series, lattice parameter co-varies with transport, so "rather than lattice expansion" cannot be distinguished (F-06). The metal-to-metal comparison confounds disorder with redox chemistry and loading (D-10). There are three points and no replicates (Topic 7).

**Claims affected.** F-01, F-02, F-03, F-06, F-08, F-09, F-11, D-08, D-10.

**What would close it.** CV and EIS on films from each electrolyte for at least one metal (CoHCF, which shows the largest structural change, is the obvious choice), measured in a common electrolyte, with Raman on the same films.

## Topic 7: Replication, uncertainty and statistics

**What the paper does.** One pattern, spectrum, image and EDS map per condition. Thickness ± values without stated n (Table 3). No uncertainties on a, Raman parameters, EDS, b, n or R. "Systematic" and "strong correlation" are asserted on three points.

**What standard practice requires.** Stated numbers of independent films and measurements; uncertainties; a correlation statistic with its uncertainty, or a stated limit on what three points can show (C-STATISTICS).

**Assessment.** Gap. No result carries an uncertainty that would let a reader judge whether the differences exceed film-to-film scatter. Several differences claimed as trends are within plausible reading or calibration error (A-04, A-08, D-06, D-08).

**Claims affected.** A-04, A-08, B-02, D-06, D-08, F-01, F-03.

**What would close it.** At least three films per condition; means and standard deviations; slopes and fits with standard errors.

## Topic 8: Internal consistency and availability

**What the paper does.** Data "available upon reasonable request" (p. 12). No supplementary material.

**What standard practice requires.** Values consistent between text, tables and figures; raw data deposited (C-AVAILABILITY).

**Assessment.** Gap. Inconsistencies found: Table 5 vs Fig. 8 (E-04); Table 6 vs Fig. 8 (E-05, E-07); Fig. 7 vs Fig. 6c (D-07); Table 2 vs Fig. 2 (B-07, B-08); the stated vs plotted CV window (D-01); reference sticks (A-03); the abstract stating defect concentration as observed while §3.2 says it was not measured (B-03); the arXiv listing abstract differs from the PDF abstract. Reference-list problems: 15 mismatched records, 9 not found, 3 irrelevant to their use, and one with a correction (Phase 1). Without deposited data these cannot be resolved by readers.

**Claims affected.** A-03, B-03, B-07, B-08, D-01, D-07, E-04, E-05, E-07, F-09.

**What would close it.** Deposit raw XRD, Raman, CV and EIS data and fit files; correct the tables; check the reference list.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 8 |
| P-2 | Analysis repeatable from description | departs | Topics 1, 2, 4, 5 |
| P-3 | Uncertainties on reported quantities | departs | Topic 7; D-06, E-07 |
| P-4 | Uncertainty propagated to derived values | departs | Topics 1, 4, 5 |
| P-5 | Instrument calibration described | departs | Topics 1, 2 |
| P-6 | Substrate control comparison | departs | D-02; Topic 4 |
| P-7 | Guard against expectation bias | not enough detail to tell | Topic 7 |
| P-8 | Ordinary alternatives tested | departs | Topic 6; D-04, D-10, F-02, F-06 |
| P-9 | Processing steps described | departs | Topics 2, 4, 5 |
| P-10 | Raw data alongside processed values | departs | D-07, E-05, B-07 |
| P-11 | Robustness to processing choices | departs | Topics 2, 4, 5 |
| P-12 | Evidence for tier-3 defect claim | departs | F-05; A-07; B-03 |
| P-13 | Independent support for headlines | departs | Topic 6; F-01, F-02 |
| P-14 | Conclusions no stronger than results | departs | F-02, F-05, F-06, F-11 |
| P-15 | Values beyond established limits | departs | E-07 (n vs phase); B-07 (FWHM vs envelope) |
| P-16 | Values consistent across paper | departs | Topic 8 |
| P-17 | Derived numbers recomputable | departs | E-04, E-05, D-07 |
| P-18 | Figures show what text says | departs | D-01, D-07, E-01 |
| P-19 | Separate panels show different data | complies | no duplicated panels noticed in Figs. 1–4 |
| P-20 | Independent sample count stated | departs | Topic 7 |
| P-21 | Effect sizes with uncertainties | departs | Topic 7; F-01 |
| P-22 | Analysis choices disclosed | departs | D-07 (scan rate dropped); B-07 (components omitted) |
| P-23 | Scatter fits the measurement | departs | D-07 (non-monotonic NiHCF points) |
| P-24 | XRD lattice refinement and correction | departs | Topic 1 |
| P-25 | Microstrain analysis and reference positions | departs | Topic 1; A-03, A-07 |
| P-26 | Raman fitting model and fit quality | departs | Topic 2 |
| P-27 | b-value extraction practice | departs | Topic 4 |
| P-28 | EIS circuit, uncertainties, fit quality | departs | Topic 5 |

## Effect on verdicts

No verdict changed.
