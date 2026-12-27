# Group A: Samples, structure and interface chemistry

### A-01: Broad GIXRD peaks mean nanocrystalline films

**Check.** The broad Ir/Co composite maximum near 48.2° (Fig. 1) and the grain sizes of 2.5–4.7 nm in Fig. 4 both indicate nanometre-scale grains, as usual for room-temperature sputtering. The paper itself notes that the width of a composite feature cannot separate size from strain.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Broad XRD lines and 3–5 nm TEM grains agree on a nanocrystalline structure.

### A-02: Apparent crystallite size 4.9 to 6.6 nm

**Check.** Table 1 gives 4.98, 5.22, 6.19, 6.57 nm, matching the text and Fig. 2. D comes from a single composite Ir(111)/Co(100) reflection, so it is an effective value that the paper correctly calls a lower bound, and its rise with tCo may reflect a changing Co share of the peak. No uncertainty is given; a rise of about 30% across the series is large against any plausible width-fit error. The trend is as the paper states it, with the stated caveat.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Values agree across text, figure and table; the paper states the composite-peak limitation.

### A-03: XRR thickness deviates from nominal for thin stacks

**Check.** Fig. 3's table gives total thicknesses (nominal / XRR, nm): 9 / 11.1 ± 0.3, 13 / 16.1 ± 0.3, 17 / 17.9 ± 0.2, 25 / 24.6 ± 0.2. The deviations are +2.1 (+23%), +3.1 (+24%), +0.9 (+5%) and −0.4 nm (−2%), so "appreciable deviations" for the 2 and 4 nm stacks is accurate. The explanation offered (oxidation and roughness) is hedged ("may be associated"). Oxidation of the top layer would change the total thickness by less than 1 nm, so it does not obviously account for +2 to +3 nm; the point is carried into B-06 and B-08.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The table shows 23–24% excess thickness for the 2 and 4 nm stacks, as stated.

### A-04: No crystalline secondary phase detected

**Check.** SAED rings are indexed to fcc Ir only, and the paper explains why Co and CoO rings cannot be resolved from Ir rings or from each other (2% separations, nm-sized grains). The claim says "detected", which is the narrow and correct statement. The TEM films were grown on carbon grids, not on Si, and the paper says so, so this shows nothing about the Si/Co interface.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Narrowly worded and consistent with Fig. 4; the paper states that the technique cannot resolve a thin oxide or the Si/Co interface.

### A-05: Surface Co 2p is about 70% oxidized

**Check.** Fig. 5a shows about 70 ± 5 at.% CoO and 30 ± 5 at.% metallic Co at 0 s, and Fig. 5b shows a metallic Co 2p3/2 line at 778.1 eV and a Co²⁺ component near 780 eV with strong satellites, as expected for Co²⁺ [48]. The fit model (components, background, constraints) and uncertainty are not given. A Co²⁺ surface layer on uncapped sputtered Co is the ordinary expectation. Whether the Co²⁺ is CoO or Co(OH)2 is not settled (no O 1s, P-25), and the paper says "CoO-rich".

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Spectrum and profile show a Co²⁺-rich surface of about 70% on the 10 nm stack; fit details are missing.

### A-06: Oxidation confined to the top surface

**Claim (verbatim).** "oxidation confined to the top surface" (Abstract; Sec. 3.1.3, p. 4)

**Internal evidence.** One Ar⁺ depth profile on the tCo = 10 nm stack (Fig. 5a) shows CoO at 70 at.% at 0 s and below detection from 45 s onwards, through the Ir layer and the bottom Co. Only metallic Co, CoO and Ir traces are shown; there is no O, Si or C trace, no detection limit, and no information on the Si/Co or SiOx region. The 2, 4 and 6 nm stacks were not profiled.

**Literature.** Biesinger et al. [48] is cited for the Co 2p assignment (record only; C-006). I recall that Ar⁺ sputtering can partly reduce cobalt oxides, which would hide oxide at buried interfaces; I did not open a source for this and it carries no weight in the verdict.

