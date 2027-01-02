# 03 Scrutiny, group D: ARPES

### D-01: unlike square-net semimetals

**Claim (verbatim).** "ARPES measurements reveal an electronic structure strikingly different from the square-net-based semimetals, such as LaAgSb2 ." (Abstract; Figs. 3-4)

**Internal evidence.** Fig. 4 shows concentric hole contours at Gamma and zone-edge ellipses; the large sheets of the hypothetical tetragonal structure (Fig. 6g) are absent.

**Literature.** The LaAgSb2 two-band study [C-005] describes linear bands and a parabolic band from calculation; no direct ARPES comparison is shown here.

**Alternatives.** Matrix-element suppression could hide sheets; several zones and two photon energies make this unlikely.

**Standard practice.** A side-by-side with a published LaAgSb2 Fermi surface would be usual (optional).

**Strongest reading.** The claim as written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(a,b); Fig. 6(g)
- **Summary:** Only small Gamma hole pockets and zone-edge ellipses appear, not the large square-net sheets of the tetragonal calculation.

### D-02: quasi-2D Fermi surface

**Claim (verbatim).** "The Fermi surface is quasi-two-dimensional (2D), with Dirac-like hole pockets at the zone center" (Abstract; pp. 8-9; Fig. 3(c); Fig. 5(c))

**Internal evidence.** Fig. 3(c) covers k_z about 4.0-5.0 1/A, more than three c*-periods of the 21.29 A axis, with no visible dispersion; Fig. 5(c) shows nearly linear hole bands. The diagonal cut does not cross the electron ellipses, so their k_z independence rests on the calculation (Fig. 6f).

**Literature.** None needed.

**Alternatives.** Surface states would also be dispersionless in k_z; the calculated bulk sheets agree qualitatively.

**Standard practice.** A k_z scan through the electron pocket would complete the test (P-11); optional here.

**Strongest reading.** The claim as written; 'Dirac-like' meaning linear dispersion, not an observed crossing.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(c); Fig. 5(c); Fig. 6(f)
- **Summary:** Hole states show no visible k_z dispersion and disperse nearly linearly in plane.

### D-03: quasi-1D elliptical electron pocket

**Claim (verbatim).** "a quasi-1D elliptical electron pocket at the zone boundary." (Abstract; p. 10; Fig. 4(b))

**Internal evidence.** Semi-axes about 0.23 and 0.08 1/A give pi x 0.23 x 0.075 = 0.054 1/A^2 = 5.4 nm^-2 (stated 5.3). The contour is closed, so 'quasi-1D' means strong anisotropy, not open sheets.

**Literature.** None needed.

**Alternatives.** Overlap of the two twin domains is excluded by the single-domain spot.

**Standard practice.** Adequate.

**Strongest reading.** The claim as written, with that reading of quasi-1D.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4(b); p. 10
- **Summary:** A closed ellipse with about 3:1 axes and 7.6:1 mass ratio; "quasi-1D" describes strong anisotropy.

### D-04: twinning and domain size

**Check.** Fig. 4(a) and (b), about 20 um apart, differ as stated; the XRD twin ratio of 58/42 agrees. Data from the second beamline are not identified in any figure.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(a,b)
- **Summary:** Twinned and nearly single-domain spots 20 um apart support the estimate.

### D-05: fourfold MR from twinning

**Check.** Supplementary Fig. S3 was not available. Nothing in the main text shows the angular magnetoresistance.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 9
- **Would settle it:** Supplementary Fig. S3.
- **Summary:** The only evidence is in a supplement that was not obtained.

### D-06: hole-pocket areas and warping

**Claim (verbatim).** "If recorded at hν = 70 eV [Fig. 5(d)], both hole contours enclose slightly smaller areas, Ai = 1.6 nm−2 and Ao = 7.3 nm−2 , respectively, indicating a small, but finite kz warping, in excellent agreement with the DFT calculations." (p. 10; Fig. 5)

**Internal evidence.** The contours at the two energies give 2.3/1.6 and 8.6/7.3 nm^-2 (30 % and 15 % differences), while Fig. 3(c) shows no visible dispersion. No calculated areas appear in the main text.

**Literature.** None.

**Alternatives.** Differences in momentum resolution, calibration, or sample spot and beamline can shift contour areas.

**Standard practice.** Areas with uncertainties at several k_z, overlaid on calculation (P-2, P-11).

**Strongest reading.** Contour areas differ between 70 and 100 eV.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5(a,d); Fig. 3(c)
- **Would settle it:** A table of measured and calculated areas versus k_z with uncertainties.
- **Summary:** No DFT areas are quoted and no area uncertainties, so neither the warping nor the "excellent agreement" is shown.

### D-07: carrier counts and Hall agreement

**Claim (verbatim).** "The resulting excess hole concentration is then 0.16 per site, in perfect agreement with the Hall coefficient [Fig. 1(g)]." (pp. 10-11)

**Internal evidence.** a x c = 0.340 nm^2. Counting two spin states and doublets: holes 2 x 2(2.3+8.6) x 0.340/(4 pi^2) = 0.376 per in-plane cell (0.307 at 70 eV; mean 0.34, the quoted value); electrons 2 x 2 x 5.3 x 0.340/(4 pi^2) = 0.183 (quoted 0.18). So the quoted numbers are per a x c cell of height b, which holds 8 f.u. (Table I), not per f.u. The net 0.12-0.19 per cell is 0.12-0.19 / 724.4 A^3 = 1.7-2.7e20 cm^-3. The Hall value is 0.15 per f.u. = 1.57e21 cm^-3 at 300 K and about 1.18e21 cm^-3 at 2 K: 4 to 7 times larger than ARPES at low temperature. Per f.u. the ARPES net is about 0.02.

