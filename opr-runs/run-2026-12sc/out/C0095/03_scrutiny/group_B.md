# Group B: Coherent oscillations in CsV3Sb5

### B-01: pump-induced momentum shift

**Check.** Fig. 2c shows a step from 0 to about 9×10⁻³ Å⁻¹, matching the text. With the slope of the fit in Fig. 2b, about 2.7 eV Å read from the plot, this is about 24 meV. The fit model is in the unsupplied SM, which does not affect the step height.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The shift is visible in Fig. 2c.

### B-02: coherent oscillations from a 3.1 THz amplitude mode

**Claim (verbatim).** "we identify coherent oscillations driven by a 3.1 THz CDW amplitude mode" (p. 2)

**Internal evidence.** The β-band PSD has a maximum at 3.25 THz (about 0.28 meV²/THz at high fluence, Fig. 2e) and at 3.33 THz (about 0.44 at low fluence, Fig. 3c), above off-peak levels of roughly 0.04–0.05. The KV3Sb5 β spectrum has a smaller point at 3.23 THz (Fig. 4b). The nominal 3.1 THz differs from the plotted maxima by less than one frequency bin (0.25–0.33 THz). Raw residuals are in Fig. 2d.

**Literature.** Raman work reports an A1g CDW amplitude mode at about 105 cm⁻¹ [C-002, C-003]; coherent phonon reflectivity reports 3.1 THz [C-004].

**Alternatives.** Noise: unlikely, since the peak recurs in two fluences. A zone-folded or uniaxial-order mode at the same frequency: not excluded by this data set; see B-05.

**Standard practice.** The total time resolution, below 300 fs (about 280 fs in the instrument paper [C-006]), is close to the 310–320 fs period (P-13). For a Gaussian response of FWHM τ the amplitude factor is exp[−(πfτ)²/(4 ln 2)], about 0.07 at 3.1 THz and 0.62 at 1.3 THz for τ = 280 fs (calculation; very sensitive to τ). Plotted 3.1 THz amplitudes are therefore likely far below the lattice-driven ones. This does not remove the peak and cancels in ratios between bands measured with the same response. The paper does not mention it.

**Strongest reading.** A coherent oscillation near 3.2 THz is present in the CsV3Sb5 β band, at the frequency of the known amplitude mode.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 2e, 3c; C-002; C-003
- **Summary:** The β-band peak recurs at two fluences and matches the known amplitude-mode frequency.

### B-03: 1.3 THz folded phonon

**Check.** The 1.25–1.33 THz peak is the strongest in Figs. 2e and 3c. Ref. [33] assigns a 1.3 THz coherent mode to an L2⁻ phonon involving Cs motion along c [C-004].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The cited coherent-phonon work gives this assignment.

### B-04: frequency matches the Raman amplitude mode

**Check.** 103 cm⁻¹ × 0.02998 THz per cm⁻¹ = 3.09 THz. Ref. [31] reports the A1g amplitude mode at 105 cm⁻¹ (3.15 THz) [C-003]; ref. [30] identifies a mode in this range that softens and broadens as an amplitude mode [C-002]. Both agree with the plotted maxima within one bin.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The frequencies agree within the Fourier bin width.

### B-05: temperature dependence identifies the mode

**Claim (verbatim).** "This pronounced temperature dependence is atypical of a conventional phonon" (p. 3)

**Internal evidence.** At 70 K the 3.0–3.25 THz points fall to about 0.04, near the floor, while the 1.25 THz peak drops only from about 1.72 to 1.25 meV²/THz (Fig. 2e). Two temperatures are shown.

**Literature.** Raman data show strong broadening of the amplitude mode on warming [C-002, C-003]. Ref. [33], which the paper cites here, reports that the coherent 3.1 THz response appears only below about 60 K, and attributes it to uniaxial order, not to the amplitude mode [C-004]. Raman work that the paper also cites [30] disputes that reading: it reports that the mode survives above 60 K, overdamped, with no clear evidence for two transitions [C-002].

**Alternatives.** A mode tied to a lower-temperature (about 60 K) order would also be absent at 70 K. The two temperatures in this paper cannot separate this from amplitude-mode damping; the separation rests on [30], and the paper does not mention the differing reading in [33].

**Standard practice.** A temperature series through 60 K with frequency and linewidth (P-16).

**Strongest reading.** The 3.1 THz response is strongly temperature dependent, as an order-parameter-related mode would be; with the Raman result in [30] this favours the amplitude-mode assignment, but the paper's own two temperatures do not by themselves exclude the reading in [33].

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2d,e; C-002; C-004
- **Would settle it:** PSD at several temperatures between 15 and 90 K, tracking frequency and width.
- **Summary:** Two temperatures alone do not exclude the onset-near-60-K reading of cited work, which Raman data dispute and the paper does not discuss.

## Group B summary

- Verdicts: 4 Supported, 1 Partially Supported
- Claims that other groups depend on: B-02
- Registry changes made in this phase: none
