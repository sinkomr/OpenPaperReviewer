# Group A: Sample, methods and regime

### A-01: sample

**Check.** Fig. 4(a-c) show the flake on hBN and the region probed; the recipe is given on p. 6. One flake carries every measurement.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4; p. 6
- **Summary:** Preparation is described and imaged.

### A-02: PL peak

**Check.** Fig. 1(b), read at 300 K, peaks near 1.58 eV. Arora et al. [C-001] give a Varshni fit for the monolayer A exciton that evaluates to 1.577 eV at 300 K, in agreement.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1(b); C-001
- **Summary:** Room-temperature PL matches the A exciton.

### A-03: resolutions

**Check.** Fig. 5(a) shows a rise fit with a 72 ± 5 fs Gaussian and p. 8 gives 70 ± 8 fs across the K data. Energy and momentum values are stated without a reference measurement, which is a note only. The time figure is taken from the sample's own rise and so is an upper bound on the pump-probe cross-correlation.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5(a); p. 8
- **Summary:** Time response is fitted from data; other resolutions are stated.

### A-04: resonant pumping

**Claim (verbatim).** "The pump resonantly excites the A exciton at 1.6 eV" (p. 3; also p. 2 and p. 8)

**Internal evidence.** The only optical spectrum is at 300 K (Fig. 1(b), peak about 1.58 eV). No absorption or PL at 90 or 150 K is shown, and the pump stays at 775 nm at all three temperatures (p. 8).

**Literature.** Arora et al. [C-001], which the paper cites for the exciton energy, fit the monolayer A exciton with E0 = 1.658 eV, α = 5.67×10⁻⁴ eV/K, β = 330 K. E(T) = E0 − αT²/(T+β) gives 1.647 eV (90 K), 1.631 eV (150 K), 1.577 eV (300 K). The pump at 1.600 eV is then 23 meV above the exciton at 300 K, 31 meV below it at 150 K and 47 meV below it at 90 K. A 55 fs transform-limited Gaussian pulse has 0.441/55 fs = 8.0 THz = 33 meV FWHM in intensity, so at 90 K the line centre sits about 1.4 FWHM from the pump centre, where the pump spectral intensity is below 1 % of its peak. Linewidth raises the real overlap. The reference samples were exfoliated flakes on SiO2; this CVD flake on hBN can differ by a static offset, but the 70 meV shift between 300 K and 90 K is a property of the material's gap. Helmrich et al. [C-009] likewise find the neutral exciton of a monolayer (on sapphire, about 30 K) at 1652 meV.

**Alternatives.** Strain or dielectric environment could pull this flake's low-temperature exciton down towards 1.6 eV. Nothing in the paper measures it. The strong, sharply rising K signal at 90 K (Fig. 1(e),(f)) shows that the pump is still absorbed; its traces are normalized, so it does not show how strongly, or at what detuning.

**Standard practice.** A temperature series in resonantly pumped TR-ARPES tracks the resonance or measures it at each temperature (P-10). Neither is done.

**Strongest reading.** The pump is resonant at 300 K. At 90 and 150 K it is probably red-detuned by tens of meV.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(b); p. 8; C-001; C-009
- **Would settle it:** PL or reflectance of the measured spot at 90 and 150 K, and pump-photon-energy scans at those temperatures.
- **Summary:** Resonance is shown only at 300 K; literature puts the exciton 47 meV above the pump at 90 K.

### A-05: fluence and density

**Claim (verbatim).** "the estimated peak incident fluence ranged from approximately 40 to 225 µJ/cm2" (supplement p. 10)

**Internal evidence.** Stated inputs: 6.3 to 35.5 mW, 100 kHz, transmission 0.95, 27° incidence, Gaussian beam with 1/e² diameters 400 × 425 µm (radii wx = 200 µm, wy = 212.5 µm). The peak fluence of a Gaussian is F0 = 2 E cos θ / (π wx wy). At 6.3 mW: E = 63 nJ × 0.95 = 59.9 nJ; π wx wy = 1.335×10⁻³ cm²; F0 = 2 × 59.9 nJ × 0.891 / 1.335×10⁻³ cm² = 80 µJ/cm². At 35.5 mW: 450 µJ/cm². The quoted 40 and 225 equal E cos θ/(π wx wy), the average over the 1/e² ellipse, which is half the peak. If the diameters describe the footprint already projected on the tilted sample, cos θ should not be applied and the peak is 90-505 µJ/cm².

**Literature.** No source is needed for the Gaussian integral.

**Alternatives.** If 400 × 425 µm were the width of the two-photon YAG image and not yet converted to the beam (which is √2 wider), the correction would cancel the factor. The text says these are the beam diameters estimated assuming two-photon emission, so the conversion appears already made. The paper also notes spot-size uncertainty (p. 10), which does not cover this arithmetic.

**Standard practice.** The density estimate also uses 4/(n_s+1)² for a semi-infinite substrate (0.51). The stack is 30 nm hBN on a 50 nm Au mirror. A transfer-matrix estimate by this review (monolayer as a weak absorber, Au index 0.15+4.8i, hBN index 1.8 to 2.1, 25 to 35 nm, s polarization at 27°; polarization is not stated) gives a field factor of about 0.6 to 1.2 instead of 0.51.

**Strongest reading.** Relative fluences are as stated; absolute peak fluence is twice as high, and absorbed density is higher still. No conclusion rests on the absolute value: the temperature and fluence comparisons use the same nominal scale (pp. 3-4), and the excitonic argument rests on spectra and dynamics, not on the number (pp. 10-11).

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 10, stated power and spot size
- **Would settle it:** The authors' conversion of the YAG image to beam diameters, and an absorbance calculated for the Au/hBN stack.
- **Summary:** Stated power and spot size give a peak fluence twice the quoted one.

### A-06: excitonic regime

**Claim (verbatim).** "These observations support the assignment of exciton states as the dominant contribution to the photoemission signal" (supplement p. 11)

**Internal evidence.** Fig. 5 shows no large rigid shift of the Γ band at 90 K, 225 µJ/cm², and Fig. 2(a) shows fluence-independent K dynamics at 300 K. The signal also sits near 1.6 eV above the valence band (Fig. 1(d)), where excitons are expected.

**Literature.** Dendzik et al. [C-013] separate excitons from quasi-free carriers by core-level dynamics in bulk WSe2, a different observable from the one used here.

**Alternatives.** Partial ionization at the highest densities. The 90 K data do change with fluence (Fig. 2(d)), and the densities are higher than stated (A-05).

**Standard practice.** A linear-intensity check against fluence and linewidth against fluence would be usual (P-11); neither is shown.

**Strongest reading.** Excitons dominate at 300 K and low fluence; at the highest fluences the evidence is indirect.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 11; Fig. 2(d); C-013
- **Would settle it:** Signal amplitude, linewidth and peak energy against fluence at each temperature.
- **Summary:** Arguments hold at 300 K but do not test the highest densities at 90 K.

## Group A summary

- Verdicts: 3 Supported, 2 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-04, A-05
- Registry changes made in this phase: none
