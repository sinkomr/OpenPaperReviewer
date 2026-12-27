# Phase 3: Group C, Raman, CDW and material quality

### C-01: CDW amplitude mode

**Check.** Fig. 2c, d shows a broad mode near 90 cm^-1 and a weak feature near 195 cm^-1 growing on cooling, as for monolayer NbSe2 [C-003].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2c, d; C-003
- **Summary:** The amplitude mode is plain in the raw spectra.

### C-02: TCDW of 177 K

**Claim (verbatim).** "enhanced charge density wave (CDW; CDW transition temperature TCDW ≈ 177 K)" (Abstract)

**Internal evidence.** Fig. 2e: IA = 0.28±0.08 at 130 K, 0.12±0.13 at 150 K, 0.00±0.09 at 170 K, then within 0.07 of zero. The point at 150 K is already within its error of zero. The 170 K point is exactly zero, which is what the reference spectrum itself gives; if so, T0 = 170 K lies below the quoted 177 K, against the method's condition T0 > TCDW (inference; T0 is not stated). The curve is 'a guide to the eye' yet 177.0 K is quoted with no uncertainty.

**Literature.** The method is that of Xi et al., who report 145±3 K for exfoliated monolayer [C-003].

**Alternatives.** A lower TCDW with a soft-mode background or laser heating; a different reference temperature or integration window would move the zero.

**Standard practice.** State T0, window and fit, give an uncertainty, and use more temperatures near the transition (P-6, P-15).

**Strongest reading.** CDW order is far above the bulk 33 K, with onset between about 140 and 190 K. The '≈' and the 'guide to the eye' wording (Fig. 2e) do not give the precision; the enhancement over bulk (Fig. 2c-e) survives, so the headline value is narrowed, not lost.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2e and Methods p. 21; C-003
- **Would settle it:** IA(T) with T0 well above 200 K, several windows, and a fitted TCDW with uncertainty.
- **Summary:** Data fix TCDW only to tens of kelvin; 177 K is a guide-curve intercept.

### C-03: TCDW of hBN/NbSe2

**Claim (verbatim).** "Similar results are observed on 1L-NbSe2 grown at the hBN/SiO2 interface (Extended Data Fig. 10, TCDW ≈ 185.1 K)." (p. 9, ED Fig. 10)

**Internal evidence.** ED Fig. 10c: IA rises from 50 to 70 K and the drawn 'mean field' curve has a maximum near 75 K, which a mean-field order parameter does not have. Error bars are about ±0.15; 170 K is consistent with zero; 190 K is exactly zero. The caption calls the sample graphene/NbSe2.

**Literature.** Same method as [C-003].

**Alternatives.** Baseline or reference drift; heating.

**Standard practice.** As for C-02 (P-13, P-15).

**Strongest reading.** hBN/NbSe2 shows a CDW mode up to roughly 150-190 K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: ED Fig. 10c
- **Would settle it:** Refit with a physical order-parameter form and quote an uncertainty.
- **Summary:** The fit is non-monotonic and 185.1 K has no uncertainty.

### C-04: Graphene tensile strain from blue shift

**Claim (verbatim).** "Both the G and 2D bands of the graphene on top of NbSe2 exhibit pronounced blue shifts compared to graphene on SiO2 (Fig. 2f and Supplementary Fig. 4), indicating high tensile strain levels of graphene (greater than approximately 0.6%)" (p. 9, Fig. 2f)

**Internal evidence.** Fig. 2f shows graphene G and 2D moving to higher wavenumber on NbSe2: about +17 and +26 cm^-1 at 300 K, +12 and +21 at 25 K (±3).

**Literature.** Tensile strain softens these modes and compression hardens them [C-002, C-001]. The paper's ref. 28 reports G and 2D blue shifts of graphene on an acceptor that it attributes to charge transfer, with strain below 0.2% [C-011]. Ref. 27 assigns slopes 2.2 (strain) and 0.75 (hole doping). Decomposing the 300 K shifts: 17 = s + d, 26 = 2.2 s + 0.75 d, so s = +9 and d = +8 cm^-1, a hardening from compression together with hole doping (25 K: s = +8, d = +4).

