# Group E: Mechanism

### E-01: As-grown LSMO deficient

**Claim (verbatim).** "Our as grown LSMO is oxygen deficient." (p. 12)

**Internal evidence.** No stoichiometric reference, magnetization, transport or calibrated valence. The STEM c value would suggest expansion; the XRD c does not. LSMO strained on STO is expected to have c below bulk [C-002].

**Literature.** Oxygen vacancies expand the LSMO c axis (below about 50 mTorr growth pressure) [C-002]; virgin films measured at 3.84 Å already have some vacancy expansion [C-001].

**Alternatives.** STEM scale error.

**Standard practice.** Compare with a reference LSMO film or standards (P-13).

**Strongest reading.** Some deficiency is plausible.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1A, Fig. 5F; C-001, C-002
- **Would settle it:** EELS valence with standards, or T_C and resistivity of the LSMO.
- **Summary:** No reference measurement; XRD c (3.86 Å) and STEM c (≈3.94 Å) point different ways.

### E-02: Origin of the height increase

**Claim (verbatim).** "arising from homogeneous oxidation of the LSMO electrode followed by oxygen migration into the ferroelectric layer during polarization switching" (Abstract)

**Internal evidence.** The Discussion says oxidation of LSMO is 'a uniform transfer of oxygen vacancies from LSMO into YHO', which is oxygen going from YHO into LSMO, the reverse of the abstract's direction. The abstract's 'oxygen migration into the ferroelectric' may be a slip for oxygen vacancies, which would agree with the Discussion; the sign problem remains. The paper's own EELS (Fig. 5D) does indicate LSMO oxidation. The thickening (2.8 nm, about 8 % of the stack) is matched by the paper (p. 10) to a new ~2 nm dark layer that was not analysed; the paper does not show that this layer is oxidized LSMO or expanded YHO.

**Literature.** Removing oxygen expands the LSMO c axis (perovskite to brownmillerite under deoxygenating bias) [C-001]; lower growth oxygen pressure, below about 50 mTorr, gives larger c [C-002]. Oxidation should therefore shrink LSMO, not raise the surface.

**Alternatives.** Reduction of LSMO, a porous or decomposed interfacial layer, trapped gas, a phase change in YHO; none is tested.

**Standard practice.** Composition and O K-edge of the dark layer; layer-resolved thickness (P-10).

**Strongest reading.** Biasing thickened the stack and created a low-density-looking interfacial layer; mean L3/L2 fell.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Discussion (p. 12), Fig. 5B; C-001; C-002
- **Would settle it:** EELS/EDS across the dark layer and layer-by-layer thickness before and after, with a stated oxygen direction.
- **Summary:** Oxidising deficient LSMO should contract it, not raise the surface; the dark layer that may carry the thickening is unanalysed.

### E-03: Origin of leaky failure

**Claim (verbatim).** "originating from spatially inhomogeneous oxidation states in the pristine LSMO electrode that promote competing oxygen evolution reactions at the LSMO/Y:HfO2 interface" (Abstract)

**Internal evidence.** One lamella each. Blisters are not shown to nucleate at oxygen-rich LSMO sites. No O2 is detected. Film thickness is uncontrolled (A-06).

**Literature.** O2 evolution with deformation occurs during electroforming under high field [C-003], so blistering needs no special LSMO inhomogeneity.

**Alternatives.** Pinholes, grain boundaries, thickness variation, thermal breakdown.

**Standard practice.** Co-located valence and blister positions; a film with deliberately varied LSMO oxygen content (P-4).

**Strongest reading.** A leaky film had more variable LSMO valence, and its scanned region blistered in a way compatible with gas evolution.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 5C,G, Fig. S7; C-003
- **Would settle it:** Vary LSMO oxygen content deliberately and measure yield and blistering.
- **Summary:** Inhomogeneity and blisters are seen in one leaky lamella; cause and O2 evolution are not shown.

### E-04: Transient leakage from OER electrons

**Claim (verbatim).** "The accompanying electron generation produces leakage which is transient." (Abstract; p. 12)

**Internal evidence.** Budget (review's estimate): box ~5 µm × 1.6 µm × 40 nm = 3.4×10^-13 cm^3; 3 O per (3.9 Å)^3 = 5.1×10^22 cm^-3 gives 1.7×10^10 O and 3.5×10^10 e- = 5.6×10^-9 C (0.11 s at 50 nA; 0.28 s at 20 nA). The current in Fig. 2K is sparse streaks, about 14 % of box pixels; the box is about 31 % of the frame, so current flows for roughly 4 % of the frame time. The charge budget is then exceeded for any frame time above about 7 s (at 20 nA). Scan time is not stated. The estimate does not exclude that some electrons come from oxygen evolution (p. 12 says it 'contributes'), but nothing shows that any do: no O2 detection, no integrated current. S2A shows a capacitor leaky over whole hysteresis cycles, although a large electrode could hold many sites reacting in turn.

**Literature.** Electroforming creates vacancy filaments that carry current [C-003].

**Alternatives.** Conduction of electrons supplied by the voltage source through vacancy paths or damaged film.

**Standard practice.** Integrate current against reacted volume (P-11).

**Strongest reading.** c-AFM current appears during first modification of a region.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Fig. 2K, Fig. S2A
- **Would settle it:** I-t data and integrated charge compared with reacted oxygen.
- **Summary:** No measurement links the current to oxygen evolution; an estimate with an assumed scan time suggests the region's oxygen supplies far less charge than flowed.

### E-05: Explains variability

**Claim (verbatim).** "regions with larger oxygen vacancy concentration can still accept oxygen, explaining the device-to-device variability." (p. 12)

**Internal evidence.** No capacitor has both EELS and electrical data. The mean pristine ratio of the leaky sample (2.42) lies below that of the ferroelectric one (2.78); the model is qualitative.

**Literature.** Not needed.

**Alternatives.** Film-to-film thickness or defect differences.

**Standard practice.** Correlate valence with yield over several films (P-8).

**Strongest reading.** A hypothesis.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5D,G
- **Would settle it:** Valence maps and yield on a series of films.
- **Summary:** Mn valence is not linked to any individual device or yield.

### E-06: Later roughening is leakage

**Claim (verbatim).** "Any subsequent increase in roughness at higher voltages and/or extended cycling can be attributed to the onset of leakage effects." (p. 10)

**Internal evidence.** S4 has no scan number or bias given.

**Literature.** Not needed.

**Alternatives.** Tip wear, contamination, repeated contact scanning.

**Standard practice.** Current map of scan 14 and a zero-bias repeated-scan control (P-3).

**Strongest reading.** Roughness rose late in the sequence.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3H, Fig. S4
- **Would settle it:** Zero-bias control and current at scan 14.
- **Summary:** No current is reported for the roughening scans; S4 shows below 10 pA.

## Group E summary

- Verdicts: 0 Supported, 1 Partially Supported, 4 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
