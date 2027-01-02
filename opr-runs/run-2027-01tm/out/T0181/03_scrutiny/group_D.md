# Phase 3: Group D, Linear and constant terms

### D-01: Linear terms odd in angle

**Check.** L1 and L2 in Fig. 3 are near zero at theta = 0 and change sign with theta. Their sign convention and L1 magnitude are questioned under C-02.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3b,c
- **Summary:** The odd parity is visible.

### D-02: L1 follows sin(theta)

**Claim (verbatim).** "we observe that the experimentally extracted L1 component follows a clear sin θ variation with θ" (Sec. III, p. 6)

**Internal evidence.** The curve follows the trend, with data above it at both ends (0.35 against 0.285 at -50). L1 at this angle differs between Figs. 3b, 4c and 5b (C-02). The fit coefficient A is not printed.

**Literature.** Xie's photon-drag L1 goes as cos(theta) sin(theta) for transverse current [C-001].

**Alternatives.** Other odd functions fit similarly.

**Standard practice.** Fit parameter and residuals (P-2).

**Strongest reading.** L1 is odd and roughly proportional to sin(theta).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. 3b, 4c, 5b
- **Would settle it:** Consistent values and fit residuals.
- **Summary:** Roughly sinusoidal, but residuals are systematic and the values disagree between figures.

### D-03: L1 assigned to the surface photogalvanic effect

**Claim (verbatim).** "the observed behavior of L1 further suggests an origin associated with the surface photogalvanic effect (SPGE)" (Sec. III, p. 5)

**Internal evidence.** The only evidence is the angle dependence.

**Literature.** Mikheev et al. [C-006], the paper's own source, say photon drag and SPGE have almost indistinguishable dependences on polarization and angle of incidence, and needed other variables to separate them. Gurevich and Laiho [C-011], abstract only, discuss both contributions.

**Alternatives.** Photon drag, surface photogalvanic effect of surface states, and absorption-modulated thermal current.

**Standard practice.** Vary wavelength or surface scattering (P-4).

**Strongest reading.** L1 has a symmetry compatible with SPGE.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** C-006
- **Would settle it:** Wavelength dependence or controlled surface roughness.
- **Summary:** The cited study says this angle dependence cannot tell SPGE from photon drag.

### D-04: L2 assigned to linear injection and photon drag

**Claim (verbatim).** "The dependence of L2 on incident angle suggests that it originates from photon drag related processes, specifically the linear injection current and the linear photon drag effect (LPDE)" (Sec. III, p. 6)

**Internal evidence.** Jy at phi = 0 is transverse to the plane of incidence. The mirror that maps y to -y reverses Jy and the sin4a (ExEy) and helicity signals but leaves the cos4a and constant light states unchanged, so for a film with that mirror L2 and D must be zero. The paper calls the material polycrystalline.

**Literature.** Xie and Nagaosa [C-001], with q along y and a y mirror, keep only x;xy tensors for the transverse direction; the xx and yy terms that give sin(theta)(A - B cos^2 theta) belong to the current along q. Mikheev et al. [C-006] observe transverse currents as sin(2 x azimuth) only. McIver et al. [C-005] found transverse L2 and D in Bi2Se3, traced L2 to absorption modulating D, and suggested transverse photon drag from its anisotropic bulk bands as a possible origin. That is the best reply for the authors; it needs a crystal whose axes break the y mirror, which is not shown for these films.

**Alternatives.** Thermal current modulated by polarization-dependent absorption; rotated or misaligned axes; an anisotropic or textured film without the mirror (orientation not reported, which is why confidence is Medium).

**Standard practice.** Show L2 for both current directions at both planes and test the mirror (P-9).

**Strongest reading.** A transverse cos4a term, odd in theta, is measured.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** C-001; C-006; C-005
- **Would settle it:** Absorptivity against waveplate angle, and the same scan with the sample rotated in plane.
- **Summary:** Photon drag in a mirror-symmetric film cannot put a cos4a current transverse to the plane of incidence.

### D-05: D is a polarization-insensitive background

**Claim (verbatim).** "D accounts for a polarization insensitive background" (Sec. III, p. 4)

**Internal evidence.** Behind a QWP starting from P, the linear Stokes parameter is S1 = (1 + cos4a)/2. A response a + b S1 + c S2 + d S3 therefore gives D = a + b/2 and L2 = b/2: D contains a polarization-dependent part equal to L2.

**Literature.** The label follows McIver et al. [C-005].

**Alternatives.** Not applicable.

**Standard practice.** State the Stokes decomposition.

**Strongest reading.** D is the part of the signal independent of waveplate angle.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. (1) and Sec. III QWP description; C-005
- **Would settle it:** Rewording.
- **Summary:** The constant term of a QWP scan includes half of the s-p anisotropy.

### D-06: Value of D

**Claim (verbatim).** "D = 0.407 ± 0.032 nA cm2 /W" (Fig. 3d)

