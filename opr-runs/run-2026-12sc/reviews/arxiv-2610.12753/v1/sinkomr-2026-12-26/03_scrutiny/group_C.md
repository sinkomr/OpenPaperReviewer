# Group C: Network model and mechanism

### C-01: Nonlocal conductances are large, but the plotted matrix overestimates 

**Claim (verbatim).** "we built a conductance-network model that reveals substantial nonlocal (off-diagonal) terminal conductances." (Sec. II.1, p. 3)

**Check.** Extraction is in the SI. Taking line widths in Fig. 3a as conductances (±5 %) and solving the six-node resistor network with current 1→4 gives R14 = 71 Ω, R23 = 11 Ω, R12 = R34 = 30 Ω. Fig. 1c,e at 1.3 µA gives 59, 8, 23 and 26 Ω. Density is not stated for Fig. 1, which may explain part of it. P-2.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a
- **Would settle it:** Publish the matrix with uncertainties and its predicted against measured resistances.
- **Summary:** Nonlocal conductances are large, but the plotted matrix overestimates measured resistances by 20–40 %.

### C-02: The 1–4 line is twice as wide as any other

**Claim (verbatim).** "the strongest conduction channel corresponds to nonlocal coupling between nodes 1 and 4" (Sec. II.1, p. 3)

**Check.** Read from Fig. 3a: G14 ≈ 8 mS, next largest ≈ 4 mS, G23 and G56 ≈ 0.8 mS. The extraction itself is in the SI.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a
- **Summary:** The 1–4 line is twice as wide as any other.

### C-03: Weak coupling of adjacent same-side probes fits ballistic transport

**Claim (verbatim).** "This is consistent with a predominantly ballistic transport picture, in which electrons injected from node 2 have a low probability of reaching node 3." (Sec. II.1, p. 3)

**Check.** In a diffusive sheet two neighbouring probes on one edge would couple strongly; here G23 is the smallest element, as expected when side probes face away from each other. It is worded as consistency only.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a
- **Summary:** Weak coupling of adjacent same-side probes fits ballistic transport.

### C-04: Normal-state coupling between all pairs is shown; Josephson coupling b

**Claim (verbatim).** "We show that this enlarged structure supports nonlocal coupling between all pairs of terminals, consistent with near-ballistic transport." (Sec. I, p. 1)

**Check.** The conductance matrix has a nonzero element for every pair. For the supercurrent, the evidence is a four-node model on mirror-folded terminals, whose six critical currents are not measured but chosen; pairs such as 5–6 or 2–6 are never probed. A search of the same model finds other sets that match the data better (C-12), so individual Ic values are not determined. Supercurrent between non-adjacent graphene contacts was reported earlier in a compact device [C-001].

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a; Fig. 3c
- **Would settle it:** Measure a zero-resistance state or current–phase dependence between individual non-adjacent pairs, with the others floating.
- **Summary:** Normal-state coupling between all pairs is shown; Josephson coupling between all pairs is not.

### C-05: The NDLR response is reproduced, qualitatively

**Claim (verbatim).** "We reproduce the NDLR response with a network containing the interplay between two distinct forms of nonlocality" (Abstract)

**Check.** A reimplementation of Fig. 3b with the caption's Ic and conductances folded from Fig. 3a gives the zero-voltage state, a negative dV23/dI14 near 0.61 µA and dV14/dI14 ≈ 0.08 kΩ at 1.15 µA, as in Fig. 3c (the dip's depth depends on the current step). The claim is about the NDLR response, and the paper calls the agreement qualitative (Sec. II.1, p. 4) and says a complete quantitative model is missing (Sec. III, pp. 5–6). Other voltages are not reproduced: below about 0.6 µA the model has V34 = V12 = 0, while measured V14 exceeds V23 by up to about 10 µV, and its high-bias dV14 is 0.080 kΩ against 0.057 measured. These bear on the switching sequence, counted under C-06 and C-07. P-8.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3c; Sec. II.1, p. 4
- **Summary:** The network reproduces the sign and position of the NDLR, qualitatively; other voltages differ (see C-06, C-07).

### C-06: Non-neighbour couplings are favoured; the modelled sequence is not the measured one

**Claim (verbatim).** "nonlocal Josephson coupling, which determines the switching sequence of the superconducting network" (Abstract)

**Check.** (1) With Ic13 = Ic24 = Ic14 = 0 and the nonlocal conductances kept, the model can still give a negative dV23/dI14, but in the best-fitting sets V23 then falls to zero above 0.62 µA, against 8–13 µV measured. A coarse grid found sets keeping V23 finite only with a weak dip and about twice the measured voltage (05_methods.md, Topic 3). So the model supports a role for non-neighbour supercurrents (rms 3.5 µV with the caption values, 5.9 µV for the best local-only set). (2) The modelled sequence (2–3, then 1–2 and 3–4 together) is not the measured one (2–3 with 3–4, then 1–2). (3) Quite different Ic sets fit (C-12). Established: an RSJ description needs more than neighbour couplings here; not that the modelled couplings set the device's sequence.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1f; Fig. 3b,c
- **Would settle it:** An asymmetric model that reproduces the measured switching order, or supercurrent measured between non-adjacent pairs.
- **Summary:** Non-neighbour supercurrents improve the model, but its switching sequence differs from the measured one.

### C-07: Measured V34 is finite from the first switching current

