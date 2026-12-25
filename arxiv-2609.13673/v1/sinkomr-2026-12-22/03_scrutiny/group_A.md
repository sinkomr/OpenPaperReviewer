# Group A: Interface chemistry and width

### A-01: Milling reduces O at the buried interface

**Claim (verbatim).** "In-situ Ar+ milling reduces the O concentration at the metal–substrate (MS) interface" (Abstract)

**Internal evidence.** The 0.54 ± 0.01 18O:In ratio (Fig. 2d) is integrated from the free surface through the film to tIV, not at the interface. In the depth profiles themselves (Fig. 2a,b, pixel-read at 900 dpi, about ±15 %), 18O at 200 / 220 / 240 s is about 320 / 120 / 40 a.u. as-received and 380 / 350 / 250 a.u. milled: the raw interface signal is not lower after milling. Matrix effects and the much broader milled interface make these not directly comparable, but they do not show a reduction. EDS gives 0.8 for the bottom 15 nm (Table III), from independently rescaled maps that the paper calls not quantitative across samples (App. C.2); with the rough interface, the band also samples a different mix of Nb and channels. Fig. 4g does lack the continuous O line seen in Fig. 4c, and Fig. 5d shows the amorphous layer broken up.

**Literature.** Ar+ milling removing native oxide is ordinary; no outside source is needed.

**Alternatives.** The lower integrated ratio can come from less O in the upper film (deposition or air ingress), not from the interface. Nothing separates these.

**Standard practice.** An interface-window integral or a calibrated O areal density at the interface (P-8, P-14, P-15).

**Strongest reading.** Milling removes the continuous interfacial oxide layer seen in the as-received EDS map, and lowers the O:In ratio integrated over surface, film and interface. A lower interfacial O concentration or amount is not quantified.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a,b,d; Fig. 4c,g; Table III; App. C.2
- **Would settle it:** O areal density at the interface from the same integration window in both films (SIMS with standards, or EELS/EDS line profiles on a common scale).
- **Summary:** The quoted reduction is film-integrated; the raw 18O profile at the interface is not lower after milling.

### A-02: Milling roughens InP and broadens the interface

**Claim (verbatim).** "but also roughens the InP surface, increasing the effective thickness of the Nb–InP interface" (Abstract)

**Internal evidence.** Fig. 4h and 5d show pyramidal InP features; the III–IV width grows from 32 to 85 s (In) and 41 to 99 s (P) (Table I, Table S1). Three independent views agree.

**Literature.** Ar+ damage and sputter roughening of InP are reported in [C-005] and [C-006] (abstracts).

**Alternatives.** SIMS mixing is common to all three films and cannot give the difference.

**Standard practice.** Met in substance (P-8).

**Strongest reading.** The claim as written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4h, Fig. 5d, Table I, Table S1; C-005; C-006
- **Summary:** Imaging and two SIMS indicators agree.

### A-03: Interface widths in s and nm

**Claim (verbatim).** See registry (32 s / 19 nm; 85 s / 46 nm).

**Internal evidence.** The sputter-time widths follow from Fig. S1. The nm values use one constant rate set by a 130 nm thickness (32 s → 19 nm is 0.59 nm/s; 85 s → 46 nm is 0.54 nm/s). That thickness is not confirmed by the STEM scale bars (B-09), the rate differs between Nb and InP, and no uncertainty is given; P-based values are 25 and 54 nm.

**Alternatives.** The as-received 19 nm is far wider than the few-nm amorphous layer in Fig. 5b, so these widths are largely set by SIMS depth resolution and mixing.

**Standard practice.** Widths with fit uncertainty and a stated depth resolution (P-2, P-3).

**Strongest reading.** The milled interface is about 2.4–2.7 times broader in sputter time; the nm values are rough apparent widths.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table I, Table S1, Fig. S1, Figs. 4–5
- **Would settle it:** Profilometry or calibrated cross-section thickness for each film, and fit uncertainties.
- **Summary:** Ratios are sound; absolute nm widths are resolution-limited and lack uncertainty.

### A-04: 25 nm + 19 nm ≈ 46 nm

**Claim (verbatim).** See registry. (Sec. II, p.4)

**Internal evidence.** 25 + 19 = 44 nm adds roughness amplitude and baseline width linearly. Independent broadening terms usually add in quadrature: sqrt(25² + 19²) = 31 nm. No convolution model is given, and the 25 nm height is not measured with a stated method.

