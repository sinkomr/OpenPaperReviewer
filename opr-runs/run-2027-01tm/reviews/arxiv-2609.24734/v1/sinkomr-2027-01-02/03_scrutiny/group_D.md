# Phase 3: Group D, Tunability and Hall analysis

### D-01: Kondo interaction tuned by n and D

**Claim (verbatim).** "our results demonstrate that the Kondo interaction can be continuously tuned by both carrier density 𝑛 and displacement electric field 𝐷" (Abstract)

**Internal evidence.** Fig. 2f: Bc varies from 0.35 to 0.70 T and A from 61 to 250 Ω/K² with ν. Fig. 3a,b: the Rxy reversal field falls as |D| grows. No Kondo temperature or coupling is extracted against n or D.

**Literature.** Gate tuning of a Kondo scale is shown in MoTe2/WSe2 with T* and Fermi-surface data [C-002].

**Alternatives.** Gate tuning of bandwidth, isospin polarization or a correlation gap moves Bc in the same way [C-007].

**Standard practice.** Extract T* against n and D (P-13).

**Strongest reading.** The field scale of the anomaly is continuously gate-tunable.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** F-01
- **Basis:** paper: Fig. 2f; Fig. 3a,b
- **Would settle it:** T* and Hall-derived Fermi-surface size against n and D.
- **Summary:** n and D continuously tune Bc and the transport anomaly; that this tunes a Kondo coupling is not established.

### D-02: Bc falls roughly linearly with |D|

**Claim (verbatim).** "the critical field 𝐵𝑐 decreases almost linearly with increasing electric field |𝐷| and vanishes near 𝐷 ≈ −0.45 V/nm" (p. 8; Fig. 3a)

**Internal evidence.** Fig. 3a: the maximum moves from about 0.7 T at −0.40 V/nm to near zero at −0.45 V/nm; Fig. 3b shows the Hall reversal narrowing in step.

**Literature.** Not needed.

**Alternatives.** None needed for an observation.

**Standard practice.** Extraction of Bc and fit uncertainty are not given (P-2).

**Strongest reading.** As claimed, approximately.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a,b
- **Summary:** The ridge in the Rxx map follows the drawn line.

### D-03: reason for Bc(ν)

**Claim (verbatim).** "The decrease of 𝐵𝑐 with decreasing 𝜈 results from the reduced screening effect of itinerant electrons on local magnetic moments" (p. 7)

**Internal evidence.** Fig. 2f: Bc = 0.350 T at ν ≈ 2.06–2.07 and 0.378 T at ν = 2.02.

**Literature.** In MoTe2/WSe2 the Kondo temperature rises with itinerant density [C-002, C-003].

**Alternatives.** Density dependence of bandwidth or of a polarization energy.

**Standard practice.** Measure the screening scale against density (P-13).

**Strongest reading.** Bc increases with ν between about 2.07 and 2.28.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2f
- **Would settle it:** T* against ν.
- **Summary:** The mechanism is asserted by analogy, and Bc does not keep decreasing: it rises again below ν ≈ 2.06.

### D-04: Mott insulator beyond −0.45 V/nm

**Claim (verbatim).** "For 𝐷 < −0.45 V/nm, the further increased electric field tunes the energy offset between layers, effectively reducing the Kondo interaction and forming a Mott insulator" (p. 8)

**Internal evidence.** Fig. 3a shows only Rxx of order 10–20 kΩ at 250 mK for D < −0.45 V/nm; no R(T), activation or compressibility data.

**Literature.** The cited [75] treats coherence scales, not a U/W-driven Mott transition [C-012].

**Alternatives.** A compensated semimetal or a polarized metal.

**Standard practice.** An insulator is normally shown by diverging R(T) or a gap (P-7).

**Strongest reading.** The Hall anomaly disappears beyond −0.45 V/nm. Neither the abstract nor the conclusion (p. 10) rests on the Mott reading.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3a; p. 8
- **Would settle it:** R(T) at D = −0.47 to −0.50 V/nm.
- **Summary:** No temperature dependence or gap is shown at these D; Rxx there is below h/e².

### D-05: β ≈ 2 indicates non-Drude physics

**Claim (verbatim).** "Thus, the successful fit with 𝛽~2 strongly indicates non-Drude physics within the Kondo-screened phase" (p. 9; Fig. 3c)

**Internal evidence.** RH = Rxy/B from anti-symmetrized Rxy is even in B, so any smooth RH(B) starts as a + bB²; exp(−ηB²) has that form at low field. The two-carrier Drude result, RH = [(p μp² − n μn²) + (p − n) μp² μn² B²] / e[(p μp + n μn)² + (p − n)² μp² μn² B²], also starts as B² and changes sign. Fitted parameters and residuals are not given.

**Literature.** In YbB12 the same form was used with β = 3/2, quoting β = 1 and 2 for two iron-based superconductors [C-004, C-005]; there it was read as a strange-metal signature, linked in those compounds to quantum criticality, not to Kondo screening.

**Alternatives.** Multi-carrier Drude transport; anomalous Hall contribution.

