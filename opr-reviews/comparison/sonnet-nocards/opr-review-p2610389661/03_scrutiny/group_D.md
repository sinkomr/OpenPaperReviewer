# Group D: X-ray emission spectroscopy and the local moment

### D-01: XES measures the local moment

**Check.** Kβ' satellite intensity is a recognised measure of the 3d spin state: Vankó et al. state that Kβ and Kα line shapes "can be used as quantitative probes of the spin state" [C-004, abstract only]; Rueff et al. read the loss of the satellite in FeS as a high-spin to low-spin transition [C-005]. IAD was introduced in [27] (C-012, abstract). The statement is standard for localized 3d spins in insulating references; its extension to a metal is treated in D-02.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### D-02: XES tracks the total moment including itinerant electrons

**Claim (verbatim).** "tracking the total magnetic moment of the iron atoms — encompassing both localized and itinerant contributions — as the electronic bandwidth increases under compression" (Results)

**Internal evidence.** Asserted. Fig. 3 shows Kβ' weight falling, not what part of the spin it comes from. The Discussion concedes that "the IAD of the Kβ line is also sensitive to Fe–S covalency". The calibration reference is FeS2 (S = 0), a low-spin Fe(II) disulfide with S-S dimers, whose bonding differs from BaFe2S3. No intermediate-spin or high-spin sulphide reference is measured. No absolute S0 is stated.

**Literature.** The calibration sources are insulating molecular compounds [C-004] and Fe-S under pressure [C-005]; a statement that itinerant electrons contribute to Kβ' in proportion to their spin is not made in the sources I read.

**Alternatives.** A decrease of Kβ' weight from a pressure-induced spin-state crossover (as in FeS [C-005] and as discussed for BaFe2Se3 [C-003], where S = 1 is proposed), covalency, or screening in the metallic state.

**Standard practice.** References spanning the expected spin values with similar ligands; a check of covalency effects (P-24, P-5).

**Strongest reading.** Kβ' weight is a measure of the instantaneous 3d spin relative to the ambient state, with the reference and covalency caveats; whether itinerant spin is counted is not established.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Discussion; C-004; C-005
- **Would settle it:** Kβ XES on a metallic Fe sulphide of known moment, or a multiplet calculation with covalency.

### D-03: Half at 5 GPa, 30% at 8 GPa

**Claim (verbatim).** "By 5 GPa, the local moment is already reduced to half its ambient-pressure value, and at 8 GPa it falls to 30% of its initial value" (Results; Fig. 3b)

**Internal evidence.** Read from Fig. 3b (error bars about ±0.1): S/S0 ≈ 0.93 (0 GPa), 1.0 (1.8), 0.6 (3.2), 0.55 (5.3), 0.30 (7.1), 0.43 (9.4), 0.25 (12), 0.2 (14.1), 0.13 (17.7), 0.15 (20.1). No spectrum was taken at 8 GPa; the neighbouring points are 0.30 (7.1) and 0.43 (9.4), and the plotted guide line gives about 0.43 at 8 GPa. The value 0.93 at 0 GPa and 1.0 at 1.8 GPa shows that S0 is not exactly a single point.

**Literature.** none needed.

**Alternatives.** Not applicable; a numerical reading.

**Standard practice.** Values quoted at measured pressures with errors (P-3, P-17).

**Strongest reading.** S/S0 is about 0.55 at 5.3 GPa, about 0.3 at 7.1 GPa and about 0.4 at 9.4 GPa, each within about ±0.1.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b
- **Would settle it:** a table of S/S0 with errors at each pressure.

### D-04: "Dramatic and continuous suppression"

