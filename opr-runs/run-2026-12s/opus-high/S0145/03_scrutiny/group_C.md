# Group C: Saturation magnetization

### C-01: Ms rises under compression and falls under tension

**Claim (verbatim).** "their saturation magnetization increases under compressive strain and decreases under tensile strain." (abstract; Fig. 4a)

**Internal evidence.** Fig. 4(a) (±0.05 × 10^5 A/m reading): 0%: 10.22; tensile 0.03/0.12/0.25%: 10.18/9.47/7.98; compressive: 10.05/10.38/11.65 × 10^5 A/m, i.e. −22% and +14% at 0.25%. The compressive branch is non-monotonic (−1.7% at 0.03%). Seven points, one per strain, no error bars, no number of films, no repeat (P-3, P-20, P-23). The caption says only "measured M–H hysteresis data"; the text implies SQUID-VSM, and the raw loops are not shown (P-10). The main text does not say whether all strains were measured on one piece bent in the magnetometer or on separate films deposited on pre-bent substrates (A-04).

Size: |d ln Ms/dε| ≈ 0.22/0.0025 ≈ 88 (tension) and ≈ 56 (compression). The volume change for 0.25% uniaxial strain is about (1 − 2ν)ε ≈ 0.1% for ν ≈ 0.3, so the implied magnetovolume sensitivity is d ln Ms/d ln V of order 10². The paper compares this with nothing beyond a sign.

Absolute value: Ms ≈ 1.02 × 10^6 A/m (µ0Ms ≈ 1.28 T) for a film stated to be 52 at.% Al. The paper's own Al2CoFe model gives ≈ 4.0 × 10^5 A/m at zero strain (1.98 µB/f.u., a = 5.69 Å) and ≈ 6.3 × 10^5 A/m in its high-moment compressed state; the measured value matches stoichiometric Co2FeAl (≈ 9.9 × 10^5 A/m for 5 µB/f.u.). For 48 at.% transition metal at 7–8.5 × 10^28 atoms/m³, 1.02 × 10^6 A/m needs 2.7–3.3 µB per Co or Fe atom. This bears on the volume normalisation, or on the composition (A-01).

**Literature.** For a mm-size thin-film sample in a SQUID magnetometer, departures from the point-dipole assumption (size, shape, off-centring) cause systematic errors of several per cent, the point-dipole assumption "limits the useful sample size to at most 5 mm along the sample travel to keep the systematic error in m below ∼3%", and an off-axis case gives an apparent increase of 6.5% [C-008]. A bent piece adds a sagitta (≈ L²/8R ≈ 0.6 mm for L = 5 mm, R = 5 mm) whose direction flips between convex and concave mounting.

**Alternatives.** (1) Sample-to-sample variation in thickness, area or composition, if strains come from separate depositions: not excluded. (2) Geometry or centring artefacts of a curved sample, of opposite sign for convex and concave mounting: not excluded; no flat reference remeasured on the same holder. (3) Substrate diamagnetic background subtraction errors: not described. (4) Partial cracking or oxidation at high strain: excluded only by the unshown SEM/AFM (A-05). (5) A real magnetovolume effect: the claimed explanation.

**Standard practice.** For a tier-3 claim: same piece measured flat → bent → flat, both signs; geometry-corrected moments; repeat on at least two films; a reference film mounted identically (P-6, P-8, P-24); ideally a second probe of the moment, e.g. XMCD (P-13). None is shown.

**Strongest reading.** In one series, the moment per nominal volume falls by about 22% from 0 to +0.25% and rises by about 14% from 0.03% to −0.25%. Artefacts, sample variation and normalisation are not separated from a change of Ms.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Depends on:** A-03, A-04
- **Basis:** paper: Fig. 4(a); paper: p. 2 (strain methods); paper: p. 4 and Fig. 5(b) (model moment); C-008
- **Would settle it:** SQUID loops of one film piece flat, convex, flat, concave, flat, with geometry correction, repeated on a second film and on an identically mounted reference film.
- **Summary:** Fig. 4(a) shows the stated trend, but as seven unreplicated points without uncertainty, with no control for mounting or sample variation, and an absolute Ms that matches stoichiometric Co2FeAl.

### C-02: the Ms trend is opposite to that commonly reported in Heusler alloys

**Claim (verbatim).** "which is opposite to the behavior commonly reported in Heusler alloys [24–26]." (p. 1)

