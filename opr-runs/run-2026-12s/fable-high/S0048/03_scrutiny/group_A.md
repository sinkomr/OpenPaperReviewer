# Phase 3, Group A: Samples, characterisation and magnetometry

### A-01: Crystal structure and lattice parameters

**Check.** The values are those of ref. [29], whose supplementary section gives a = 10.8596(1) Å, b = 7.2501(2) Å, c = 6.1382(2) Å, β = 91.886(1)° at 300 K in space group C2 [C-002]. The paper does not refine a structure of its own and does not claim to (P-14).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The quoted lattice parameters agree, after rounding, with those reported in the cited source, which was opened.

### A-02: STEM shows an ordered structure

**Check.** Fig. 1(b, c) shows atomic columns in a regular array over fields of view of roughly 10 nm, with the structural model overlaid. This supports the statement for the two regions imaged; it says nothing about point defects or about the crystals used for the other measurements, and the paper claims no more. The methods paragraph names In2Se3 flakes where CrPS4 is meant (a wording slip, listed in the synthesis).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The two HAADF-STEM images show regular atomic columns matching the overlaid model in the regions imaged.

### A-03: XRD shows only (00l) reflections

**Check.** Fig. 1(d) shows three peaks labelled (001), (002), (003) at 11.6°, 23.4°, 35.4° (read, ±0.3°). Recomputed for λ = 12.398/10 = 1.2398 Å and d001 = c·sin β = 6.14 Å: 2θ = 2·asin(nλ/2d) = 11.6°, 23.3°, 35.3°. They agree (P-15). A θ–2θ scan of a plate shows that the plate normal is c*; it does not measure mosaicity or in-plane order, so "high quality" is supported only in that limited sense.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The three peak positions match the (00l) angles recomputed for 10 keV and the quoted c axis.

### A-04: EDS shows a uniform distribution

**Check.** Fig. S2 shows Cr, P and S maps over a region a few micrometres wide with no visible segregation. No composition in atomic per cent is given, so the maps show uniformity, not stoichiometry (P-3); the claim is about uniformity only.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The three elemental maps are featureless across the imaged region, which is what the claim states.

### A-05: Antiferromagnetic transition near 40 K

**Check.** Fig. 1(f) shows a sharp maximum of χ at 38 ± 2 K (read). The cited source gives an A-type antiferromagnetic ground state "below TN = 38 K" [C-011], and two other sources opened in this run give 37 K [C-001] and 38 K [C-002]. The abstract says "~38K" and the text and caption "~40 K"; the difference is within the reading uncertainty (P-14).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The susceptibility maximum at 38 ± 2 K agrees with the Néel temperature reported in three sources opened in this run.

### A-06: Onset of deviation from Curie–Weiss behaviour at T* ~ 120 K

**Claim (verbatim).** "T*~120K marks the onset of magnetization deviation from Curie-Weiss behaviour." (Fig. 1 caption, p. 4)

**Internal evidence.** The inset of Fig. 1(f) shows 1/χ and a straight line. The data lie on the line above roughly 150 K and rise above it below roughly 120–140 K; the departure is gradual and no criterion for its onset is given. The same is seen at 2 T (Fig. S3), and χ(T) above TN is the same at 100 Oe and 2 T, which argues against a ferromagnetic impurity as the cause. No fit range, Weiss temperature, Curie constant or effective moment is reported (P-2, P-26). Read from the plot, the line meets 1/χ = 0 at 65 ± 5 K (100 Oe) and about 75 K (2 T), and 1/χ(300 K) ≈ 4.5 × 10⁵ g Oe emu⁻¹. Recomputed: slope = 4.5 × 10⁵/(300 − 65) K = 1.9 × 10³ g Oe emu⁻¹ K⁻¹, so C = 5.2 × 10⁻⁴ emu K g⁻¹ Oe⁻¹; with M(CrPS4) = 211.2 g mol⁻¹, C = 0.11 emu K mol⁻¹ and μeff = √(8C) = 0.94 μB. The spin-only value for S = 3/2 is 3.87 μB (C = 1.875 emu K mol⁻¹). The plotted susceptibility scale is therefore about 17 times smaller than a Cr³⁺ paramagnet gives (P-13).