**Check.** The decline is clear from ambient to above 10 GPa. The data are not smooth: 1.0 at 1.8 GPa falls to 0.6 at 3.2 GPa (a step of 0.4 over 1.4 GPa), is flat from 3.2 to 5.3 GPa, and the 9.4 GPa point (0.43) is above the 7.1 GPa point (0.30). With ±0.1 errors the data are compatible with a monotonic decrease, but "continuous" and "decreases steadily" describe the dashed guide line rather than the points. Spectra at only ten pressures; the inset of Fig. 3a shows Kβ' differences of a few hundredths of the main-line height.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a,b
- **Would settle it:** a finer pressure mesh and tabulated IAD values.

### D-05: Local moment suppressed by nearly 80%

**Claim (verbatim).** "the local iron magnetic moment is suppressed by nearly 80%" (Abstract; Results, plateau near 20% above 10 GPa)

**Internal evidence.** The plateau of S/S0 is 0.25, 0.2, 0.13, 0.15 at 12-20 GPa (D-03), so a reduction of about 75-85% in the metallic regime above 12 GPa, within the errors. At pressures where the neutron data show order (up to 7.7 GPa) the reduction is at most about 70% (S/S0 ≈ 0.3 at 7.1 GPa). Error bars are photon-counting only (Fig. 3 caption); they do not include the IAD reference, window or normalisation. Data are at 300 K only.

**Literature.** The IAD method [C-012] has been applied to Fe-S and Fe-Ni systems; the reference here (FeS2) differs from the sample (D-02). For BaFe2Se3 the same group reports a local moment that "roughly stabilizes at a non-zero value" [C-003].

**Alternatives.** A spin-state crossover rather than a loss of local moment; covalency (D-02); T dependence not measured.

**Standard practice.** Error bars that include normalisation and window choice; robustness to the integration window (P-4, P-11).

**Strongest reading.** The Kβ' weight above 12 GPa is about 15-25% of its ambient value, which in the paper's calibration corresponds to a loss of about 75-85% of the local spin; at the pressures where order persists the loss is up to about 70%.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a,b; C-012
- **Would settle it:** IAD with several windows and low-T spectra across TN.

### D-06: Orbital-selective mechanism

**Claim (verbatim).** "This dichotomy points to an orbital-selective mechanism, where specific Fe 3d electrons remain localized to sustain magnetism while others delocalize to form the itinerant and superconducting state." (Abstract; Results; Discussion; title "evidence for orbital-selective delocalization")

**Internal evidence.** The two datasets are the ordered moment (≤20 K) and the XES moment (300 K). Neither probe resolves orbitals, and the Discussion says so: the picture is "the most natural interpretation of our observations rather than a direct measurement". On the paper's scale (S0 taken as 4 µB, the value assumed by the same group for BaFe2Se3 [C-003]; this paper does not state S0) the local moment at 7.1 GPa is about 1.2 µB, close to the ordered 1.3 µB at 7.7 GPa. At ambient pressure the two already differ by a factor of about 3. So at the pressures where order persists the data show convergence of local and ordered moments, not a divergence, which is also what a spin-state change would give.

**Literature.** Orbital-selective Mott pictures for BaFe2X3 are proposed in refs 17-21; for BaFe2Se3 the same group proposes the alternative that a crystal-field change leads to S = 1 [C-003]. In FeS the Kβ' loss is a spin-state transition [C-005].

**Alternatives.** (i) A high-spin to intermediate-spin crossover; (ii) covalency; (iii) temperature dependence of the XES moment between 300 K and 10 K; (iv) different pressure scales (A-03). The paper rules out none of these by measurement.

**Standard practice.** An orbital-resolved probe or a calculation of the XES spectra for the competing states (P-8, P-24).

**Strongest reading.** The data are compatible with a partial loss of local spin while magnetic order survives to 7.7 GPa, as an orbital-selective picture would give, but do not distinguish it from a spin-state crossover or covalency.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Discussion; C-003; C-005
- **Would settle it:** orbital-resolved data (or spectral simulations) that separate S = 2 to S = 1 from orbital-selective delocalization.

## Group D summary

- Verdicts: 1 Supported, 5 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-05, D-06 (F-02, F-03, F-05)
- Registry changes made in this phase: none
