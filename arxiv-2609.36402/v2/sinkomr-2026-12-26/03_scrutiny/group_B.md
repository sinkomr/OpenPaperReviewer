# Group B: Critical current and pinning

### B-01: Jc ratios at 40 K

**Claim (verbatim).** "At 40 K, 10% Ca doping increases Jc by factors of 2.4 and 10 at 0.03 and 6 T, respectively, compared with the undoped film" (Abstract; Fig. 3c)

**Internal evidence.** Read from Fig. 3c: at 0.03 T, 0.076/0.032 = 2.4; at 6 T, 0.0188/0.0018 = 10.4. Text gives 2.41 and 10.18. The dimensions in Table S1 reproduce the plotted Jc from the loops (0 % at 1.8 K: dm about 0.80 emu in Fig. S6c gives 20 x 0.80 / 4.97e-5 cm3 = 3.2e5 A/cm2).

**Literature.** Bean-model analysis of a rectangular plate is standard.

**Alternatives.** The 6 T ratio is large partly because 40 K, 6 T lies near the undoped film's irreversibility line (Tirr at 6 T about 37 K in Fig. S10f, by a different criterion), where Jc is very small. Attribution to Ca is judged in B-02.

**Standard practice.** Uncertainties on the ratios are not quoted; propagated through the Bean formula, the Table S1 dimension errors alone are roughly 10-15 % in Jc per film (P-2).

**Strongest reading.** The measured Jc of the 10 % film exceeds that of the undoped film by about these factors at 40 K.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3c
- **Summary:** Fig. 3c gives ratios 2.4 and 10.4 between the 10 % and undoped films.

### B-02: Ca substitution causes the Jc increase

**Claim (verbatim).** "Figure 3(b,c) highlights how Jc increases as a function of Ca doping, with a slight dip in the trend for the x = 0.05 film" (Sec. II, p. 5; Abstract (increasing Tc and Jc))

**Internal evidence.** At 40 K Jc rises monotonically with x at low field (Fig. 3c); at 1.8 K it does not (5 % is below 2.5 %, 10 % about equals 7.5 %). Table S1 gives thicknesses 45.9, 15.7, 32.6, 26.2, 23.6 um. The paper never discusses thickness. Between the two films compared, thickness differs by 45.9/23.6 = 1.94. If Jc scaled as thickness^-1/2 this alone would give 1.39, to be set against the observed 1.59 (1.8 K, 0.03 T), 1.86 (1.8 K, 1 T), 2.4 (40 K, 0.03 T) and 10 (40 K, 6 T).

**Literature.** Jc often falls with thickness in REBCO films [C-007], but films can also show weak dependence, attributed to porosity and current blocking [C-015]. Neither study covers 16-46 um films, so no correction can be applied; the dependence here is unknown.

**Alternatives.** (i) Thickness. (ii) Differences in connectivity or porosity between growths: normal-state resistivity at 100 K differs by up to a factor of about 2.6 between films (Fig. S1). (iii) One-off variation between growths. None is excluded. The large high-field gain at 40 K is hard to explain by thickness alone and fits the higher Tc and irreversibility line. The authors could also point out that at 40 K and 0.03 T Jc rises with x in every step (0.032, 0.040, 0.045, 0.064, 0.076 MA/cm2; Fig. 3c) although thickness does not fall in step (45.9, 15.7, 32.6, 26.2, 23.6 um). A thickness^-1/2 law would predict ratios to the undoped film of 1.71, 1.19, 1.32 and 1.39, against 1.25, 1.41, 2.0 and 2.4 observed. So thickness alone does not produce the 40 K trend; the size of the Ca effect still rests on one film per composition.

**Standard practice.** Films of matched thickness, or at least two per composition (P-4, P-9, P-10).

**Strongest reading.** The 10 % film carries more current than the undoped one, most clearly in field at 40 K, where thickness is unlikely to account for a factor of 10. How much of the low-temperature, low-field gain is due to Ca is not established.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table S1; paper: Fig. 3b; C-007; C-015
- **Would settle it:** Jc for several films per composition at matched thickness, or a thickness series at x = 0 and x = 0.10.
- **Summary:** One film per composition with thickness from 15.7 to 45.9 um; the undoped film is the thickest, so the size of the Ca effect is not isolated.

### B-03: Jd and Jc factors agree

**Claim (verbatim).** "This is consistent with the increase in Jc (1.8 K, 0.03 T) that we observe, from a factor of 1.08–1.59 over the same doping range" (Sec. II, p. 5)

**Internal evidence.** From Fig. 3b at 0.03 T, Jc/Jc(0) = 1.31, 1.09, 1.64, 1.59 for x = 2.5 to 10 %. From Table I, Jd/Jd(0) = 1.27, 1.30, 1.58, 1.85. The range over the doped films is 1.09-1.64, not 1.08-1.59.

**Literature.** A Jc-Jd correlation with carrier tuning is reported for (Y,Gd)123 [C-009].

**Alternatives.** Thickness differences (B-02) affect Jc and not Jd.

**Standard practice.** Compare film by film with uncertainties (P-8).

**Strongest reading.** Jd and low-field Jc both rise by roughly similar factors, within tens of per cent.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3b; paper: Table I
- **Would settle it:** Uncertainties on both ratios at matched thickness.
- **Summary:** The quoted Jc factor range omits the 7.5 % value of 1.64 and film-by-film agreement with Jd is loose.

### B-04: Exponent near one half in all films

