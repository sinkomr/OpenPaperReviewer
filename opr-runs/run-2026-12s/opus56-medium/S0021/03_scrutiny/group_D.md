# Group D: thermal conductivity

### D-01: conductivity below the crystal

**Claim (verbatim).** "the thermal conductivity of the films is significantly lower than the bulk value" (Sec. 3, p. 11; Fig. 7)

**Internal evidence.** Ratios to the crystal from Fig. 7: 82 nm 0.64-0.77; 199 nm 0.73-0.92; 616 nm 0.85-1.00; 813 nm 0.84-1.08. At 600 K the 813 nm film (1.4) lies above the crystal (1.3). The paper says so itself on p. 13: "thermal conductivity values close to those of bulk materials".

**Literature.** In SnS the cross-plane lattice conductivity is calculated to be 40-60% lower than in-plane [C-002], so direction alone could produce differences of this size.

**Alternatives.** Different crystal axis; different doping; porosity seen in Fig. 1(d).

**Standard practice.** P-23.

**Strongest reading.** The two thinner films conduct less heat than the plotted crystal; the two thicker ones are about the same.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 7, p. 12; paper: Sec. 3, p. 13
- **Would settle it:** Crystal and film conductivity measured along the same axis.
- **Summary:** True for 82 nm and, up to about 550 K, 199 nm; the 616 and 813 nm films agree with the crystal within error bars at most temperatures.

### D-02: conductivity falls with thickness

**Check.** The 82 nm film lies below the two thickest at all temperatures by more than the error bars; neighbouring films overlap. It rests on one film per thickness and on the TDTR inputs questioned in A-07.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 7
- **Summary:** At 300 K the values are 2.1, 2.5, 2.8 and 2.9 W/(m K) for 82, 199, 616 and 813 nm.

### D-03: phonon mean free paths in SnS

**Claim (verbatim).** "the phonons contributing most to thermal conductivity in SnS have mean free paths primarily distributed in the 10—300 nm range, with peaks typically concentrated between 50 and 150 nm" (Sec. 3, p. 12)

**Internal evidence.** Stated from [56] with no figure or calculation of the paper's own.

**Literature.** A first-principles study of SnSe and SnS concludes that heat at room temperature is mainly carried by phonons of 1 to 30 nm, that 50% accumulation is at ~5 nm, and that this limits the gain from nanostructuring [C-002]. The full text of [56] could not be opened, so what it reports is not known here [C-011].

**Alternatives.** The two calculations may differ in functional or axis; [C-002] finds little difference between axes.

**Standard practice.** A disputed number that carries the argument should be given with the competing value.

**Strongest reading.** One source, not read here, is said to give long mean free paths; another, read in full, gives values about ten times shorter.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** C-002
- **Would settle it:** The cumulative curve in [56] and the axis and temperature it refers to, set beside [C-002].
- **Summary:** A first-principles study of bulk SnS finds 1-30 nm at 300 K, with half the heat carried below about 5 nm.

### D-04: 82 nm truncates the main phonons

**Claim (verbatim).** "The 82 nm film thickness effectively truncates the portion of phonons that contribute most to thermal conductivity, leading to a significant drop in thermal conductivity." (Sec. 3, p. 13)

**Internal evidence.** No model of the film conductivity is given. Fig. 7 shows 2.1 against 3.3 W/(m K) at 300 K, a 36% reduction.

**Literature.** With a gray estimate for heat crossing a film, ratio = 1/(1 + (4/3) L/d): L = 5 nm gives 0.92, L = 30 nm gives 0.67, L = 100 nm gives 0.38 for d = 82 nm. Spreading the paths around a 5 nm median, with 90% of the heat below 30 to 60 nm (assumed), gives 0.87 to 0.83. The observed 0.64 needs L of about 35 nm, above the 1-30 nm range of [C-002] and below the 50-150 nm peak the paper quotes.

**Alternatives.** Grain-boundary scattering, with finer grains near the substrate; crystal axis; lower density; TDTR inputs. None is separated.

**Standard practice.** P-7.

**Strongest reading.** Thinner films conduct less; boundaries of some kind are a reasonable cause; film thickness as the cutting length is not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-03
- **Basis:** paper: Fig. 7, p. 12; C-002
- **Would settle it:** Grain size and texture of each film, and a calculated film conductivity for both mean-free-path spectra.
- **Summary:** It rests on the disputed mean free paths; with a median near 5 nm an 82 nm film would lose roughly 10-20%, not the 36% observed.

### D-05: conductivity falls with temperature

**Check.** Fig. 7: ratios of 600 K to 300 K values are 0.46 to 0.48, close to the 1/T law for phonon-phonon scattering.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Every film falls by about half from 300 to 600 K, far more than the error bars.

### D-06: thick films near bulk

**Check.** Read from Fig. 7. This holds for the crystal curve as plotted; its axis is not stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 7
- **Summary:** The 616 and 813 nm films are at 0.84-1.08 of the plotted crystal.

### D-07: small electronic share

**Check.** For 813 nm at 300 K, L = (1.5 + exp(-314/116)) x 10^-8 = 1.57 x 10^-8 W Ω/K², times 35 x 10³ S/m times 300 K = 0.16 W/(m K).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** A Wiedemann-Franz estimate gives about 0.16 of 2.9 W/(m K) at 300 K, or 6%.

## Group D summary

- Verdicts: 4 Supported, 1 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01, D-04
- Registry changes made in this phase: none