**Alternatives.** Hole doping by the high-work-function NbSe2 and compression on cooling from growth. A lattice-mismatch stretch would give the opposite sign.

**Standard practice.** Vector decomposition as in ref. 27 (P-14).

**Strongest reading.** Graphene on NbSe2 is stiffened, consistent with compressive strain (of order 0.1-0.4%) plus hole doping. Minor: no statement in the abstract or the p. 13 conclusion uses the strain; CDW, epitaxy and superconductivity rest on Figs. 2b-e and 3.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2f and p. 9; C-001; C-002; C-011
- **Would settle it:** Strain-doping decomposition over a map, with calibrated diffraction of the graphene spacing.
- **Summary:** A blue shift indicates compression or doping, the opposite of the stated tensile strain.

### C-05: Clean, bubble-free interfaces

**Claim (verbatim).** "the resulting interfaces are atomically clean and free of bubbles" (p. 9)

**Internal evidence.** No image of a graphene interface is shown. One hBN cross section (Fig. 1e) covers a few tens of nm.

**Literature.** Self-encapsulating growth can give clean interfaces [C-006]; that does not show it for these samples.

**Alternatives.** Trapped salt, oxide or selenium residues and bubbles at micrometre scale.

**Standard practice.** AFM topography over large areas and cross sections of both templates (P-7).

**Strongest reading.** The interface in the imaged hBN region is sharp.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 9 and Fig. 1e
- **Would settle it:** Large-area AFM and several cross sections for each template.
- **Summary:** Cleanliness and absence of bubbles are asserted, not measured.

### C-06: High material quality

**Claim (verbatim).** "which are sensitive to disorders and are indicative of well-structured material" (Abstract)

**Internal evidence.** A CDW mode and a superconducting transition are seen. But the Hall bar R(T) falls only from about 190 Ω at 190 K to 150 Ω (RRR 1.3; about 1.4 extrapolated to 300 K), and Tc is about 1 K (Figs. 3d, e).

**Literature.** Earlier CVD monolayer NbSe2 reached RRR 2.0 with Tc 1.0 K [C-004]; confinement-grown monolayers reach onset Tc 2.8 K [C-006]. The paper's ref. 34 quotes RRR 5-10 for its exfoliated flakes, mostly thicker than one layer [C-005]. Disorder suppresses CDW order [C-013].

The Tc matches that earlier film, so the shortfall is in RRR.

**Alternatives.** Transfer damage, or graphene proximity, may lower RRR and Tc without growth disorder; neither is tested on as-grown film.

**Standard practice.** Report RRR, sheet resistance and mean free path and compare (P-9, P-16).

**Strongest reading.** The film is ordered enough to show CDW and superconductivity; transport after transfer indicates substantial scattering.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3d, e; C-004; C-006
- **Would settle it:** Sheet resistance, RRR and Hall mobility on several devices, against an exfoliated control made the same way.
- **Summary:** CDW is present, but RRR near 1.3 and Tc near 1 K do not show low disorder.

### C-07: Quality surpassing exfoliated

**Claim (verbatim).** "exhibits exceptional crystalline quality, as manifested by the robust CDW signatures comparable to, or even surpassing, those of exfoliated 1L-NbSe2" (p. 9)

**Internal evidence.** The comparison rests on TCDW 177 and 185 K against 145 K, both guide-curve intercepts with large scatter (C-02, C-03). No exfoliated sample was measured in the same set-up.

**Literature.** Xi et al.: 145±3 K for exfoliated monolayer [C-003].

**Alternatives.** Graphene charge transfer, strain, substrate and analysis choices can shift TCDW.

**Standard practice.** A side-by-side exfoliated reference (P-7, P-9).

**Strongest reading.** CDW signatures are comparable to exfoliated monolayer; surpassing is not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2e; C-003
- **Would settle it:** Same analysis on an exfoliated monolayer in the same cryostat.
- **Summary:** Comparable is supported; surpassing lies within the analysis uncertainty.

## Group C summary

- Verdicts: 1 Supported, 4 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
