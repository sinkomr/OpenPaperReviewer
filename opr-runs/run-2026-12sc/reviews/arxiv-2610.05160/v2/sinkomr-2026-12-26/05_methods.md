# Phase 5: Methods deep-dive

## Topic 1: Polarization analysis and channel separation

**What the paper does.** Three configurations: polarimetry (3 spectra, x = 0.10), grazing-out σ/π cross-fitting (4 momenta per doping), and unpolarized high-yield (most of the dispersion) (Sec. II B, III).

**What standard practice requires.** Non-spin-flip mixing in π_in controlled when a spin-flip energy is extracted [C-005].

**Assessment.** Sound in part: the combination of three configurations is a real strength, and the raw polarimetry spectra are shown. Gap: no polarimetry at x = 0.18 or along (h,h); the high-yield points at low q are far from grazing (β about 36° at (0.25,0.25), where 4 sin²β is about 1.4), so the unpolarized and π_in spectra there carry a non-negligible allowed admixture.

**Claims affected.** B-01, B-02, B-03, B-05, B-06.

**What would close it.** Polarimetry at (0.25,0.25) and (0.5,0) on the x = 0.18 crystal.

## Topic 2: Line-shape model and energy definition

**What the paper does.** DHO with ω0² = ω_q² + Γ² (Eq. B5); plots ω_max (Fig. 6), ω_q (Fig. 12) and Γ; ω0 is not reported. Ref. 16 data were originally fitted with an anti-symmetrized Lorentzian.

**What standard practice requires.** State which energy is compared, and give ω0 and Γ so trends can be checked across definitions [C-003].

**Assessment.** Gap. Eq. B6 is correct (re-derived: it is the maximum of Eq. B5 without the Bose factor). The conclusions on softening and bandwidth depend on the definition: ω0 computed from the plotted ω_q and Γ is about 287, 271, 233 meV at (0.25,0.25) and 328, 382, 406 meV at X for x = 0, 0.10, 0.18 (about ±20 meV reading uncertainty; x = 0 has small Γ so ω0 ≈ ω_max).

**Claims affected.** C-01, C-03, C-05, F-01, F-02.

**What would close it.** A table of all fit parameters with uncertainties.

## Topic 3: Fit choices that differ between datasets

**What the paper does.** x = 0.10 (h,h) high-yield: one magnetic component. x = 0.18 (h,h): adds a Gaussian non-spin-flip term with interpolated parameters. x = 0.18 (h,0): one component (App. C).

**What standard practice requires.** The same model across compared datasets, or a demonstration that the difference does not matter.

**Assessment.** Gap, partly disclosed. An extra high-energy component along (h,h) and not along (h,0) lowers nodal relative to antinodal energies. The anisotropy also appears in the grazing-out points, which are fitted alike in both directions (x = 0.18: 212 at (0.24,0), 176 at (0.25,0.25), 320 at (0.52,0), 113 meV at (0.35,0.35)), so the qualitative result stands. The interpolation rule is not given.

**Claims affected.** B-03, C-03.

**What would close it.** Refit every dataset both ways and quote the difference.

## Topic 4: Samples, reused data, self-absorption and resolution

**What the paper does.** One crystal at each new doping; doping from Tc; reuses Ref. 16 data for x = 0, 0.10 (h,0), 0.14; self-absorption correction applied to new data only (Figs. 9, 10).

**What standard practice requires.** Consistent sample labels and processing across combined data.

**Assessment.** The self-absorption correction is documented with before/after comparisons (sound). Gap: the reused x = 0.16 data of the source are plotted as x = 0.14 [C-001]; no M(T) curves; new data at 45–60 meV and old at about 85 meV resolution. Fig. 6b's Heisenberg curve on the Γ–X side is displaced (zero near q = 0.05), and the legend of Fig. 8 labels the x = 0.10 reference points "x=0 [16]".

**Claims affected.** A-01, A-02, A-04.

**What would close it.** A sample table and corrected figure labels.

## Topic 5: Exact diagonalization

**What the paper does.** Six 16-site clusters, twist averaging, 0.1 eV broadening, 0 and 12.5% doping.

**What standard practice requires.** Show cluster dependence and state the accuracy of comparisons.

**Assessment.** Sound: parameters fixed beforehand, cluster-by-cluster spectra and a t′′ test shown, limitations discussed. Gap: peak positions of broad double-structured spectra are unstable descriptors; agreement is qualitative.

**Claims affected.** D-01, D-02, D-05 to D-10.

**What would close it.** Spread of peak positions, larger clusters or DQMC.

## Topic 6: Statistics, uncertainty and availability

**What the paper does.** Error bars on fit values; ESRF dataset DOIs (Refs. 70, 71); no code statement.

**What standard practice requires.** Definition of error bars and systematic uncertainty.

**Assessment.** Gap: error bars are not defined; the spread between configurations (about ±30 meV) is larger than several of them. Raw data are citable.

**Claims affected.** B-06, C-01, C-03.

**What would close it.** Define the bars, add a systematic term, release fit scripts.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data available | complies | Topic 6 (dataset DOIs, not opened) |
| P-2 | Analysis repeatable | departs | Topic 3 |
| P-3 | Uncertainties stated | departs | Topic 6 |
| P-4 | Uncertainties carried through | departs | C-01, C-03 |
| P-5 | Calibration and resolution | not enough detail to tell | Topic 4 |
| P-6 | Null comparison | complies | x = 0 data and (h,0) direction |
| P-7 | Guard against expectation | not enough detail to tell | Topic 3 |
| P-8 | Alternatives tested | departs | B-01, E-03 |
| P-9 | Processing described | complies | App. B |
| P-10 | Unprocessed data shown | complies | Fig. 10 |
| P-11 | Robust to model choices | departs | Topics 2, 3 |
| P-12 | Evidence proportionate | departs | D-10, E-03 |
| P-13 | Independent methods | complies | Topic 1 |
| P-14 | Conclusions match results | departs | D-01, E-02 |
| P-15 | Values beyond limits | complies | none found |
| P-16 | Consistency | departs | A-01, C-07, E-02 |
| P-17 | Numbers recompute | departs | A-05 complies; B-04 |
| P-18 | Figures match text | departs | D-04, D-08 |
| P-19 | Separate data separate | complies | Figs. 4, 5, 14–16 differ by eye |
| P-20 | Sample number stated | complies | one crystal per new doping |
| P-21 | Effect sizes with uncertainty | departs | B-06 |
| P-22 | Fit choices disclosed | complies | App. C, with the gap in Topic 3 |
| P-23 | Scatter against error bars | departs | Fig. 6b near X; B-06 |
| P-24 | Energy definition comparable | departs | Topic 2 |
| P-25 | Multimagnon mixing controlled | departs | Topic 1 |
| P-26 | B1g form factor respected | departs | E-05 |
| P-27 | Cluster stability | departs | Topic 5 |

## Effect on verdicts

No verdict changed.