**Claim (verbatim).** "The field dependence of Jc follows Jc ∝ B −0.5 , independent of Ca content" (Abstract; Fig. 3d)

**Internal evidence.** Fig. 3d reads 0.49, 0.43, 0.49, 0.44, 0.47 for a 0.5-2.5 T fit at 1.8 K. No uncertainties or range test are given, and the 7.5 % and 10 % curves are still turning over from the self-field plateau near 0.5 T (Fig. 3a).

**Literature.** Exponents near 0.5-0.6 are common in cuprate films [C-006].

**Alternatives.** Fit-range choice could move the values by some hundredths; the claim of similarity does not need more precision.

**Standard practice.** Quote uncertainties and vary the fit window (P-2, P-6).

**Strongest reading.** In the fitted window all films follow a power law with exponent about 0.45-0.5, with no trend in x.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3d
- **Summary:** Fitted exponents lie between 0.43 and 0.49 for all five films.

### B-05: Pinning mechanism unchanged by Ca

**Claim (verbatim).** "indicating that Ca substitution does not alter the dominant pinning mechanism" (Abstract)

**Internal evidence.** Exponents are similar (B-04) and f(h) curves overlap for h < 1 (Fig. 3e). For h > 1 the text itself says that increasing Ca shifts the curves from the volume toward the surface prediction, 'an increasing contribution from planar defects'. That is a change with x.

**Literature.** An exponent near 0.5 does not single out a mechanism: strong pinning by sparse large defects also gives a power law near 5/8 [C-006].

**Alternatives.** Two different defect mixtures can give the same exponent over half a decade in field.

**Standard practice.** Angle-dependent Jc and defect statistics across x would test it (P-11, P-15).

**Strongest reading.** The data show no large change with Ca in the field exponent or in the low-h shape of the pinning force; they do not exclude a change in which defects dominate.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3e; paper: Sec. II, p. 6; C-006
- **Would settle it:** Angular Jc(theta) and microscopy of at least the undoped and 10 % films.
- **Summary:** Similar exponents and f(h) below the peak do not show an unchanged mechanism, and the paper's own f(h) differs with x above the peak.

### B-06: Exponent implies dislocation pinning

**Claim (verbatim).** "We find α ≈ 0.5 across all films, indicative of vortex pinning by dislocations" (Sec. II, p. 5)

**Internal evidence.** The only evidence is alpha about 0.45-0.5 (Fig. 3d).

**Literature.** Díaz et al. rotated the field in the plane of a low-angle grain boundary and found, at the Jc maximum with H close to c, a pinning force varying as H^0.5, consistent with a dense planar array of line pins, the boundary dislocations (abstract) [C-004]; there the field runs along the pins. Gurevich and Cooley treat a vortex parallel to a planar defect (abstract) [C-005]. In this experiment H || c and the imaged faults and their partial dislocations lie in ab (Fig. 2b-e), so vortices cross them and do not lie along them. Strong pinning by sparse defects gives a similar power law without dislocations [C-006].

**Alternatives.** Sparse 3D inclusions or pores; growth dislocations along c (not reported, although they could give this law with H || c, so the authors' dislocation reading is not excluded); point defects plus strong pins. None is excluded.

**Standard practice.** Identify the mechanism with more than the exponent, in the right geometry (P-11, P-12).

**Strongest reading.** An exponent near 0.5 is compatible with several pinning scenarios; it does not indicate dislocations.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. II, p. 5; C-004; C-005; C-006
- **Would settle it:** Jc(theta), and a count of c-axis threading dislocations and other defects in plan view.
- **Summary:** The cited dislocation and planar-defect results have the defects along the field; here the faults lie in the ab plane, across H || c.

### B-07: Field dependence consistent with Y-125 intergrowth pinning

**Claim (verbatim).** "This field dependence is consistent with pinning by planar Y-125 stacking-fault intergrowths observed by electron microscopy" (Abstract; Conclusions)

**Internal evidence.** Faults bounded by dislocations are shown for the 7.5 % film (Fig. 2, Fig. S5). Plan-view images show boundary arcs spaced of order a micrometre (bar 1000 nm), while the vortex spacing at 1 T is about 49 nm (a0 = 1.07 sqrt(Phi0/B) = 1.07 x sqrt(2.07e-15/1) m). The cross-section shows locally closer stacking, so a density per volume cannot be read from the figures.

**Literature.** The dislocation reference has line pins along the field [C-004]; a B^-alpha law arises from other strong pins too [C-006].

**Alternatives.** Other defects not imaged could set Jc.

**Standard practice.** Estimate the pinning force density of the faults and compare with Jc; image other compositions (P-5, P-12, P-15).

**Strongest reading.** Faults that could contribute to pinning exist in at least one film; that they produce the field dependence is not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2; paper: Sec. II, pp. 3-5; C-004; C-006
- **Would settle it:** Defect density versus measured pinning force across several films, or Jc(theta).
- **Summary:** Planar faults are present in the one imaged film, but no model or test links them to the B^-1/2 law in this geometry.

### B-08: Pinning force curves versus Dew-Hughes models

**Check.** In Fig. 3e the data for h < 1 lie between the Δκ surface and volume curves, with the undoped film slightly above the volume curve at small h, within its error bars. The Dew-Hughes forms are those of Ref. [60]; peak position was used to scale h, so the peak agreement is built in.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3e
- **Summary:** The scaled curves fall between the two Δκ curves below the peak, apart from small departures at low h.

## Group B summary

- Verdicts: 3 Supported, 4 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01, B-02, B-04
- Registry changes made in this phase: none