**Literature.** Pei et al. report C = 4.13–4.23 emu K mol⁻¹ and quote the theoretical 3.87 μB [C-004]. Fąs et al. report "typical Curie-Weiss behaviour" above 60 K with θ = 40.0 ± 0.3 K [C-002]. Both differ from what Fig. 1(f) implies: a Weiss temperature near 65 K and a departure from the line already at 120 K.

**Alternatives.** A straight line fitted over a high-temperature window with θ ≈ 65 K must depart from data on a material that orders at 38 K as T approaches θ; where the departure becomes visible depends on the fit window and on any temperature-independent term, neither of which is given (P-10).

**Standard practice.** Fit range, θ and μeff are normally reported and compared with the free-ion value (P-26). That is missing here.

**Strongest reading.** 1/χ departs gradually from the plotted straight line somewhere between about 100 and 150 K, at both fields.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(f) inset; Fig. S3 inset; C-002; C-004
- **Would settle it:** The Curie–Weiss fit parameters and range, the sample mass, and the residual (data minus fit) plotted against temperature for two or three fit windows.
- **Summary:** A gradual departure from the plotted line is visible between about 100 and 150 K, but T* is not sharply defined, fit parameters are unreported, and the plotted χ scale implies μeff ≈ 0.94 μB.

### A-07: The Curie–Weiss deviation indicates the onset of short-range spin order

**Claim (verbatim).** "The fit deviates from experimentally observed 1/χ around T*~120 K indicating setting in of short-range spin order." (Sec. 3A, p. 5)

**Internal evidence.** The only evidence is the inset of Fig. 1(f), assessed under A-06. The data lie above the line (χ smaller than the extrapolated Curie–Weiss value) below T*.

**Literature.** Independent neutron work finds that the nearest-neighbour intrachain correlations "remain ferromagnetically correlated to 100 K", with ⟨S0·S1⟩ ≈ 0.07 at 100 K and a correlation length "indistinguishable from zero by 200 K" [C-001]. So short-range correlations do exist in this temperature range. That source has points at 50, 100 and 200 K above TN and does not single out 120 K.

**Alternatives.** Departure from the mean-field law on approaching the Weiss temperature is expected for any magnet and is not specific evidence of an onset at one temperature. Nothing in the paper separates "correlations grow smoothly on cooling" from "short-range order sets in at T*" (P-7).

**Standard practice.** An onset temperature for short-range order is normally taken from a probe of the correlations themselves (diffuse neutron scattering, specific heat, ESR linewidth), not from the point where a straight line stops fitting.

**Strongest reading.** The susceptibility is consistent with short-range correlations developing below roughly 100–150 K, which neutron data in the literature confirm; a sharp onset at 120 K is not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(f) inset; C-001
- **Would settle it:** Magnetic specific heat or diffuse neutron scattering on the same crystals on a temperature grid fine enough to show whether anything happens at 120 K.
- **Summary:** Short-range correlations in this range are confirmed by neutron work in the literature, but the susceptibility shows a gradual crossover, not an onset at a defined T*.

### A-08: The cusp at TN is suppressed at 2 T

**Check.** Fig. S3 shows a smaller feature at TN at 2 T (a peak of about 0.2 × 10⁻⁵ emu g⁻¹ Oe⁻¹ above the low-temperature level) than at 100 Oe (a dip and peak of about 0.9 × 10⁻⁵). "Suppressed" holds in the sense of reduced; the feature has not vanished (P-16).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The anomaly at TN is about four times smaller at 2 T than at 100 Oe in the paper's own figures.

## Group A summary

- Verdicts: 6 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-06, A-07 (B-11, F-01)
- Registry changes made in this phase: none
