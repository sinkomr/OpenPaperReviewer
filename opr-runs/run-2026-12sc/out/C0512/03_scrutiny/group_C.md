# Scrutiny, group C: Spatial inhomogeneity

### C-01: Cs region is inhomogeneous in the Sb 5p window

**Claim (verbatim).** "the Sb 5p band of Cs-terminated region exhibits electronic inhomogeneity" (Abstract; Sec. IV)

**Internal evidence.** Fig. 2(c) spectra at A1 and A2 differ between about -0.9 and -0.2 eV while agreeing at higher binding energy, which argues against a flux or slope effect alone. In the fine Sb-window image roughly half the pixel variance is spatially correlated, and it is anticorrelated with the -1.5 eV image (r about -0.3).

**Literature.** Spatially varying Cs coverage on cleaved AV3Sb5 is known; [17] maps doping variation with core levels (C-001).

**Alternatives.** Cs-coverage variation is the obvious origin and is compatible with the claim as worded.

**Standard practice.** Normalised maps and repeat scans would strengthen it (P-3, P-4).

**Strongest reading.** Position-dependent spectral weight exists within region A.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 2(c), 7(b)
- **Summary:** The fine scans show spatial structure above pixel noise and position-dependent spectra.

### C-02: Std/mean values for the Sb 5p intensity

**Claim (verbatim).** "The standard deviation divided by the average value of the Sb 5p photoemission intensity of the selected Cs-terminated region is 0.105 at 120 K and 0.107 (0.110 in the fine scan) at 60 K" (Sec. III, p. 3)

**Internal evidence.** From the embedded grey-level images (78 x 73 pixel maps), the boxed region gives 0.107 (120 K) and, with the box following the drift of about one row and two columns, 0.109 (60 K), reproducing the quoted 0.105 and 0.107. Nearest-neighbour differences put about two thirds of this variance in pixel-to-pixel noise (range 0.46-0.84 over box choices). Moving or resizing the box by a few pixels changes std/mean from 0.09 to 0.13.

**Literature.** No external source needed.

**Alternatives.** Poisson noise, topography and flux drift all enter std/mean.

**Standard practice.** Subtract the counting-noise variance, normalise by a reference window, quote uncertainties (P-3).

**Strongest reading.** The raw std/mean of the region is about 0.1, as stated; it is not a measure of electronic inhomogeneity alone. What rests on the difference between the two values is judged under C-03.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2; Sec. III p. 3
- **Would settle it:** Raw counts, noise-subtracted variance and repeated scans.
- **Summary:** The values are reproducible, but include counting noise, carry no uncertainty and depend on the chosen box by more than the temperature difference.

### C-03: Inhomogeneity increases slightly below T_CDW

**Claim (verbatim).** "exhibits electronic inhomogeneity which slightly increases below it." (Abstract; Sec. III; Sec. IV)

**Internal evidence.** The difference is 0.002 (2% of the value); the fine-scan value 0.110 is from a different pixel size and field, so it cannot be set against a coarse 120 K value. No 120 K fine scan is shown. In the grey-level maps, registered for the drift between temperatures, the 60 K minus 120 K difference ranges from -0.009 to +0.007 (median -0.002) over 75 box choices.

**Literature.** No external source needed.

**Alternatives.** Counting statistics, a slightly different field after cooling, surface ageing over the cooling time.

**Standard practice.** Uncertainty from repeated maps or bootstrap over regions, noise subtraction (P-3).

**Strongest reading.** The std/mean is about the same at 120 K and 60 K. A change of a few per cent is neither shown nor excluded.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Sec. III p. 3 (0.105, 0.107, 0.110), Fig. 2
- **Would settle it:** Repeated, registered maps at both temperatures (ideally after warming again) with noise-corrected variance.
- **Summary:** A 0.002 change without uncertainty, smaller than the effect of box choice, does not show an increase.

### C-04: V 3d inhomogeneity decreases on cooling

**Claim (verbatim).** "suggesting that the inhomogeneity embedded in the cleaved surface decreases from 120 K to 60 K for the V 3d band." (Sec. III, p. 3)

**Internal evidence.** Registered grey-level maps give 0.089 and 0.082 for the boxed region, and the raw value falls for all 75 box choices (-0.019 to -0.004), as the paper says. After noise subtraction the change is -0.017 to +0.001 (median -0.007).