**Strongest reading.** The pyramid height is of the same order as the extra SIMS width.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. II p.4, Fig. 4h, Table I
- **Would settle it:** A forward model of the depth profile from the measured interface height distribution.
- **Summary:** The agreement depends on adding the widths linearly.

### A-05: Milled O:In and C:In

**Check.** Read from Fig. 2d and Table S1 (0.55 and 0.62 with P): consistent. The uncertainty is the spread over four spots on one film, so it describes that film, not the milling process (P-10).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Correct as a statement about these two films.

### A-06: S-passivated O and C at 0.03

**Check.** Fig. 2c shows 18O near 3 a.u. and C near 50 a.u. in the film against several hundred and several thousand in the as-received film; P-based ratios agree. Normalizing to Nb instead (Nb about 90 against 300) still leaves O lower by more than 30 times.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Large effect, seen with both substrate indicators, on one film.

### A-07: S-passivation suppresses interfacial O

**Claim (verbatim).** "S-passivation suppresses interfacial O more effectively" (Abstract)

**Internal evidence.** At the interface, Fig. 2c shows no 18O feature and Table III gives 0.2: the passivated film has much less O there. But the same film also has far less 18O and C throughout the whole Nb film (Fig. 2c against 2a, 100–200 s: 18O about 2–4 a.u. against 600–320; C about 50 against 3400–1100). In the as-received film 18O falls towards the substrate (about 600 at 100 s, 320 at 200 s), so the substrate oxide is not evidently the source of the film's O. A substrate treatment has no evident way to set the O content far above the interface in a room-temperature deposition, although redistribution along grain boundaries is not excluded. The paper does not say whether the three films were deposited in the same run.

**Literature.** [C-003] (full text) shows that 10 % (NH4)2S for 10 min suppresses native oxide regrowth on InP.

**Alternatives.** (i) A different deposition run or vacuum condition. (ii) Air uptake after deposition into a porous film (as-received and milled) against a dense one. (iii) The BOE etch and fast transfer alone, without sulfur: no etch-only control exists.

**Standard practice.** Co-deposited films and an etch-only control (P-4, P-5).

**Strongest reading.** The film given BOE plus (NH4)2S has much less interfacial O than the other two. That sulfur does this, and by how much at equal deposition conditions, is not isolated.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c, Table III, App. E.2; C-003
- **Would settle it:** As-received, HF-only and HF+S substrates loaded and coated in one deposition, profiled together.
- **Summary:** Low interfacial O is shown; a film-wide O and C difference points to an uncontrolled variable.

### A-08: Sharper and smoother than milled

**Check.** Width 31 s against 85 s, planar interface in Fig. 4i–l and 5f. Against the as-received film (32 s) it is not measurably sharper; the abstract sentence compares with milling.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Clear against milling; equal to the as-received interface.

### A-09: S:In ratios as a sulfur signal

**Claim (verbatim).** See registry (0.51 and 0.52). (Sec. II, p.4)

**Internal evidence.** The untreated as-received film gives twice the S:In of the passivated one. In Fig. 2a,b the "S" trace in the Nb film is large (about 260 and 40 a.u. at 100 s) where 18O is large, and falls to about 3 a.u. in the passivated film where 18O is absent. The interface "S" peak is about 1300 a.u. passivated against about 500 as-received. The integral therefore does not separate interfacial sulfur from whatever fills the film.

**Alternatives.** 16O2 (31.990 u) against 32S (31.972 u; masses recalled, not checked against a source), a mass difference of 0.018 u, resolvable only with adequate mass resolution. The paper states neither the mass used for "S" nor the resolution. This is a hypothesis: the milled "S" follows 18O roughly linearly, not as its square.

**Standard practice.** Report the isotope and the interference check, or use 34S (P-14).

**Strongest reading.** The ratios are as computed. The paper itself says the metric is not a measure of a localized sulfur layer; it is also not established as a sulfur measure at all.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Fig. 2a–d, App. A
- **Would settle it:** 34S profiles, or the mass spectrum at m = 32 showing the two peaks resolved.
- **Summary:** The integrated "S" channel may contain an oxygen interference and hides a larger interface S peak.

## Group A summary

- Verdicts: 4 Supported, 5 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-07, A-09
- Registry changes made in this phase: none