**Alternatives.** (i) Oxide or contamination at the buried Co/Ir interface from residual gas during the 5 nm Ir growth at 0.53 nm/min with a base pressure of 2×10⁻⁶ mbar; (ii) SiOx or silicide at the Si/Co interface; (iii) different oxide on the 2, 4 and 6 nm stacks (storage, roughness). The profile tests none of these except in the 10 nm stack's Co 2p spectra.

**Standard practice.** An oxide-thickness claim for each stack normally rests on its own XPS (or XRR modelling or cross-sectional TEM) and on O 1s alongside Co 2p (P-24, P-25). The Parratt and Névot–Croce references [41, 42] are cited, but no XRR layer model was fitted.

**Strongest reading.** On the 10 nm stack, the Co 2p signal shows a Co²⁺-rich layer at the as-received surface and no oxide component, to the unstated detection limit, inside the Co and Ir layers after sputter removal of the surface.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** none
- **Basis:** paper: Fig. 5a; Sec. 3.1.3, p. 4; Sec. 2 (stacks differ in tCo only by deposition time, p. 2)
- **Would settle it:** XPS (with O 1s) or cross-sectional TEM/EELS on each of the four stacks, including the Co/Ir and Si/Co interfaces.
- **Summary:** Shown only for the Co 2p species in the 10 nm stack; not shown for buried interfaces or the other stacks.

### A-07: About 1.1 nm of Co forms a CoO-rich layer about 2 nm thick

**Claim (verbatim).** "about 1.1 nm of Co forms a CoO-rich layer about 2 nm thick" (Abstract; Sec. 3.1.3, p. 4)