**Literature.** Two-band Hall analysis is the usual treatment when both carrier types are present [C-005].

**Alternatives.** A single-band Hall slope is not p - n when electrons and holes coexist: with p = 4.7e20 and n = 2.5e20 cm^-3, an apparent 1.2e21 cm^-3 follows for a mobility ratio mu_e/mu_h of about 0.7. So the two data sets need not conflict, but the stated agreement of 0.16 with 0.15 does not hold. A surface doping different from bulk is another possibility.

**Standard practice.** Compare densities in one unit and fit rho_xx and rho_xy with two bands (P-10).

**Strongest reading.** ARPES shows net hole doping, the same sign as the Hall coefficient.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 10; Table I; Fig. 1(g)
- **Would settle it:** Densities restated in cm^-3 and a two-band fit using the ARPES n and p.
- **Summary:** The ARPES counts are per in-plane cell (8 formula units); the net density is 2-3e20 cm^-3, several times below the Hall 1.2-1.6e21 cm^-3.

### D-08: electron velocities and masses

**Claim (verbatim).** "The Fermi velocity of the main electron pocket is vF ≈ 4 eVÅ (6.1×105 ms−1 ) and vF ≈ 1.9 eVÅ (2.9×105 ms−1 ) along the Γ̄− X̄ and perpendicular to it, respectively." (p. 10; Fig. 5(e))

**Internal evidence.** For a parabola v_F = 2 E0/k_F = hbar^2 k_F/m (hbar v in eV A). Fig. 5(e): E0 = 0.40 eV, k_F = 0.24 1/A gives 3.4 eV A (quoted 1.9); mass 7.62 x 0.24^2/0.8 = 0.55 m0 (quoted 0.53, agrees). Short axis: k_F about 0.075, m = 0.07 gives 8 eV A (quoted 4). The quoted velocities are close to E0/k_F, half the slope.

**Literature.** Elementary kinematics.

**Alternatives.** A strongly non-parabolic band near E_F could differ, but the paper itself fits a parabola.

**Standard practice.** State the fit and propagate uncertainties (P-2, P-8).

**Strongest reading.** The anisotropy and masses stand; the velocities should be about doubled.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 5(e); Fig. 4(b); p. 10
- **Would settle it:** The MDC fit parameters for both directions.
- **Summary:** The plotted parabola and the quoted masses give about 3.4 and 8 eV A, roughly twice the quoted velocities.

### D-09: extra small electron pocket

**Claim (verbatim).** "a very small electron-like band is just touching the Fermi level, enclosing a tiny electron pocket inside the big one [Fig. 5(d,e)]." (p. 10; Fig. 5(d,e))

**Internal evidence.** At 300 dpi Fig. 5(e) shows weak intensity at E_F between the main branches and no dispersion; Fig. 5(d) shows no clear inner contour. The area is given only as 0.5-1 nm^-2.

**Literature.** None.

**Alternatives.** Fermi-edge background, k_z broadening or a second surface termination can give such weight.

**Standard practice.** MDC or EDC line profiles showing a peak would be needed.

**Strongest reading.** There is weak spectral weight at E_F inside the main pocket.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5(d,e)
- **Would settle it:** EDC/MDC cuts through the feature at several photon energies.
- **Summary:** Only faint intensity at E_F is visible, with no dispersing band or closed contour.

### D-10: high hole mobility

**Claim (verbatim).** "This, and the absence of significant broadening with energy or temperature, should be reflected in very high hole mobilities." (p. 9-10)

**Internal evidence.** 1/(n e rho) with n = 1.2e21 cm^-3 and rho_xx(2 K) about 13 uOhm cm is about 400 cm^2/Vs; MR of 58 % at 14 T ((mu B)^2 estimate) gives about 500 cm^2/Vs. All spectra shown are at 15 K.

**Literature.** None.

**Alternatives.** ARPES linewidth reflects quantum lifetime and resolution, not transport mobility.

**Standard practice.** Extract mobility from a two-band fit or Dingle analysis.

**Strongest reading.** Steep hole bands with light mass.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(f,g); Fig. 2(e)
- **Would settle it:** Dingle temperature or two-band mobilities.
- **Summary:** The paper's own transport gives a modest mobility of a few hundred cm^2/Vs, and no temperature-dependent ARPES is shown.

### D-11: ARPES-resolved doublet

**Check.** Fig. 5(b) and (c) show the outer contour splitting into two branches.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 5(b,c)
- **Summary:** Two outer branches are visible at binding energy in Fig. 5(b,c).

### D-12: cleavage terminations

**Check.** Supplementary Fig. S4 was not available; the main text gives no energies.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 11
- **Would settle it:** Supplementary Fig. S4.
- **Summary:** Exfoliation energies are only in the unobtained supplement.

## Group D summary

- Verdicts: 5 Supported, 0 Partially Supported, 3 Unsupported, 2 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: D-06, D-09
- Registry changes made in this phase: none