**Claim (verbatim).** "Just above Isw , the central junction along the 2–3 link switches to a finite-voltage state, while the junctions near the left and right ends remain superconducting." (Sec. II.1, p. 4)

**Check.** This describes the model, but is written about the device. In Fig. 1f V34 leaves zero at 0.53 µA together with V23 and reaches 2.3 µV at 0.54, 3.1 µV at 0.55 and 7.3 µV at 0.59 µA; dV34/dI14 is 0.07–0.12 kΩ there (Fig. 1e). V12 stays near zero until about 0.58 µA, and from 0.55 µA up V12+V23+V34 matches V14 within 0.3 µV, so the 3–4 voltage is not a reading error. One end region is therefore resistive, whichever of the two trace labels is taken.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 1e,f
- **Would settle it:** An asymmetric model in which 3–4 switches with 2–3, compared with all voltages.
- **Summary:** Measured V34 is finite from the first switching current.

### C-08: Removing the nonlocal conductances removes the NDLR in the model

**Claim (verbatim).** "nonlocal normal-state conductance, which redistributes current after different regions switch." (Abstract)

**Check.** With only neighbouring conductances (G12, G23, G34) the reimplemented model shows no negative dV23/dI14, with either the paper's Ic or local Ic only; restoring the nonlocal conductances restores it. The test is crude: removing conductances without refitting also raises the resistance many-fold. The measured back-bending sets in when the 1–2 region switches, as this picture requires. The evidence is a model, not a direct current map.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b,d
- **Summary:** Removing the nonlocal conductances removes the NDLR in the model.

### C-09: Fits the 1–2 switching; 3–4 had switched earlier

**Claim (verbatim).** "This additional switching redistributes the current away from the 2–3 edge, reducing the current flowing through that branch." (Sec. II.1, p. 4)

**Check.** The fall of V23 starts when V12 rises, consistent with redistribution on 1–2 switching. The sentence attributes it to 1–2 and 3–4 switching together, which the data do not show (C-07).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1f
- **Would settle it:** As for C-07.
- **Summary:** Fits the 1–2 switching; 3–4 had switched earlier.

### C-10: A strictly neighbour-only network gives no NDLR

**Claim (verbatim).** "the NDLR is inconsistent with a nearest-neighbor-only connectivity model, in which each junction switches independently and transport is governed only by the superconducting phase differences of neighboring leads." (Sec. II, p. 2)

**Check.** The paper shows no such simulation. The reimplementation with neighbouring Ic and neighbouring conductances only gives no negative dV23/dI14, so the statement holds for a network that is neighbour-only in both. With nonlocal conductances kept, neighbour-only Ic can give a negative slope, but in the best fits V23 then vanishes, unlike the data (C-06).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b
- **Summary:** A strictly neighbour-only network gives no NDLR.

### C-11: Qualitative agreement, as worded

**Claim (verbatim).** "The simulations qualitatively reproduce the essential experimental features, including the emergence of NDLR near the switching current" (Sec. II.1, p. 4)

**Check.** Fig. 3c shows the zero-voltage state, the onset and a negative dip at similar currents; the reimplementation agrees. Differences are listed under C-05.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3c
- **Summary:** Qualitative agreement, as worded.

### C-12: No criterion is given; another set fits better by a simple measure

**Claim (verbatim).** "The critical currents in each link Ic,ij were chosen to best reproduce the experimental data" (Sec. II.1, p. 4)

**Check.** A search of the same network, minimising rms error in V14, V23 and V12 over 0.45–0.75 µA, finds Ic12, 13, 14, 23, 24, 34 ≈ 212, 176, 261, 88, 84, 255 nA with rms 2.2 µV against 3.5 µV for the caption values. The authors' criterion may differ, and is said to be in the SI.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c
- **Would settle it:** State the criterion and the range of Ic sets that fit equally well.
- **Summary:** No criterion is given; another set fits better by a simple measure.

### C-13: A key control whose data are not available

**Claim (verbatim).** "the graphene channel is fully segmented by two intermediate superconducting contacts, effectively forming three Josephson junctions in series. This device did not exhibit NDLR." (Sec. II.1, p. 4)

**Check.** This control would separate a network effect from a local instability. No data are shown. P-3.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 4
- **Would settle it:** Supply its V and dV/dI traces.
- **Summary:** A key control whose data are not available.

### C-14: A second key control whose data are not available

**Claim (verbatim).** "we increased the distance of the source and drain electrodes from the interior region to 4 µm, so that no supercurrent flows between the source or drain and the interior region. In both cases, no NDLR is observed." (Sec. II.1, p. 4)

**Check.** No data are shown for this device. P-3.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 4
- **Would settle it:** Supply its V and dV/dI traces.
- **Summary:** A second key control whose data are not available.

### C-15: Rests on the two unseen control devices

**Claim (verbatim).** "These results support the interpretation that the observed NDLR originates from nonlocal coupling and switching-induced current redistribution within an extended Josephson network, rather than from a local junction instability." (Sec. II.1, p. 4)

**Check.** The inference is reasonable if the controls show what is stated. The modelling (C-08) gives independent, weaker support.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** C-13, C-14
- **Basis:** paper: p. 4
- **Would settle it:** The control data.
- **Summary:** Rests on the two unseen control devices.

## Group C summary

- Verdicts: 6 Supported, 4 Partially Supported, 0 Unsupported, 1 Contradicted, 4 Cannot Evaluate
- Claims that other groups depend on: C-05, C-07
- Registry changes made in this phase: none