**Literature.** No external source needed.

**Alternatives.** As for C-03.

**Standard practice.** Uncertainties (P-3).

**Strongest reading.** The raw std/mean of the V 3d window is lower at 60 K; that the inhomogeneity of the surface itself decreased is not separated from counting noise and has no uncertainty.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III p. 3
- **Would settle it:** As for C-03.
- **Summary:** The raw statistic does fall; no uncertainty or noise correction shows that the surface itself became more uniform.

### C-05: Cs-Sb contrast reduced below T_CDW

**Claim (verbatim).** "While the contrast between the Cs- and Sb-terminated regions is reduced below the charge density wave transition temperature" (Abstract; Sec. III, p. 3)

**Internal evidence.** Grey-level B/A ratios (registered patches) from 120 K to 60 K: Γ/A -0.5 eV window 0.74 to 0.96; Γ/A -1.5 eV window 0.90 to 0.91; K/H 0.68 to 0.64; M/L 0.91 to 0.93. Page 3 itself says the change at K/H is much smaller than at Γ/A; the abstract does not.

**Literature.** [17] finds CDW band doubling on the Cs side only and no CDW gap on the Sb side (C-001), which does not by itself predict a smaller contrast.

**Alternatives.** Cooling takes time: surface ageing, Cs redistribution or adsorption can reduce contrast with no connection to the CDW. No warming cycle was done.

**Standard practice.** Thermal cycle back to 120 K (P-2).

**Strongest reading.** In one cleave, the Γ/A contrast in the -0.5 eV window was smaller at 60 K than at 120 K.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 2(a,b), 3(a,b)
- **Would settle it:** Warm back above T_CDW and remap; include an intermediate temperature just above and below 94 K.
- **Summary:** Seen in the Γ/A -0.5 eV window; not at K/H, and tied to the CDW only by timing.

### C-06: Sb 5p band reconstructs inhomogeneously at the CDW

**Claim (verbatim).** "This observation suggests that the Sb 5p band at the surface is reconstructed in an inhomogeneous manner across the charge density wave transition." (Sec. III, p. 3)

**Internal evidence.** The observation offered is the A1/A2 difference in Fig. 2(c), a single temperature. The A1 and A2 spectra in Fig. 2(a) at 120 K are not shown at matching statistics.

**Literature.** No source cited.

**Alternatives.** A static Cs-coverage pattern present at all temperatures.

**Standard practice.** Same fine scan above and below T_CDW (P-2).

**Strongest reading.** Region A is inhomogeneous at 60 K.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2(a-c)
- **Would settle it:** Registered fine scan of the same field at 120 K.
- **Summary:** The fine scan exists only at 60 K, and the coarse-map inhomogeneity is already present at 120 K.

### C-07: K/H less inhomogeneous than Γ/A

**Claim (verbatim).** "As shown in Fig. 3(c), the inhomogeneity within the Cs-terminated region is smaller than that at Γ/A." (Sec. III, p. 3)

**Internal evidence.** Fine images are contrast-stretched, so their std/mean cannot be compared; the fraction of spatially correlated variance is larger in Fig. 3(c) (about 0.65) than in Fig. 2(c) (about 0.46). In the coarse maps at the Fig. 2 and 3 windows the noise-subtracted std/mean of the box is 0.075-0.082 at K/H against 0.059-0.063 at Γ/A. At the E_F window of Fig. 7(a,c), used by the p. 6 statement that K/H is more homogeneous, it is 0.030 against 0.079, and K/H is lower for all box choices. The text notes that the K/H point of Fig. 3(c) differs from that of 3(a,b).

**Literature.** No source cited.

**Alternatives.** Different count rates and grey-scale stretch make the images look different.

**Standard practice.** Quote the statistic for each momentum with uncertainty (P-3).

**Strongest reading.** K/H is more uniform than Γ/A in the E_F window (Fig. 7), not in the window of Fig. 3(c) that the sentence cites.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 2, 3, 7(a,c); Sec. III p. 6
- **Would settle it:** Noise-subtracted std/mean for every momentum and window.
- **Summary:** Holds for the E_F maps of Fig. 7, not for Fig. 3(c) as cited; no numbers are given for K/H.

### C-08: Ordering of inhomogeneity: Γ/A, K/H, M/L

