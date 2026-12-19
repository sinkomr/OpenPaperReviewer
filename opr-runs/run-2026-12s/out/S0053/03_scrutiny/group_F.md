# Group F: Photon collection efficiency

### F-01: Efficient ZPL collection under resonant excitation

**Claim (verbatim).** "enabling efficient zero-phonon line (ZPL) collection under resonant excitation" (Abstract)

**Internal evidence.** What is measured: the cavity-to-waveguide coupling (η_CW = 0.35 for SE1's cavity, from the reflection dip, V = 0.91; recomputed ½(1 − √0.09) = 0.35), the waveguide-to-fibre coupling (0.67, by reflection), and the path transmissions of Table 3; ZPL photons from SE1 are detected on a single SNSPD with all light on the ZPL (filter 1250–1300 nm). What is estimated: the defect-to-cavity coupling η_DC = F_P/(F_P + 1) from F_P (F-03). Product of the measured factors: 0.35 × 0.67 = 0.235, which is the ceiling for a photon emitted into the cavity mode; for F_P ≥ 10, η_DC ≥ 0.91 and the fibre-coupled fraction is ≥ 0.21. The confocal reference is 1.9 % (SI Sec. 6.2; F-05).

**Literature.** Earlier single-V work collected only the PSB through a free-space objective [15, 16] (G-05); the ensemble data in this paper show ZPL collection into fibre at 121× the background (B-01).

**Alternatives.** The collection fraction is conditional on a GS1–ES1 photon being emitted and ignores dipole–mode polarisation overlap, which the paper does not discuss. The overall detection of 0.002 per ZPL photon is small, dominated by the long, lossy collection path (0.19), which the paper acknowledges in Table 3.

**Standard practice.** A measured chain of efficiencies plus a calculated emitter–cavity coupling is standard; a direct end-to-end efficiency measurement would need a calibrated source.

**Strongest reading.** The platform couples a GS1–ES1 photon emitted by SE1 into the fibre with an estimated efficiency of about 0.2, roughly ten times what a confocal microscope on planar SiC can collect.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: SI Table 3, SI Eq. (2), Fig. 2c, SI Sec. 6; C-001
- **Summary:** Measured cavity and fibre couplings give a ceiling of 0.235 and the estimate approaches it; the Purcell factor entering it is estimated.

### F-02: Dopant-to-fibre efficiency of at least 21 %

**Claim (verbatim).** "dopant to fiber collection efficiencies of at least 21 %" (p.7)

**Internal evidence.** SI p.16: F_P = 12–118 gives 0.35 × 0.67 × F_P/(F_P + 1) = 0.2165 to 0.2326, so "0.21–0.23" is right and the smallest value is 0.216. The figure is conditional on emission of a GS1–ES1 photon, and "at least" turns an estimate into a bound. The F_P range depends on (a) attributing the whole 167 → 109 ns change to the Purcell effect (D-05), (b) D = 0.25 and η_QE = 0.02–0.2, described in the SI as "past experiments [7]" (SI p.15). In [15] (C-001), D = 25 % is reported (as an upper bound); no η_QE is given in the text read, which refers to "higher quantum efficiency ... suggested by density functional calculations". The η_QE values are theoretical: [14] (C-003) calculates η_rad = 23 % and η_tot = 8.9 % for the site the paper labels k. With [14]'s values (η_rad 0.23, D = 0.39), Eq. (7) gives F_P = 6.6, η_DC = 0.87 and an efficiency of 0.204, a little below 21 %. A dipole–mode polarisation overlap below one would lower it further; the paper does not estimate it.

**Literature.** C-001, C-003 as above.

**Alternatives.** If the lifetime shortening is not entirely Purcell, F_P is lower; with the simulation's F_P ≈ 30 (SI p.16) the efficiency is 0.227.

**Standard practice.** State a range with the assumptions, rather than "at least".

**Strongest reading.** The estimated dopant-to-fibre efficiency for a GS1–ES1 photon is about 0.20–0.23, on the assumption that the lifetime change is a Purcell effect and with literature (partly theoretical) emission parameters.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: SI pp.15–17; C-001, C-003
- **Would settle it:** the SE1 lifetime with the cavity detuned (D-05) and a calibrated end-to-end count rate.
- **Summary:** An estimate of 0.20–0.23 under stated assumptions, not a demonstrated lower bound.

### F-03: Purcell factor of SE1 in the range 12–118

**Check.** Eq. (7): (τ(0)/τ(F) − 1)/(ξ D η_QE) = (167/109 − 1)/(0.9 × 0.25 × η_QE) = 0.532/(0.225 η_QE): η_QE = 0.2 gives 11.8 and η_QE = 0.02 gives 118. So the arithmetic is right. The range is one order of magnitude wide because η_QE is only known to a decade, and it takes D = 0.25 as exact (see F-02). If the lifetime change were not entirely due to the cavity, F_P would be lower (D-05). The three "agreeing" estimates are not independent measurements: the simulation scaling gives 30, the ensemble bound gives ≤ 38 for a different cavity, and the lifetime estimate spans 12–118.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: SI Eq. 7, SI p.16; C-001, C-003
- **Would settle it:** the detuned-cavity lifetime of SE1 and a measured η_QE for the line.
- **Summary:** Arithmetic recomputes; the range reflects a decade of uncertainty in η_QE and assumes the lifetime change is Purcell.

### F-04: Detection efficiency of 0.0108

**Claim (verbatim).** "The total detection efficiency of a photon coupled into the fiber is estimated to be 0.0108" (SI p.17)

**Check.** The entries of Table 3 from "Lensed fiber" to "SNSPD" are 0.88, 0.8125, 0.792, 0.80, 0.1875 and 0.7, with product 0.88 × 0.8125 × 0.792 × 0.80 × 0.1875 × 0.7 = 0.0595. Including the waveguide-to-fibre coupling (0.67), which the table lists separately and the sentence excludes, the product is 0.0398. Neither is 0.0108; the stated total is 5.5 times smaller than the product of the listed components. Speculation, not established: 0.0108/0.0595 = 0.18, the Sample A waveguide-to-fibre coupling in SI Table 1, so a factor from the other sample may have entered. The derived overall ZPL detection (≈ 0.002) and the inferred P_GS1–ES1 ≈ 0.25 (5 × 10⁻⁴ photons per pulse divided by 0.002) would then change: with 0.0595 × 0.22 = 0.013, P_GS1–ES1 ≈ 0.04. No headline or other claim uses P_GS1–ES1.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: SI Table 3 (entries and total), SI p.17
- **Would settle it:** a corrected Table 3 with the factors that make up 0.0108.
- **Summary:** The listed efficiencies multiply to 0.0595, not 0.0108; only an inferred excitation-times-emission probability depends on it.

### F-05: Order-of-magnitude improvement over confocal collection

**Check.** Critical angle sin⁻¹(1/2.6) = 22.6°; escape fraction sin²(11.3°) = 0.0384; for NA 0.85, θ = sin⁻¹(0.85/2.6) = 19.1°, fraction sin²(9.5°) = 0.0275; with an objective transmission of 0.68, 0.0187. The ratio to 0.22 is 11.8. Fresnel reflection at the SiC surface (about 20 % at normal incidence for n = 2.6) is not included, so the bulk figure is an upper bound and the ratio, if anything, larger. The objective transmission of 0.68 is taken from a source that I could not trace in [16] (C-002; its methods give NA 0.85 and no transmission value). The reference is a planar-surface confocal microscope; solid immersion lenses or nanopillars are not considered but are outside what the sentence says.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Escape-cone numbers recompute; the factor of about 12 follows from F-02's estimate.

## Group F summary

- Verdicts: 2 Supported, 2 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: F-02
- Registry changes made in this phase: none
