# Group A: Irradiation and damage calculations

### A-01: Irradiation fluences

**Check.** The Rabbit power and time pairs give the nominal fluences (3.3e12 × P/450 kW × t: 1.0e9, 9.9e10, 9.9e12, 1.0e15). Fig. 8a shows one point per group except two at Rabbit 1e11, and does not say which diamond or how two were combined; no fluence uncertainty is given.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Nominal fluences follow from flux, power and time; per-sample data and fluence uncertainties are not shown.

### A-02: Threshold energies

**Check.** Maximum transfer is 4A/(1+A)² = 0.284 of the neutron energy for A = 12, so 69.28/0.284 = 244 eV. The 294 keV electron threshold in the same subsection also follows: 2E(E+2mc²)/Mc² = 69.2 eV.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Recomputed from elastic kinematics.

### A-03: NV- formation energy

**Check.** Deák et al. Table 4 (arXiv version) gives 8.82 eV minus E_F for NV-, so 4.02 eV at 4.8 eV, and the other three values quoted also follow. The source's own self-consistent estimate for nitrogen-doped diamond pins the Fermi level at E_V + 4.0 eV, where the same entry gives 4.82 eV [C-006]. The paper says these are representative, not universal, values; no result rests on them.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: §2.3; C-006
- **Would settle it:** State where E_F = 4.8 eV comes from, or use the source's E_V + 4.0 eV.
- **Summary:** Numbers match the source table at 4.8 eV, but the source estimates 4.0 eV for nitrogen-doped diamond.

### A-04: DPA 78% larger

**Claim (verbatim).** "Thus, at equal total neutron fluence, the calculated displacement production for the AIF irradiation was approximately 78.0% greater than that for the Rabbit irradiation." (§3.1, p.9)

**Internal evidence.** 76.58/43.02 = 1.780; Table 1 follows from σ × fluence (7.66e-8 and 4.30e-8 at 1e15) and from 1.76e23 atoms cm-3. The cross sections themselves cannot be refolded: the 620-bin spectra are only plotted (Fig. 2b) and come from an internal memo [37].

**Literature.** Konobeyev et al. provide the displacement cross-section sets (abstract) [C-003].

**Alternatives.** Spectrum uncertainty would move both cross sections; none is stated.

**Standard practice.** Folding measured spectra with evaluated cross sections is standard; an uncertainty on the ratio is missing (P-2).

**Strongest reading.** With the stated spectra, the calculated dose per unit fluence is 1.78 times larger at the AIF.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Table 1
- **Summary:** Arithmetic of Table 1 is consistent; the spectra behind it were not available to refold.

### A-05: Thermal DPA negligible

**Check.** This is for elemental carbon; the text says 14N(n,p)14C is not included. Review estimate: 2e-4 N per C × 1.83 b (textbook thermal value, not verified in this run) × ~185 displacements per event (assumed) ≈ 0.07 b per thermal neutron, so ≲0.1% of the 43–77 b averages. The conclusion that thermal neutrons matter little survives.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Plausible for carbon; the omitted nitrogen reaction is estimated to stay near 0.1% or less.

### A-06: PHITS recoil energy 1.92×

**Claim (verbatim).** "Carbon recoil kinetic-energy production was approximately 1.92 times greater per source neutron for the AIF spectrum." (Abstract; §3.1, p.9)

**Internal evidence.** 309.97/161.85 = 1.915. Count × mean energy reproduces both totals (0.010353 × 29.94 keV = 309.97 eV; 0.011025 × 14.68 keV = 161.85 eV), and the Fig. 3d 12C + 13C records (1,035,254 in 1e8 histories) match 0.010353.

**Literature.** PHITS is an established transport code; its release paper was not opened.

**Alternatives.** Source geometry affects absolute yields, much less the site ratio.

**Standard practice.** Statistical errors are given; spectrum uncertainty is not (P-2).

**Strongest reading.** The claim as written, for the model used.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: §3.1; Fig. 3d
- **Summary:** Internally consistent Monte Carlo result.

### A-07: PKA mean energy

**Check.** Fig. 6a shows most counted recoils below 1 eV (thermal-neutron elastic recoils), far under the 69 eV threshold. These are not primary knock-on atoms, so the count-weighted mean and the '>100 keV' fractions are diluted by events that displace nothing, and by different amounts at the two sites (48% and 71% thermal).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 6a; §2.2
- **Would settle it:** Recompute the recoil count, mean and fractions for recoils above E_d only.
- **Summary:** The means average over sub-threshold recoils, so they are not PKA energies.

## Group A summary

- Verdicts: 5 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-05
- Registry changes made in this phase: none
