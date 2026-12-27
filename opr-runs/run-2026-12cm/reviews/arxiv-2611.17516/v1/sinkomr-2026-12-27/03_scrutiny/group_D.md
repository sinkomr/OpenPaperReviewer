# Phase 3: Group D, Laser annealing and mixed phase

### D-01: Irreversible change

**Claim (verbatim).** "This path shows that the intense laser drives an irreversible change to the sample induced by exposure to the high-intensity laser without visible laser-induced damage." (§IV, Fig. 5a)

**Assessment.** About 3.8×10^3 counts at 218 GW/cm^2 going up and about 900 at 207 coming down, then a single track on the final rise. The irreversibility is clear; "without visible damage" refers to optical inspection only.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 5a
- **Summary:** The return leg sits several times below the first pass.

### D-02: Time evolution

**Claim (verbatim).** "the yield of h5 drops off gradually over a period of several seconds, while the yields of harmonics h9-h13 actually grow with time" (§IV, Fig. 5b)

**Assessment.** Note that h5 falls by less than half here, against about 90× in Fig. 6a after 10 s at higher intensity on a sample of unstated dose. The text says this exposure was at 410 GW/cm^2 while Fig. 6 used 440. No c-Si time trace is shown to exclude slow drift or heating; the opposite signs of low and high orders argue against a simple drift.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 5b
- **Summary:** h5 falls to about 0.57 and h9–h13 rise by about 1.5–1.7× in 3 s.

### D-03: Laser annealing

**Claim (verbatim).** "We show how the samples can be laser-annealed with intense non-resonant pulses" (Abstract; §IV; §VII)

**Assessment.** After intense exposure low orders drop, high orders rise, and h5 regains a four-fold polarization pattern. This fits recrystallisation of amorphous pockets on the c-Si template. The paper limits it to samples below about the critical dose (abstract order, §V, §VII), though Fig. 3b marks an annealing onset at 1.6×10^14. Authors' best reply: polarization-resolved HHG is itself sensitive to crystal symmetry. But h11 showed c-Si peaks before exposure, so a c-Si matrix or substrate was already contributing, and loss of the pocket signal by another change (heating at 100 kHz, structural relaxation, material modification) is not excluded. No Raman, TEM or diffraction on an irradiated spot is reported (P-15); Raman and electron diffraction are used on laser-modified Si [C-002]. The companion preprint cites this work for annealing [C-001], so it is not independent support.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 5, 6; C-002
- **Would settle it:** Micro-Raman (520 vs 480 cm^-1) or TEM/CBED on an annealed spot and an adjacent unexposed one.
- **Summary:** HHG signatures indicate annealing in lightly implanted samples; no structural probe confirms recrystallisation.

### D-04: Spectral change

**Claim (verbatim).** "the lower-order harmonics are quenched and the higher-order harmonics are enhanced" (§IV, Fig. 6a)

**Assessment.** Fig. 6a: h5 about 1.1×10^4 to 1.3×10^2, h7 about 1.5×10^4 to 2.5×10^3. The dose of this sample is not stated anywhere (P-8).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 6a
- **Summary:** h5 and h7 drop and h9–h15 rise by about 2–5× at equal probe intensity.

### D-05: Both phases in one spectrum

**Claim (verbatim).** "Below the critical dose, we observe a mixed phase regime where the HHG spectra display elements of both crystalline and amorphous silicon." (Abstract; §IV)

**Assessment.** Fig. 4 shows this at matched intensity with a c-Si reference for three doses (1.8, 3.5, 7.8×10^13): at about 200 GW/cm^2 h5 is about 60 to 600 times c-Si (a-Si-like), while h11–h15 reach the c-Si curves above about 300 GW/cm^2. At 200–260 GW/cm^2 the high orders of treated samples sit somewhat below c-Si, also expected for a mixture. Fig. 6a,c shows the same combination, with c-Si-like h11 polarization before annealing. The dose of the Fig. 6 sample is not stated (context suggests 1.8×10^13); it should be, but the claim does not rest on it.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 4a–e, 6a,c
- **Summary:** Enhanced low orders together with c-Si-like high orders are seen at three doses in Fig. 4 and in Fig. 6.

### D-06: Polarization recovery

**Claim (verbatim).** "after laser annealing the polarization dependence develops the sharp peaks associated with c-Si" (§IV, Fig. 6b)

**Assessment.** Fig. 6b shows the change. Each trace is normalised separately, although h5 drops about two orders, and no untreated c-Si pattern is plotted for comparison; the companion preprint shows c-Si peaks along (110) [C-001].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 6b,c; C-001
- **Summary:** h5 changes from a broad to a peaked pattern while h11 is unchanged.

### D-07: Which region emits which order

**Claim (verbatim).** "lower-order harmonics are sensitive to a-Si pockets while plateau harmonics are primarily sensitive to the c-Si regions" (§IV)

**Assessment.** The different response of h5 and h11 to exposure fits this picture. Another reading that also fits: h11 comes mainly from the c-Si substrate under a thin modified layer, and h5 from whatever near-surface material has the smaller gap.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 6b,c
- **Would settle it:** Dose or depth series showing h11 scaling with the remaining crystalline fraction.
- **Summary:** Consistent with the data, but no measurement localises the emission.