**Standard practice.** Compare fits of competing forms with residuals (P-6, P-15).

**Strongest reading.** RH(B) changes smoothly from a large negative value to a small positive one. Neither the abstract nor the conclusion rests on β.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3c; C-004
- **Would settle it:** A comparison with two-carrier and other even-in-B forms, with parameters.
- **Summary:** RH is even in B, so a B² onset is generic, and a two-carrier Drude model also gives it.

### D-06: abrupt jump in Hall density at Bc

**Claim (verbatim).** "exhibits an abrupt jump over 𝐵𝑐 , consistent with the breakdown of the Kondo singlet" (p. 9; Fig. 3d)

**Internal evidence.** Fig. 3c shows RH crossing zero continuously; nH = 1/(eRH) must then diverge and change sign (Fig. 3d). RH(0) ≈ −60 kΩ/T means nH = 1.0×10¹⁰ cm⁻², against a gate density of 2.0×10¹² cm⁻² at ν = 2.07 (6.8×10¹⁰ beyond half filling). ΔnH ≈ 2.5×10¹¹ cm⁻² is quoted without saying between which fields it is taken; the inset D range differs from the curves shown.

**Literature.** A Hall number equals a Fermi-surface density only in limits [C-010].

**Alternatives.** Compensated or multi-band transport; anomalous Hall term.

**Standard practice.** Oscillation-based Fermi-surface sizes (P-12).

**Strongest reading.** The Hall response changes sign near Bc.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3c,d
- **Would settle it:** Fermi-surface areas below and above Bc.
- **Summary:** The jump is the pole of 1/RH where RH passes smoothly through zero, not a measured step in carrier density.

### D-07: low-field Rxy(T) rules out skew scattering

**Claim (verbatim).** "implying a contribution from localized moments and ruling out extrinsic skew scattering" (p. 10; Fig. 4c)

**Internal evidence.** Fig. 4c: Rxy(0.1 T) shrinks in magnitude monotonically from 5.46 kΩ on warming and is flat below 0.4 K. No scaling against Rxx or susceptibility is shown.

**Literature.** Skew scattering is argued to be negligible at low T in heavy fermions [C-010], which supports part of the exclusion; [34] attributes its own anomalous Hall signal to skew scattering [C-013].

**Alternatives.** Multi-carrier Hall effect; Berry-curvature anomalous Hall effect.

**Standard practice.** Anomalous Hall scaling analysis (P-15).

**Strongest reading.** Low-T Rxy is unlikely to be dominated by incoherent skew scattering if this is a heavy-fermion system.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4c; C-010
- **Would settle it:** Scaling of the anomalous part with Rxx.
- **Summary:** A saturating Rxy(T) does not by itself identify localized moments or exclude other anomalous or multi-carrier contributions.

### D-08: high-field sign change from asymmetric scattering

**Check.** Fig. 4c shows Rxy(0.6 T) with a minimum near 8–10 K and a sign change near 4 K; no calculation or scaling connects it to moment scattering, and p. 6 attributes the same reversal to Fermi-surface reconstruction.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4c; p. 6
- **Would settle it:** A quantitative decomposition of Rxy.
- **Summary:** The attribution is not tested and sits uneasily with the exclusion of skew scattering in the previous sentence.

### D-09: meta-magnetic transition near 4 K

**Claim (verbatim).** "Hall anomaly with sign reversal appears near 4 K, suggesting the occurrence of a meta-magnetic phase transition" (p. 10)

**Internal evidence.** Fig. 4b,c: a smooth temperature evolution.

**Literature.** Metamagnetism is a sudden rise of magnetization [C-011]. The cited MoTe2/WSe2 study also suggested a metamagnetic transition from its Hall data, adding that magnetization measurements are required [C-002].

**Alternatives.** A temperature-dependent balance of carriers gives the same sign change.

**Standard practice.** Magnetization or hysteresis evidence (P-7).

**Strongest reading.** A sign change appears on cooling.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4b,c; C-011; C-002
- **Would settle it:** Magnetization (for example nanoSQUID or MCD) against field.
- **Summary:** No magnetization or sharp feature is shown; the curves evolve smoothly.

### D-10: no anomaly on the moiré-distant side

**Claim (verbatim).** "in the moiré-distant regime, no Hall anomaly is detected (see Supplementary Fig. S6 [61]), since weak moiré potential does not support the formation of localized moments" (p. 8)

**Internal evidence.** Fig. S6 was not available; Fig. 1 shows D>0 only near ν = 1.

**Literature.** Not checked.

**Alternatives.** Band structure differing with D for other reasons than moment formation.

**Standard practice.** This control should be in the main text (P-4).

**Strongest reading.** Not assessable.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 8
- **Would settle it:** Rxx(B) and Rxy(B) at ν = 2.07 for D>0.
- **Summary:** The control data near ν = 2 at D>0 are only in the unavailable supplement.

## Group D summary

- Verdicts: 1 Supported, 1 Partially Supported, 7 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: D-06
- Registry changes made in this phase: none
