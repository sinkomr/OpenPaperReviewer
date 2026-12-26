# Group A: Samples and structure

### A-01: XRR roughness below 0.4 nm

**Check.** Fig. 1(a) shows well-resolved Kiessig fringes out to 2θ ≈ 12° for both samples, with fits that track the data; persistent fringes at high angle are what sub-nm roughness gives. Fit parameters are not tabulated (P-3), so the 0.4 nm figure cannot be re-derived, but nothing in the figure contradicts it. It is shown for two of the eight thicknesses only (see A-06).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** XRR fringes and fits in Fig. 1(a) are consistent with sub-nm roughness for the 4 and 25 nm samples; fit parameters not given.

### A-02: Continuous Pt that passivates Cu

**Claim (verbatim).** "the 2 nm thick Pt layer exhibits a maximum roughness of 0.3 nm, confirming continuous film growth that effectively passivates the Cu interlayer against oxidation from air." (p. 5)

**Internal evidence.** The evidence is an XRR roughness value. Roughness says how rough the Pt surface is, not whether the film is pinhole-free, and it does not test passivation. The paper's own EELS profile (Fig. S2(b), p. 20, read at 300 dpi) shows the Pt peak at only ≈ 88 at.%, a Cu–Pt overlap of ≈ 2 nm (the two cross at ≈ 50 % near 15.5 nm), ≈ 5 % Cu at 17–18 nm (on the surface side of the Pt peak) and ≈ 1–2 % O at the surface. A 2 nm Pt layer intermixed over a width comparable to its thickness is better described as a graded CuPt region than as a distinct continuous Pt film. No direct test of oxidation after air exposure (XPS, ageing of the resistance) is reported. The supporting evidence that Cu is not oxidised comes from EELS (A-07), not from this XRR argument.

**Literature.** Ding et al. 2020 [C-009] used an extra MgO cap specifically to prevent Cu oxidation and tested it via the absence of the effect; capping is a standard approach, but its sufficiency for 2 nm sputtered Pt is not established by a citation here.

**Alternatives.** Partial oxidation of Cu at Pt pinholes or through an intermixed CuPt surface region is not excluded by XRR; the EELS O signal in the Cu layer is near zero (Fig. S2(b)), which argues against bulk oxidation of the Cu at the time the lamella was prepared.

**Standard practice.** A passivation claim is normally backed by XPS depth profiling or by stability of sheet resistance over time in air (P-11, P-24). Neither is shown.

**Strongest reading.** XRR shows a smooth top surface, and the EELS profile shows no detectable oxygen in the Cu layer of the imaged sample; whether the Pt is continuous and whether it passivates over time is not shown, and the Cu/Pt interface is intermixed over ≈ 2 nm.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(a), p. 5; paper: Fig. S2(b), p. 20
- **Would settle it:** XPS depth profile or Cu L3-edge EELS fine structure across the Cu/Pt region of an air-exposed device, plus Rxx versus time in air.
- **Summary:** Roughness does not establish continuity or passivation; EELS shows ≈2 nm Cu–Pt intermixing; only the absence of detectable O in Cu is shown.

### A-03: Epitaxial CoO on MgO

**Check.** The HAADF image (Fig. 1(b)) shows lattice-resolved CoO continuous with MgO and an FFT inset with a single set of spots; GPA (Fig. 1(c)) shows ε ≈ 0 in CoO relative to MgO, i.e. CoO strained to the substrate. CoO (a ≈ 4.26 Å) on MgO (4.21 Å) is a ~1 % mismatch (recalled bulk values, not verified in this run), consistent with coherent growth.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** HAADF, FFT and GPA (Fig. 1(b,c)) show coherent epitaxial CoO on MgO.

### A-04: Epitaxial Cu on CoO

**Check.** The FFT inset of Fig. 1(b) shows Pt/Cu spots aligned with the CoO/MgO spots, and GPA gives a uniform ≈ −15 % εxx in Cu relative to MgO, which matches the Cu/MgO lattice ratio (3.615/4.21 − 1 ≈ −14 %, recalled bulk values), i.e. relaxed cube-on-cube Cu. The image is of one sample whose tCu is not stated (Q-17).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** FFT alignment and a GPA strain matching relaxed Cu support an epitaxial Cu/CoO relationship for the imaged sample.

### A-05: Misfit dislocations at ≈1.3 nm spacing

**Check.** For relaxed cube-on-cube Cu on CoO the misfit is f = (4.26 − 3.615)/4.26 ≈ 0.15; an edge dislocation array with Burgers vector b = a/2⟨110⟩ projected in-plane, b_edge ≈ a_Cu/2 ≈ 0.18–0.21 nm, gives spacing D = b/f ≈ 1.2–1.4 nm — consistent with the reported 1.3 nm (calculation with recalled lattice constants). Fig. 1(c) shows periodic features at the interface marked "dislocations". The spacing value is not measured on the figure itself (no profile), but the order of magnitude is right for the mismatch.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The ≈1.3 nm spacing agrees with D = b/f ≈ 1.2–1.4 nm for the ~15 % Cu/CoO misfit; GPA shows periodic interface features.

