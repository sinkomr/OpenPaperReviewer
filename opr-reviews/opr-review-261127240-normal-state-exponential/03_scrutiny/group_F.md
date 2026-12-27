# Group F: Muon site, nuclear contribution and mechanisms

Re-read before this group: Sec. IV.A-B (pp. 7-10), Fig. 7, Fig. 3, Fig. 6, Sec. V.

### F-01: Muon site 0.97 Å from an apical oxygen, as in Ref. [45]

**Check.** Ref. [45] [C-005], opened in full (arXiv version), reports that in the lowest-energy site "the muon is bonded to an oxygen (O2) with bond distance 0.973 Å", and its supplement places O2 at the 4e (0, 0, z) position, i.e. the apical oxygen. The paper's statement matches. The present DFT settings (functional, cut-off, supercell) are in the SI (P-47-P-49), but the claim is a confirmation of a published result.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### F-02: Zero-point energy removes the 70 meV local barrier

**Claim (verbatim).** "This barrier becomes effectively zero once the zero-point energies of the muon at the stopping site and at the top of the barrier are taken into account." (Sec. IV.A.1, p. 7)

**Internal evidence.** The main text gives V0 ≈ 70 meV for a 1.25 Å path and ≈0.37 eV for inter-oxygen paths, and Fig. 7 shows the paths. How the zero-point energies were obtained (harmonic approximation, phonon calculation, which supercell) and how large they are is in the SI (Figs. S13-S15), not available. A muon zero-point energy of several hundred meV is typical in oxides, which makes the statement plausible, but the claim cannot be checked here.

**Literature.** C-005 quotes a "typical muon zero point energy (0.5 eV)" for these systems in its supplement, consistent in order of magnitude with a 70 meV barrier being washed out.

**Alternatives.** If the zero-point energy at the saddle point is comparable to that at the site, the effective barrier need not vanish; this depends on the SI calculation.

**Standard practice.** P-47, P-48, P-50.

**Strongest reading.** A low local barrier between four equivalent sites around one apical O is plausible; its removal by zero-point motion is asserted.

- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. IV.A.1, Fig. 7; C-005
- **Would settle it:** the SI calculation of zero-point energies at the site and the saddle point, with method and convergence.

### F-03: Static nuclear moments cannot explain the exponential relaxation

**Claim (verbatim).** "We therefore conclude that static nuclear moments alone cannot explain the observed exponential character of the ZF-µSR relaxation." (Sec. IV.A.2, p. 8)

**Internal evidence.** The basis (Monte Carlo lineshape and magnitude, Fig. S12) is in the missing SI. The natural abundances quoted (17O 0.04%, 87Sr ~7%, 99Ru ~13%, 101Ru ~17%) are the standard values. Independently of Fig. S12, a static nuclear contribution is temperature independent and so cannot produce the enhancement below TΛ (D-04); what the claim adds, that it cannot produce the exponential shape or the magnitude of the plateau, depends on the simulation.

**Literature.** Not opened.

**Alternatives.** Dilute nuclear moments (only a fraction of Ru and Sr sites carry spin) can produce a partly Lorentzian lineshape; whether the simulation reproduces this is not visible.

**Standard practice.** P-56: a simulation should be checked against data where the conclusion does not matter (e.g. the high-temperature plateau or a non-superconducting analogue).

**Strongest reading.** Nuclear moments cannot account for the temperature-dependent part; the lineshape and plateau argument is asserted from an unseen simulation.

- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. IV.A.2
- **Would settle it:** Fig. S12 with the simulated polarization overlaid on the measured ZF spectra above and below TΛ.

### F-04: c ≈ 800 ppm of 1 µB moments

**Check.** Recomputed with the standard dilute-dipole (Lorentzian) width relation as recalled from the µSR literature, not from a source opened in this run: a = 3Λ/4 = 0.03 µs^-1 → field half-width a/γµ = 0.03/0.8516 ≈ 0.035 mT; moment density n = ΔB / [(2π²/3√3)(µ0/4π)µ] = 3.5×10^-5 T / (3.80 × 10^-7 × 9.27×10^-24) ≈ 1.0×10^25 m^-3; Ru density = 2/(3.87² × 12.74 Å³) ≈ 1.05×10^28 m^-3; c ≈ 950 ppm per Ru. Same order as the paper's 800 ppm, the difference within the prefactor conventions of such estimates. The derivation is said to be in the SI.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### F-05: Negligible Ru inclusions from ac susceptibility

**Claim (verbatim).** "The ac-susceptibility results shown in Fig. S3 of the Supplementary Information demonstrate that the samples used in this study contain only a negligible amount of such Ru inclusions." (Sec. IV.B.3, p. 9)

**Internal evidence.** Fig. S3 is not available. The main text gives no shielding fraction above 1.5 K or detection limit (P-30, P-41).

**Literature.** C-001 (Ref. [30] v1) finds the strongest ΔΛ in crystals with Ru inclusions, so this control matters for the interpretation.

**Alternatives.** Small Ru-inclusion fractions (the 3-K phase) superconduct up to ~3 K and to high fields (Ref. [52], not opened), and would contribute local vortex or field-compression relaxation at 80 mT; the field dependence of Fig. 5 argues against this being the 80 mT channel (C-06), but the control itself cannot be seen.

