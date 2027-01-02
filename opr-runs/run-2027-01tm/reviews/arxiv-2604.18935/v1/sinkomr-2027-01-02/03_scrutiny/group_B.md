# Group B: Neutron reflectometry

### B-01: Uniform nuclear SLD

**Claim (verbatim).** "the depth profile of the nuclear scattering length density (NSLD) is overall uniform, suggesting the high quality of the film" (p.2)

**Internal evidence.** Fig. 1b shows NSLD ≈2.0–2.2e-4 nm^-2 in MBAT–BAT, MnTe (≈2.15) and Cr2Te3.

**Literature.** With tabulated coherent scattering lengths [C-004] (Mn −3.75, Te 5.68, Bi 8.52, Sb 5.57 fm) the expected values, in 1e-4 nm^-2, are: MnTe 0.39, Bi2Te3 2.01, Sb2Te3 1.76, MnBi2Te4 1.63, Cr2Te3 2.01, Al2O3 5.72. Al2O3 and Cr2Te3 agree with the plot. MnTe does not: 2.15 is 5.6 times the expected value. The MnTe figure is low because Mn has a negative scattering length that nearly cancels part of Te.

**Alternatives.** Replacing most of the Mn by Bi or Sb would raise the value, but then the layer is not MnTe. A wrongly assigned or constrained layer in the fit model, or a profile from a different film, would also do it. The text excludes none.

**Standard practice.** Fitted SLDs compared with bulk values, with reflectivity data, model and uncertainties shown (P-19, P-2).

**Strongest reading.** The plotted nuclear profile is flat. A flat profile here is a sign that something is wrong with the model or the layer identification, not a sign of quality: a large step is expected at the MnTe boundary.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1b; C-004
- **Would settle it:** R+ and R− data with the fitted layer table (thickness, roughness, NSLD, MSLD) and a refit with MnTe fixed near 0.39e-4 nm^-2.
- **Summary:** The plotted NSLD of the MnTe layer is about 5.6 times that of MnTe, so a flat profile does not indicate quality and the layer assignment is in doubt.

### B-02: Interface-driven magnetism in the MBAT–BAT stack above 200 K

**Claim (verbatim).** "Robust magnetism has been confirmed, where it is evident the MBAT-BAT stack displays interface-driven exchange coupling at technologically relevant temperatures exceeding 200 K." (p.2)

**Internal evidence.** In Fig. 1b the MSLD at all three temperatures is zero from 14.3 to about 16.5 nm, most of the MBAT–BAT region (14.3–18.8 nm). It rises toward the MnTe value through the boundary, reaching roughly half the MnTe plateau near 18.8 nm. That is the shape of a rough or graded interface; there is no extra moment at the boundary and no uncertainty band. The moment is largest in the Cr2Te3 buffer. At 200 K what remains is in MnTe and Cr2Te3. No moment is seen in most of the region that should hold the septuple layers, even at 2 K.

The MnTe plateau itself is large. The right axis is the magnetization equivalent of the left axis (1000 emu cm^-3 corresponds to 2.85e-4 nm^-2, and the two axes are in that ratio), so the ×10 curves must be divided by 10: the MnTe moment is ≈42 emu cm^-3 at 2 K. Bulk-like epitaxial MnTe has a net moment of ≈0.04 µB per Mn at 6 T [C-002], about 7 emu cm^-3 (0.04 × 9.27e-24 J/T × 2 Mn / 1.0e-28 m^3 = 7.4e3 A/m), and less at the 4.5 T used here. It is also three times smaller at 200 K than at 2 K, unlike the weakly temperature-dependent transverse response of an antiferromagnet.

**Literature.** MnTe is an in-plane antiferromagnet with compensated moments [C-002].

**Alternatives.** (i) Interface roughness smearing the MnTe signal into the neighbouring layer; (ii) Cr diffusion or a Cr-rich region; (iii) a fit-model artefact, given B-01. None is excluded.

**Standard practice.** Fits with and without an interfacial magnetic layer, with confidence bands; a reference film without MnTe or without Cr2Te3 (P-19, P-20, P-7).