**Internal evidence.** The plotted points run from about 0.3 to 1.25 nA cm^2/W with mean about 0.76, and the line drawn for D sits near 0.85. The points also scatter far more than 0.032, stepping from about 0.55 at -25 degrees to 1.05 at -20.

**Literature.** Not a literature question.

**Alternatives.** A conversion slip or a different data set.

**Standard practice.** Printed value matches the plot (P-7).

**Strongest reading.** D is positive and of order 0.8.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3d
- **Would settle it:** The D values as a table.
- **Summary:** The printed value is about half of the plotted line and points.

### D-07: Half-wave-plate traces follow a two-term form

**Claim (verbatim).** "The experimental data are well described by the fitting function j(θ) = A sin(2θ)+ B cos(2θ)" (Sec. III, p. 7; Fig. 6)

**Internal evidence.** A half-wave plate at angle a rotates linear polarization by 2a. A second-order current depends on the field twice, so it can contain only a constant, sin4a and cos4a. All plotted traces instead repeat every 180 degrees of 'HWP angle', with sin4a and cos4a amplitudes below 0.02 in the reviewer's fits. The arrows show horizontal polarization at 0 and vertical at 90, which is the polarization azimuth, not the plate angle. The formula also uses theta, the incidence angle, as its variable, and omits the offset.

**Literature.** Mikheev et al. [C-006] find the expected dependence on twice the polarization azimuth.

**Alternatives.** Most simply, the axis is the polarization azimuth (twice the plate angle). If it really is the plate angle, the signal is not a second-order optical response.

**Standard practice.** State which angle is plotted (P-11).

**Strongest reading.** The arrows above Figs. 6 and 7b (horizontal at 0, vertical at 90) show that the axis is the polarization azimuth. Read so, a constant plus sin2 and cos2 terms describe the data.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. 6, 7b and their top-axis arrows
- **Would settle it:** A statement of the plotted angle, with raw plate readings.
- **Summary:** Holds with a constant term added and the axis read as polarization azimuth, as the arrows indicate, not as half-wave-plate angle.

### D-08: HWP and QWP analyses agree

**Claim (verbatim).** "The close correspondence between the θ dependences of A, B and those of L1 , L2 demonstrates that the HWP and QWP based analyses probe the same underlying physical mechanisms" (Sec. III, p. 7)

**Internal evidence.** The odd theta trend of A and B resembles that of L1 and L2, but only qualitatively. Fig. 7a assigns A and B opposite to the stated formula: at -50 the Fig. 6b trace has sine coefficient 0.50 and cosine 0.22, while Fig. 7a shows A = 0.22, B = 0.53. The signs match Fig. 3, not the QWP traces (C-02). The same light should give the same current: at theta = -50, phi = 90, P polarization, Fig. 4a shows about -0.54 and Fig. 7b about +0.23 nA cm^2/W, and the polarization-independent part a is about -0.27 from the QWP scan and +0.86 from the HWP scan.

**Literature.** Not a literature question.

**Alternatives.** Drift or a changed alignment between the two runs, of the size of the signals themselves.

**Standard practice.** Cross-check equivalent states between configurations (P-3, P-7).

**Strongest reading.** Both configurations show linear-polarization terms that change sign with theta.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 4a, 6, 7
- **Would settle it:** Back-to-back QWP and HWP scans on one device with raw currents.
- **Summary:** Trends look alike, but coefficients are swapped and identical light states give currents of opposite sign.

### D-09: Linear currents are photon drag

**Claim (verbatim).** "These observations provide compelling evidence that the linear photocurrent components are governed by symmetry allowed photon drag processes requiring finite in-plane photon momentum" (Sec. III, pp. 7-8; Conclusion)

**Internal evidence.** The evidence is that the terms vanish at theta = 0, are odd in theta and appear in two waveplate configurations. Oblique incidence creates an out-of-plane field component Ez proportional to sin(theta) as well as an in-plane photon momentum, so the parity does not distinguish them.

**Literature.** Mikheev et al. [C-006] say surface photogalvanic and photon-drag currents share these dependences. The paper's own assignment of L1 to SPGE (D-03), which is not a photon-drag process, conflicts with this sentence.

**Alternatives.** Surface or interface photogalvanic effect, and absorption-modulated thermal current (for L2).

**Standard practice.** A variable that reverses q without reversing Ez, such as back-side illumination (P-4).

**Strongest reading.** Linear-polarization-dependent currents requiring oblique incidence are observed.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** D-04, D-08
- **Basis:** paper: Figs. 3, 6, 7; C-006
- **Would settle it:** Front and back illumination at matched internal angle, or a wavelength series.
- **Summary:** Odd angle parity is shared by surface mechanisms; nothing isolates photon momentum.

## Group D summary

- Verdicts: 1 Supported, 3 Partially Supported, 2 Unsupported, 3 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-04, D-09
- Registry changes made in this phase: none