### A-06: All samples comparable in interface quality

**Claim (verbatim).** "This step ensures that all samples are comparable in terms of interfacial quality and layer continuity prior to transport characterization." (p. 4)

**Internal evidence.** XRR is shown for two samples (4 and 25 nm); TEM/EELS for one sample of unstated thickness (Fig. 1(b), S2). The six other transport samples (0, 1, 2, 3, 5, 6 nm) have no structural data shown. In particular, layer continuity of the 1–3 nm Cu layers — the region where the sinusoid stays near zero and the paper locates the sign change — is not examined, and the calibration bilayer with 3 nm Cu shows a resistivity 5× the FS estimate (SI-3, p. 19), which the paper ascribes to oxidation but which could also reflect discontinuity.

**Literature.** Not needed.

**Alternatives.** Thickness-dependent continuity, roughness or intermixing in the thinnest Cu layers would change both the current split and the interface, independently of any orbital mechanism.

**Standard practice.** XRR (or at least sheet resistance) on every sample of a thickness series is routine (P-13, P-17).

**Strongest reading.** Two representative samples have smooth interfaces; one sample is epitaxial.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1(a), p. 4–5; paper: SI-2, SI-3
- **Would settle it:** XRR fits and measured sheet resistance for all eight samples.
- **Summary:** Structural data exist for 2 of 8 samples (XRR) and one unspecified sample (TEM); comparability of the thin-Cu samples is not shown.

### A-07: No significant oxidation of Cu at CoO/Cu

**Claim (verbatim).** "The EELS elemental maps and corresponding atomic fraction profiles ... show that within the experimental resolution no significant oxidation of the Cu layer at the CoO/Cu interface can be observed." (SI-4, pp. 19–20)

**Internal evidence.** Fig. S2(b): O falls from ≈ 50 at.% to ≈ 0 between ≈ 8 and 10 nm while Cu rises from ≈ 0 to ≈ 98 % between ≈ 8.5 and 10 nm; O in the Cu plateau (10–14 nm) is ≈ 0. So no oxygen is detected within the Cu layer beyond the ≈ 1–1.5 nm transition width. The transition width is comparable to what probe size, delocalisation and lamella thickness give, and the "experimental resolution" is not stated (P-24). Whether the Cu atoms in the first monolayer are bonded to O therefore cannot be judged from these profiles, nor is O-K or Cu-L fine structure analysed. The tCu of the imaged sample is not stated (the Cu plateau is ≈ 6 nm, so probably 6 nm).

**Literature.** Ding et al. 2025 [C-011] attribute the Cu/CoO orbital effect to a "diffuse interface" with an oxygen gradient seen by XPS — a different, polycrystalline stack, but it shows what kind of evidence identifies interfacial oxygen.

**Alternatives.** A sub-nm oxidised Cu layer at the interface would be below this resolution; that does not contradict the claim, which is qualified "within the experimental resolution".

**Standard practice.** Stating spatial and energy resolution; fine-structure analysis to separate Cu⁰ from Cu⁺/Cu²⁺ (P-24) — needed for the mechanism claims (D-09), optional for this claim as qualified.

**Strongest reading.** As written, with its qualification: no oxygen above the detection limit inside the Cu layer of the imaged sample, with a ≈ 1–1.5 nm CoO/Cu transition.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. S2(b), p. 20
- **Summary:** Fig. S2(b) shows no O inside the Cu layer, with a ≈1–1.5 nm transition; the qualified claim holds for the imaged sample.

### A-08: No significant CuO layer at Cu/Pt

**Claim (verbatim).** "Looking at the Cu/Pt interface, we do not see the formation of a significant CuO layer [21, 36]." (pp. 9–10)

**Internal evidence.** Fig. S2(b) shows O ≈ 0 across the Cu/Pt transition (14–17 nm) and ≈ 1–2 % only at the outer surface (17.5–20 nm). That supports the observation for the imaged sample. The sentence does not cite Fig. S2.

**Literature.** The two references cited do not concern a Cu/Pt interface: [21] studies CoO/Pt and CoO/Cu* [C-008], and [36] studies Cu*/CoO/Co and SiN/Cu/CoO/Co [C-011]. Neither can support an observation on this paper's Cu/Pt interface; the citation should point to Fig. S2.

**Alternatives.** None needed for the narrow observation.

**Standard practice.** As A-07.

**Strongest reading.** No oxygen is detected at the Cu/Pt interface of the imaged sample.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. S2(b), p. 20; C-008; C-011
- **Summary:** Fig. S2(b) shows no O at Cu/Pt; the cited [21, 36] do not address a Cu/Pt interface (citation-form issue only).

## Group A summary

- Verdicts: 6 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-02, A-07, A-08
- Registry changes made in this phase: none