**Internal evidence.** The paper measures no reference composition. Its own DFT for L21 Co2FeAl (Table I) gives site moments that grow slightly under tension (Co 1.158 → 1.188, Fe 2.930 → 2.996 µB from −5% to +5%). The total moment, though, stays at 5.000 µB under compression and rises by only 0.02 µB at +5% (Fig. 5a), essentially no trend at ±0.25%.

**Literature.** [25] concerns the anomalous Nernst effect of Co/Pt multilayers, not a Heusler alloy, and reports an increase under compression, the same sign as this paper [C-005]. [26] is a review of flexible spintronic sensors that does not mention Heusler alloys or a strain dependence of Ms [C-006]. The abstract of [24] (DFT on Co2FeAl) concerns spin polarisation and half-metallicity under strain and does not state a moment trend; the full text was not reached [C-004].

**Alternatives.** Not applicable.

**Standard practice.** Cite measurements of Ms(ε) in Heusler films, or measure a stoichiometric reference film the same way (P-6).

**Strongest reading.** The measured trend is opposite in sign to the weak tensile increase of the site moments in the paper's own DFT for ordered Co2FeAl. That the opposite trend is "commonly reported" is not shown by the sources cited.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Depends on:** C-01
- **Basis:** C-005; C-006; C-004; paper: Table I; paper: Fig. 5(a)
- **Would settle it:** Cited measurements of Ms versus strain in Co2FeAl or related Heusler films, or a stoichiometric reference film measured with the same bending set-up.
- **Summary:** Two of the three cited sources are not about Heusler alloys and do not report Ms(ε); the third's abstract does not either. Only the paper's own Co2FeAl DFT gives the contrast.

### C-03: the conventional band-width picture

**Claim (verbatim).** "In the conventional picture, strain modifies magnetism through electronic band effects, where compressive strain broadens the d bands and reduces local magnetic moments, whereas tensile strain narrows the bands and enhances exchange splitting, leading to increased magnetization [24–26]" (p. 1)

**Internal evidence.** The paper's own Table I for Co2FeAl shows the local moments rising monotonically from compression to tension, consistent with the picture. The total moment of half-metallic Co2FeAl is pinned at 5 µB under compression (Fig. 5a), so "leading to increased magnetization" holds only weakly, under tension above 2%.

**Literature.** [25] and [26] do not concern band-width effects on moments in Heuslers [C-005, C-006]; [24]'s abstract mentions band shifts relative to EF, not moments [C-004]. The band-width argument is textbook physics, but no source opened in this run states it, so it is recorded here as the reviewer's recollection.

**Alternatives.** Not applicable.

**Standard practice.** A citation that states the argument.

**Strongest reading.** The picture holds for the local moments in the paper's own Co2FeAl calculation; the cited sources do not state it.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table I; paper: Fig. 5(a); C-005; C-006
- **Would settle it:** A citation to a source that derives or measures the moment versus band width under strain for 3d alloys.
- **Summary:** Consistent with the paper's own Co2FeAl site moments, but the cited works do not state this picture, and the half-metallic total moment barely changes.

### C-04: the inversion shows a fundamentally modified response in the Al-rich regime

**Claim (verbatim).** "This inversion indicates a fundamentally modified magnetoelastic response in the Al-rich regime." (p. 3)

**Internal evidence.** "Modified" needs a comparison. No film of another composition is measured, and the literature comparison does not stand (C-02). The Ms result itself is not separated from artefacts (C-01).

**Literature.** As for C-02.

**Alternatives.** A behaviour common to amorphous Co–Fe-based films irrespective of Al content, or an artefact of mounting (C-01), would look the same with only one composition measured.

**Standard practice.** A composition series, or at least a stoichiometric reference film, measured identically (P-6, P-12).

**Strongest reading.** One Al-rich film shows the trend of C-01; nothing shows that the Al-rich regime differs from any other.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Depends on:** C-01, C-02
- **Basis:** paper: p. 2 (one composition); paper: Figs. 2–4 (one film); C-005; C-006
- **Would settle it:** Ms(ε) for a stoichiometric or lower-Al Co–Fe–Al film made and measured the same way.
- **Summary:** With one composition measured and no supporting literature comparison, nothing establishes that the response is modified by Al enrichment.

## Group C summary

- Verdicts: 0 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-02, C-04
- Registry changes made in this phase: none