**Internal evidence.** The paper says the depth profile does not resolve the oxide thickness and uses an overlayer estimate. Recomputed: d = λ·ln(1 + (N_m/N_o)(I_o/I_m)), with λ = 1.2 nm, I_o/I_m = 70/30 = 2.33 and N_m/N_o = PBR = 1.76: d = 1.2 × ln(1 + 1.76 × 2.33) = 1.2 × ln 5.10 = 1.96 nm. Consumed Co = 1.96/1.76 = 1.11 nm. Both numbers reproduce. Sensitivity (my stated assumptions, not the paper's): λ between 1.0 and 1.3 nm and oxide fraction between 60% and 80% give d from 1.3 to 2.7 nm and consumed Co from 0.7 to 1.5 nm, so the "1.1 nm" carries an uncertainty of order ±40%, none of which the paper states.

**Literature.** Strohmeier [46] (abstract read in Phase 7: a uniform-overlayer method from the oxide/metal peak ratio, limited to about three times the mean free path; C-004), Tanuma et al. [47] (abstract only; it does not give the 1.2 nm value; C-005) and Biesinger et al. [48] (record only; C-006); no verdict rests on them. A native CoO layer of 1–2 nm on uncapped Co is within what I recall as usual; this is recollection, not a checked source.

**Alternatives.** A rough or non-uniform oxide, a mixed Co(OH)2/Co3O4 surface or adventitious carbon would change the ratio-to-thickness conversion, and the model assumes a flat uniform overlayer.

**Standard practice.** The thickness should carry an uncertainty and be confirmed by a second method (P-24). That is a missing uncertainty; the number itself is of the expected size.

**Strongest reading.** The 10 nm stack carries a CoO-rich surface layer of order 2 nm (range about 1.3–2.7 nm) that consumed order 1 nm of Co (range 0.7–1.5 nm). This is what the paper claims, with "about".

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. 3.1.3, p. 4; Fig. 5
- **Summary:** The overlayer arithmetic reproduces; the value is of the expected size, with an unstated uncertainty of order 40%.

### A-08: All stacks assumed to carry a similar oxide

**Claim (verbatim).** "we assume that they carry a similar oxide" (Sec. 3.1.3, p. 4)

**Internal evidence.** The only oxide measurement is on the 10 nm stack. The paper says the assumption is tested "against the magnetization in Sec. 3.2.1". That test cannot discriminate: Eq. (2) gives one intercept, which fixes only the sum of the dead layers and oxide per stack; tox = 1.1 nm is an input to the split (δ = (2.6 − 1.1)/2 = 0.75 nm), not an output. Where the magnetization can be compared, the inactive thickness differs between stacks (B-06): about 2.4–2.6 nm (2 nm stack), 3.1–3.5 (4 nm), 3.9–4.0 (6 nm), 2.4–2.7 (10 nm). The paper states the assumption but then carries it as a result ("the two magnetic layers thus differ in thickness by tox ≈ 1.1 nm in every stack", Sec. 3.2.1, p. 7), so it is not a limitation the conclusions respect.

**Literature.** None cited for the assumption.

**Alternatives.** Native-oxide thickness depends on air exposure time and humidity, on surface roughness (the 2 and 4 nm stacks differ from nominal by 23–24% in XRR thickness) and on the grain structure (the paper notes smaller grains in thinner stacks). A thinner stack with smaller grains has more grain-boundary area for oxidation.

**Standard practice.** Oxide thickness per stack from XPS, XRR modelling or TEM; times from deposition to each measurement reported (P-24, P-20).

**Strongest reading.** The paper is entitled to a working hypothesis that the oxide is of the same order (about 1–2 nm) on all stacks, as a modelling assumption. The magnetization does not test it.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** none
- **Basis:** paper: Sec. 3.1.3, p. 4; Sec. 3.2.1, p. 7; Table 1; Fig. 7a
- **Would settle it:** XPS Co 2p on the 2, 4 and 6 nm stacks, or XRR/TEM oxide thickness on all four.
- **Summary:** One measured stack; the stated magnetization "test" cannot separate oxide from dead layer.

### A-09: The Si/Co interface is taken as sharp

**Claim (verbatim).** "the HF-cleaned Si/Co interface, which we take as sharp" (Sec. 3.1.3, p. 4)

**Internal evidence.** Asserted. Sec. 1 (p. 1) says the bottom layer "grows on HF-etched Si, where Co–Si intermixing is expected [20]", and the TEM films were deliberately grown on carbon, so, in the paper's words, they show the in-plane grain structure "but not the Si/Co interface". The HF-etched wafer was exposed to air before loading, and the base pressure was 2×10⁻⁶ mbar. The magnetization analysis assigns the bottom layer only one dead layer δ (Table 1), the same as the Co/Ir interface of the top layer, and the conclusions carry this as a result ("the two magnetic layers thus differ in thickness by tox ≈ 1.1 nm in every stack", Sec. 3.2.1, p. 7).

**Literature.** [20] is the paper's own source for intermixing; by title it concerns "interfacial disordered spins" in Co/Si multilayers (metadata only, C-008). A Si/Co dead layer comparable in thickness to tox (1.1 nm) would remove the claimed top–bottom asymmetry.

**Alternatives.** An interfacial silicide or SiOx layer of some tenths of a nm to about 1 nm (my expectation from the paper's own statement that intermixing is expected; the size is not established here).

**Standard practice.** The bottom interface should be characterised on the stacks grown on Si (cross-sectional TEM/EELS or XRR layer model), or the asymmetry stated as conditional on its being equal to the top Co/Ir one.

**Strongest reading.** The bottom interface is assumed, not shown, to add no more inactive Co than the Co/Ir interface; the paper's own introduction says the opposite is expected.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** none
- **Basis:** paper: Sec. 1, p. 1; Sec. 3.1.2, p. 3; Sec. 3.1.3, p. 4; C-008
- **Would settle it:** Cross-sectional HRTEM/EELS or an XRR layer model of the Si/Co interface on the actual stacks.
- **Summary:** The assumption that fixes the bottom layer's thickness is untested and conflicts with the paper's own introduction.

### A-10: The structure changes little across the series

**Check.** Crystallite size D changes by about 30% (4.98 to 6.57 nm), grain size from 3.3 to 4.7 nm (2 vs 6 nm stacks), and XRR total thickness departs from nominal by +23%, +24%, +5% and −2% (A-03). The first two are modest; the last is large and non-monotonic and is not mentioned in the conclusion. The statement holds for phase identification and crystallite size, not for layer thicknesses.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Summary:** Phase and size changes are modest; thickness deviations of 2–3 nm in two stacks are not reflected.

## Group A summary

- Verdicts: 6 Supported, 2 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-07, A-08, A-09 (B-06, B-07, B-08, E-03, F-01).
- Registry changes made in this phase: none.
