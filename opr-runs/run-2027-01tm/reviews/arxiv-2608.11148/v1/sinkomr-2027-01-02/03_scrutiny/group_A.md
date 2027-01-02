# Group A: Samples, carriers and pinning

### A-01: Crystals span 0<=x<=1

**Check.** Fig. 1C plots carrier densities from x=0 to x=1; the preprint of ref [42] lists the growth and characterisation [C-007].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1C
- **Summary:** Fig. 1C shows samples over the full range.

### A-02: Cr content of studied samples

**Claim (verbatim).** "the studied samples are expected to exhibit the regime where Cr constitutes up to 0.5 at.% of the cations." (Methods, p28)

**Internal evidence.** S.I states 0.01≤y≤0.02 for the samples of Fig. S1, and Figs. S4 and S5 are for Pb0.58Sn0.4Cr0.02Te, i.e. 2 at.% of cations, four times the Methods bound.

**Literature.** Ref [42] (preprint) reports Cr–Te inclusions in samples with y>0.005 [C-007].

**Alternatives.** Nominal versus measured content could explain it; the paper does not say which the Supplement uses.

**Standard practice.** P-2 (same values everywhere) is not met.

**Strongest reading.** Samples contain Cr; the amount in each measured sample is not settled.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: S.I p. S2; Figs. S4, S5
- **Would settle it:** A table of measured x and Cr content for every sample in the figures.
- **Summary:** The Supplement gives Cr 1–2 % (y = 0.01–0.02) for the measured samples.

### A-03: Cr-Te inclusions do not affect transport

**Claim (verbatim).** "their amount is relatively small and hence they do not affect transport of our samples." (Methods, p28)

**Internal evidence.** No magnetization or hysteresis data are shown in this paper.

**Literature.** The preprint of ref [42] reports no hysteresis in its transport data, and reports elongated Cr–Te inclusions 10–50 µm long, up to 0.6 wt%, with magnetic transitions near 65, 170 and 265 K [C-007]. The paper here calls them nanoinclusions.

**Alternatives.** Inclusions could alter current paths or scatter carriers without hysteresis. The disappearance of the negative magnetoresistance near 170 K and its return near 275 K in the x=0.4 sample fall close to those magnetic temperatures; this is a coincidence worth testing, not an established cause.

**Standard practice.** P-3: no control crystal without inclusions is compared.

**Strongest reading.** A ferromagnetic anomalous Hall signal with hysteresis was not seen.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Methods p28; C-007
- **Would settle it:** Magnetization and magnetotransport on the same pieces, including a y<0.005 single-phase crystal.
- **Summary:** No hysteresis is reported, but influence on magnetoresistance is not tested.

### A-04: Carrier minimum n = 1e16 cm-3

**Check.** Fig. 1C minimum reads 0.8–1.4×10^22 m^-3 and Fig. 5D gives +1×10^22 m^-3 at 5–22 K; ref [42] preprint reports about 2×10^16 cm^-3 near x=0.4 [C-007]. Single-carrier Hall densities near compensation can misstate n; 'record' is relative to the authors' series.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1C, Fig. 5D
- **Summary:** Figs. 1C and 5D give about 1e16 cm-3 at low T.

### A-05: Cr pins E_F near the nodes

**Claim (verbatim).** "The combination of these two effects results in the pinning of the Fermi level in the vicinity of the nodal touching points across a wide range of composition." (Abstract, p2)

**Internal evidence.** Fig. 1C shows n changing from about 5×10^17 cm^-3 (x=0.29) to 1×10^16 (x≈0.39) to about 10^18 (x=0.45): two orders of magnitude inside the window. E_F is never measured against a node energy. For x=0.26, F≈5.3 T and m*=0.029 give E_F ≈ ħeF/m* = 0.1158 meV/T × 5.3 / 0.029 = 21 meV (parabolic) or twice that (linear), far above the 0.1–0.6 meV structure around the computed nodes (Fig. 11).

**Literature.** Ref [42] preprint supports pinning to the Cr level and near-complete compensation of vacancies by Cr at x≈0.4 [C-007]. It does not locate E_F relative to Weyl nodes.

**Alternatives.** The minimum follows from compensation and the n-to-p sign change that any series crossing from n-type to p-type must show.

**Standard practice.** P-5: one line of evidence (Hall density).

**Strongest reading.** Cr doping gives very low carrier density near the composition where the gap is expected to close.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1C, Fig. 7, Fig. 11; C-007
- **Would settle it:** E_F relative to the node energy from quantum oscillations or tunnelling on several compositions across 0.25–0.45.
- **Summary:** Low carrier density near x = 0.33–0.40 is shown; proximity to nodes across 0.25–0.45 is not.

### A-06: Window agrees with Lusakowski et al.

**Claim (verbatim).** "This unique trend extends over approximately 20 at.% of Sn composition (0.25 < x < 0.45), which is consistent with the work of Lusakowski et al." (Results, p8)

**Internal evidence.** Fig. 1C shows a V-shaped dip roughly between x=0.29 and 0.45; its edges are set by drawn guide lines.

**Literature.** The 2018 study reports a near-zero gap for 0.3<x<0.6 in its abstract [C-002]; the 2021 study gives a Weyl phase from 0.3 to 0.5 [C-003]. Both are calculations and neither gives 0.25.

**Alternatives.** A dip from compensation needs no Weyl phase.

**Standard practice.** P-2.

**Strongest reading.** The measured dip overlaps the calculated windows.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1C; C-002, C-003
- **Would settle it:** State the calculated interval of each cited work beside the measured one.
- **Summary:** The cited calculations give 0.3–0.6 or 0.3–0.5, overlapping but not equal to 0.25–0.45.

## Group A summary

- Verdicts: 2 Supported, 3 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-04
- Registry changes made in this phase: none