**Standard practice.** P-30.

**Strongest reading.** Asserted from unseen data.

- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. IV.B.3; C-001
- **Would settle it:** Fig. S3 with an upper bound on the 3-K-phase volume fraction for each µSR sample.

### F-06: Impurity levels of sample A

**Claim (verbatim).** "sample A exhibits comparatively strong contributions associated with the 113 and 327 phases, corresponding to estimated impurity levels of approximately 600 ppm and 1.3%, respectively." (Sec. IV.B.3, p. 9)

**Internal evidence.** The dc-magnetization data and the conversion to impurity fractions (which reference moment or susceptibility, which normalization) are in Fig. S4, not available (P-40-P-42). The measurements were made on "pieces cut from the same growth rods as the µSR samples", not on the µSR specimens (P-39).

**Literature.** Not applicable.

**Alternatives.** Not assessable.

**Standard practice.** P-39, P-42.

**Strongest reading.** Asserted.

- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. IV.B.3
- **Would settle it:** Fig. S4 with the normalization used and the same measurement on the µSR specimens.

### F-07: Macroscopic 113 and 327 phases are unlikely to be the primary origin

**Claim (verbatim).** "We therefore conclude that macroscopic SrRuO3 or Sr3 Ru2 O7 impurity phases are unlikely to be the primary origin of the observed exponential µSR relaxation." (Sec. IV.B.3, p. 10)

**Internal evidence.** The argument is an anti-correlation across three samples: C has the weakest impurity signatures and the largest ΔΛZF. The ΔΛ side is checkable (C-03: ≈0.041 vs 0.027 µs^-1 for A); the impurity side is in Fig. S4 (F-06) and was measured on other pieces of the rods (P-39). Three samples with no measured uncertainty on the impurity fractions give a weak test (P-62). A ferromagnetic SrRuO3 inclusion produces stray fields that would not switch on at ~1.1 K, which is a further, unstated argument in the paper's favour for SrRuO3; Sr3Ru2O7 has no ordering near 1 K either.

**Literature.** C-001 reports no correlation between ΔΛ and the Curie constant or susceptibility in its samples, a similar conclusion from a different set.

**Alternatives.** Microscopic intergrowths, which the paper explicitly does not exclude.

**Standard practice.** P-32, P-33, P-62.

**Strongest reading.** Across three samples ΔΛ does not increase with the reported macroscopic impurity signatures, and neither 113 nor 327 has a known transition near 1 K; this makes them unlikely primary sources, on limited evidence.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Sec. IV.B.3, Fig. 3; C-001
- **Would settle it:** impurity fractions measured on the µSR specimens themselves, for more samples, plotted against ΔΛ.

### F-08: Dilute moments or defect magnetism are the most natural explanation

**Claim (verbatim).** "The most natural explanations are dilute magnetic moments or defect-related magnetism." (Sec. V, p. 11)

**Internal evidence.** Supporting points: exponential (Lorentzian-like) ZF shape; static fields in the normal state (E-02); nuclear moments insufficient (F-03, not checkable); macroscopic impurity phases unlikely (F-07, weak); ~800 ppm moments would suffice (F-04). Missing points: no measurement varies defect density (the paper itself proposes irradiation, Sec. IV.B.4); the static character of the developed low-temperature component is not shown (E-03); muon-induced effects (Sec. IV.B.4) are left "open and highly speculative" rather than excluded, and microscopic intergrowths are not excluded. A dilute-moment picture must also explain why the onset sits near 1.1 K in four samples with different impurity content and why it rises with field (Fig. 5); the paper offers "field-induced polarization or gradual freezing" without a model.

**Literature.** C-005 (Ref. [45]) concludes that the muon-induced perturbation in Sr2RuO4 is "limited and relatively localized" and that muon-induced fields are unlikely, which supports setting aside muon-induced explanations, though the paper does not use it so. C-002 attributes similar samples to "a secondary magnetic-phase contribution unrelated to superconductivity".

**Alternatives.** Muon-induced local states; microscopic 113/327 intergrowths; surface-related magnetism (excluded mainly by depth, Sec. IV.B.2).

**Standard practice.** P-9, P-33: alternatives argued but not tested by measurement.

**Strongest reading.** The data are consistent with static dilute electronic moments of ~10^3 ppm and disfavour nuclear and macroscopic-impurity sources; they do not discriminate between intrinsic dilute moments, microscopic intergrowths and muon-related effects.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. IV.B, Fig. 5, Fig. 6; C-005; C-002
- **Would settle it:** measurements on crystals with controlled defect density (e.g. after electron irradiation) showing ΔΛ and the 80 mT channel scaling with the defect concentration.

### F-09: LE-µSR depths and onsets from Ref. [50]

**Check.** Ref. [50] [C-006], opened in full, reports a magnetic phase with "50 K < T on < 75 K ... localized within the first 10–20 nm" and that at higher implantation energies Δλ "does not change significantly until a T ~ 25 K is reached". The "about 70 nm" depth corresponds to its higher-energy data; the number was not found in the text read (it would come from its stopping profiles, Fig. 1d), but nothing contradicts it.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

## Group F summary

- Verdicts: 3 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 4 Cannot Evaluate
- Claims that other groups depend on: F-03, F-07, F-08
- Registry changes made in this phase: none