### D-08: Preferential deposition

**Claim (verbatim).** "where energy is deposited preferentially into amorphous regions" (Abstract; §VII)

**Assessment.** Strong-field ionization depends steeply on the gap, and the paper states the a-Si gap is about half that of c-Si (§III). The companion model finds two orders more carriers for 1.75 than 3.5 eV [C-001]. Preferential excitation of a-Si therefore follows from established physics, although it is not measured here. The regime is mixed multiphoton/tunnelling (companion Keldysh parameter about 1.3 [C-001]; reviewer estimate 1.6 at 210 and 1.1 at 440 GW/cm^2 for m* = 0.3 m0, n = 3.45), which does not change the direction. Whether this deposition, rather than heat accumulation, drives the annealing is a separate question, addressed under D-03.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: §III, §IV; C-001
- **Summary:** Follows from the much smaller a-Si gap, as the companion model shows; not measured directly here.

### D-09: Chemical versus structural

**Claim (verbatim).** "This suggests that the structural modification is the dominant mechanism underlying the enhanced yield of low-order harmonics and quenching of high-order harmonics." (§IV; Abstract; §VII)

**Assessment.** For doses near 2–8×10^13 cm^-2 the Ga atomic fraction is about 1×10^-4 to 3×10^-4 (dose divided by about 50 nm and 5×10^22 cm^-3), so a small chemical effect is expected and structure dominating is reasonable. At plateau doses (Ga about 0.1 % at 3×10^14, percent scale only above about 6×10^15), no annealed spectra are shown and the paper could not anneal above the critical dose. §VII ties the separation to regime 2, but the abstract and §IV state it generally, and the spectra that show the return come from one sample of unstated dose with no c-Si reference. Annealing also removes point defects and may change dopant activation, and Ga retention after exposure was not measured. Saying it allows one to "disentangle" chemistry and structure in general is wider than the data.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: §IV, §V
- **Would settle it:** EDX or SIMS before and after annealing, and a noble-gas or Si self-implant series amorphised to the same depth.
- **Summary:** Holds for the lightly implanted samples that anneal, where Ga is about 10^-4 of atoms; not tested at high dose.

### D-10: First demonstration

**Claim (verbatim).** "to our knowledge, this is the first demonstration of laser annealing in a-Si using a femtosecond laser in the tunnel-ionization regime" (§IV)

**Assessment.** Two web searches found near-infrared and 1.5 µm femtosecond crystallisation work and no mid-IR a-Si annealing precedent; this cannot establish priority. The Keldysh parameter is about 1.1–1.6 (D-08), which the companion preprint itself calls a mixed multiphoton/tunnel regime [C-001].

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** C-001
- **Would settle it:** Wording "non-resonant, mixed multiphoton/tunnelling regime".
- **Summary:** No earlier example was found, but the regime is mixed multiphoton and tunnelling, not tunnelling alone.

### D-11: Buried-structure annealing

**Claim (verbatim).** "The nonresonant IR laser can transmit deep into a substrate before depositing energy into a target area, which could be useful, for example, as a tool for annealing buried structures" (§IV)

**Assessment.** Worded as "could". Annealing was seen for pockets in a surface layer on a crystalline template; the continuous a-Si layer resisted it.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: §IV, §V
- **Would settle it:** Anneal a buried amorphous layer and section it.
- **Summary:** A prospect only; no buried target was tried and even the surface a-Si film did not anneal.

### D-12: Resilient a-Si

**Claim (verbatim).** "it does imply that a stable a-Si phase exists resilient to intense laser fields" (§V)

**Assessment.** The paper notes other laser parameters are not excluded. No data for the failed attempts are shown.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: §V; Fig. 3b
- **Summary:** With these parameters the above-critical samples did not anneal before damage; the paper states this scope.

### D-13: Cause of abrupt threshold drop

**Claim (verbatim).** "The abrupt drop occurs because at lower doses, laser annealing can heal the crystal structure and therefore mitigate the enhanced ionization resulting from amorphization." (§V)

**Assessment.** The thresholds were found by ramping, so low-dose spots were annealed on the way up. A continuous a-Si layer absorbing more than isolated pockets would give the same step without annealing.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b
- **Would settle it:** Single-step (no ramp) threshold tests on fresh spots at low dose.
- **Summary:** Consistent with the data but not tested against a layer-continuity explanation.

### D-14: Ionization at threshold

**Claim (verbatim).** "The degree of ionization at LIDT in a-Si is likely comparable or even greater than c-Si." (§V)

**Assessment.** Ref. 70 [C-004] links nonlinear absorption and harmonic emission through angular dependence in crystals; it does not calibrate yield against carrier density across different materials.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a; C-004
- **Would settle it:** Pump-probe carrier density near threshold in both phases.
- **Summary:** HHG yield is used as a proxy although the paper also says disorder changes yield independently of ionization.

## Group D summary

- Verdicts: 7 Supported, 4 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