**Claim (verbatim).** "the inhomogeneity of Cs termination, which is significant at Γ/A, noticeable at K/H, and negligible at M/L" (Abstract)

**Internal evidence.** Noise-subtracted std/mean of the boxed region (registered). E_F window (Fig. 7(a,c,e)): Γ/A 0.079, K/H 0.030, M/L 0.032; over 75 boxes Γ/A always exceeds K/H, while K/H and M/L are not separated. In the fine E_F scans the spatially correlated share of variance falls in the stated order (0.52, 0.26, 0.17). Windows of Figs. 2-4: Γ/A 0.059-0.063, K/H 0.075-0.082, M/L 0.029-0.039.

**Literature.** No source needed.

**Alternatives.** Signal level, energy window and matrix elements differ between momenta.

**Standard practice.** A table of one statistic with uncertainties for each momentum and window (P-3).

**Strongest reading.** In the E_F window Γ/A is clearly the most uneven, with a weak indication that K/H exceeds M/L; in the other windows Γ/A does not exceed K/H.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 2-4, 7
- **Would settle it:** As for C-07.
- **Summary:** The order is reproduced mainly in the E_F window; Γ/A does not exceed K/H in the other window, and no numbers are given.

### C-09: M/L: A1 and A2 spectra not different

**Check.** A1 and A2 overlap within the noise in Fig. 7(f) and Fig. 4(c). This is a statement about these two points.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 7(f)
- **Summary:** The two spectra overlap within their noise.

### C-10: Cs termination less inhomogeneous than Sb

**Claim (verbatim).** "The SPEM results suggest that the less inhomogeneous Cs termination" (Abstract; Sec. IV)

**Internal evidence.** Std/mean is quoted only for the Cs region, and every narrow scan is in it. In grey-level maps, flat Sb patches are more uneven than box A in the E_F window of Fig. 7(a), on which the paper relies (0.149-0.163 against 0.119), and in the -1.5 eV window. In the -0.5 eV Sb 5p window of Fig. 2, three flat patches are as uniform as box A; at K/H (Fig. 7(c)) flat patches are no more uneven after noise subtraction.

**Literature.** [17] reports two terminations without a homogeneity comparison (C-001).

**Alternatives.** Cleavage steps and cracks in region B raise its variance for topographic reasons.

**Standard practice.** Same statistic on a flat Sb area with a narrow scan (P-3, P-8).

**Strongest reading.** At Γ/A, in the E_F and -1.5 eV windows, the Sb region is more uneven than box A; a general ranking of terminations is not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 2, 7; Sec. III p. 5
- **Would settle it:** Noise-corrected statistics on several flat areas of each termination, and more than one cleave.
- **Summary:** Holds at Γ/A in two energy windows, not in all; the Sb region is never scanned finely or quantified.

### C-11: Dark regions: weaker near E_F, stronger -1.5 eV peak

**Check.** Fig. 7(b) shows A2 below A1 near E_F and above it at the -1.4 eV peak. The normalisation is not stated, so the size of each change is relative.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 7(b)
- **Summary:** The spectral difference itself is visible; the orbital label in the sentence is judged under C-12.

### C-12: The -1.5 eV peak is from out-of-plane Sb

**Claim (verbatim).** "the -1.5 eV peak derived from the out-of-plane Sb is enhanced." (Sec. III, p. 5)

**Internal evidence.** Page 2-3: "the peak at -1.5 eV corresponds to V 3d", and the bottom panels of Fig. 2 and the V 3d std/mean values use that window as the V 3d band. Page 5 calls the same peak out-of-plane-Sb derived. No orbital-projected calculation is shown.

**Literature.** [19] does not give an Sb assignment (C-003).

**Alternatives.** V 3d bands may carry some Sb2 admixture, which would need to be shown.

**Standard practice.** Orbital-projected DFT (P-9).

**Strongest reading.** The -1.5 eV peak is mainly V 3d; any Sb2 share is unquantified.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. III p. 2 ("the peak at -1.5 eV corresponds to V 3d"), Fig. 2
- **Would settle it:** Orbital-projected DFT weight of the -1.5 eV states.
- **Summary:** The paper elsewhere assigns this peak to V 3d and analyses it as the V 3d band.

## Group C summary

- Verdicts: 3 Supported, 6 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-08, C-10, C-12
- Registry changes made in this phase: none