**Strongest reading.** A net in-plane moment under 4.5 T resides mainly in the buffer and in the layer modelled as MnTe, with at most a tail of about 2 nm into the (Bi,Sb)2Te3 side.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 1b; C-002
- **Would settle it:** PNR model comparison with error bands, showing whether a moment in the MBAT–BAT layer is required by the data.
- **Summary:** Fig. 1b shows no moment in most of the MBAT–BAT region, only a boundary tail; the signal is in the buffer and the MnTe layer.

### B-03: Cr2Te3 buffer aligns MnTe moments

**Claim (verbatim).** "Importantly, the choice of an ultrathin ferromagnetic Cr2Te3 buffer promotes the preferential alignment of the magnetic moments in the antiferromagnetic MnTe." (p.2)

**Internal evidence.** No film without the buffer is compared. The Bi2Te3-buffered films mentioned in Methods show no PNR data in the main text.

**Literature.** Cr2Te3 films are ferromagnetic with a Curie temperature of about 180 K [C-003].

**Alternatives.** Cr interdiffusion into MnTe, or an artefact of the fit (B-01).

**Standard practice.** A buffer control (P-7).

**Strongest reading.** The modelled MnTe moment follows the buffer moment in temperature.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p.2; Fig. 1b
- **Would settle it:** PNR on a MnTe film with and without the Cr2Te3 buffer.
- **Summary:** No buffer control is shown.

### B-04: PNR measures the out-of-plane component

**Claim (verbatim).** "PNR scattering is used to directly measure the OOP component of magnetic moments as well" (p.6)

**Internal evidence.** The next sentences of the same section say "PNR is natively sensitive only to the IP component of magnetization".

**Literature.** Refs. [21]–[25] were not opened; none is needed to see the internal conflict. Specular neutron reflection is insensitive to the magnetization component along the momentum transfer.

**Alternatives.** "Measure" may mean inferring an out-of-plane moment from a missing in-plane signal; see B-05.

**Standard practice.** Out-of-plane moments are inferred, or measured by magnetometry.

**Strongest reading.** PNR constrains the in-plane component only.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Methods, PNR paragraph
- **Would settle it:** rewording.
- **Summary:** The paper's own Methods say PNR senses only the in-plane component.

### B-05: Overlap of R+ and R− detects PMA

**Claim (verbatim).** "PMA is detected when the spinup (R+) and spin-down (R−) reflectivities overlap at low fields, indicating that the magnetization is perpendicular to the film plane" (p.6)

**Internal evidence.** Methods also state that "SA = 0 designating the absence of magnetic moment in the system".

**Literature.** None needed: a null splitting has several causes.

**Defence.** The out-of-plane field loops with remanence in Fig. 2b (to 100 K) give independent evidence of perpendicular anisotropy, so the weak inference here leaves that conclusion standing.

**Alternatives.** No ordered moment; antiparallel or multidomain in-plane magnetization; paramagnetism at low field. All give R+ = R−.

**Standard practice.** An independent out-of-plane magnetometry loop.

**Strongest reading.** Overlap at low field with splitting at high field shows there is no net in-plane remanent moment.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Methods; Fig. 2b
- **Would settle it:** out-of-plane and in-plane magnetometry of the same film.
- **Summary:** Overlapping reflectivities also occur with no net moment, so they do not by themselves show perpendicular magnetization.

### B-06: Field-dependent PNR confirms PMA

**Check.** The evidence is Fig. S3, not supplied. The inference it would use is the one in B-05. Perpendicular anisotropy is also indicated by the remanent Hall loops of Fig. 2b, so no conclusion depends on Fig. S3 alone.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S3 not supplied
- **Would settle it:** Fig. S3 and an out-of-plane magnetometry loop.
- **Summary:** Evidence is only in unavailable supplementary material.

### B-07: Reproducibility on a second sample

**Check.** Fig. S4 was not supplied.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S4 not supplied
- **Would settle it:** Fig. S4.
- **Summary:** Evidence is only in unavailable supplementary material.

## Group B summary
- Verdicts: 0 Supported, 0 Partially Supported, 3 Unsupported, 2 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: B-02
- Registry changes made in this phase: none
