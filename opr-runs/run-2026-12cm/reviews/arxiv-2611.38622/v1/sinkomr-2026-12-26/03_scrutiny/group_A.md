# Scrutiny: group A, Sulfur source and apparatus

### A-01: No equivalent approach for sulfides

**Claim (verbatim).** "Reactive sputtering underpins oxide and nitride thin-film technologies, but an equivalent approach for sulfides has remained elusive." (Abstract, sentence 1)

**Internal evidence.** The introduction itself states that reactive sputtering with H2S 'has also been reported' [6-8], so the unqualified sentence is broader than the body.

**Literature.** Weiß et al. [C-006] grew WS2-x from a W target in Ar/H2S. Sulfur-cracker plasma has also been used together with sputtering of a Ta metal target [C-010], for precursor films, and the authors' own SnS work [C-002] used a metal target with sulfur plasma.

**Alternatives.** Not applicable (framing statement).

**Standard practice.** P-10: novelty should be stated against the closest prior work.

**Strongest reading.** No established H2S-free, widely adopted analogue of O2/N2 reactive sputtering exists for sulfides.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Introduction; C-006; C-007
- **Would settle it:** Rewording to 'H2S-free equivalent'.
- **Summary:** H2S reactive sputtering of sulfides exists, as the paper says; what is lacking is a safe H2S-free route.

### A-02: S8 vapor is poorly reactive

**Check.** Ref. [4] [C-001] reports sulfur-deficient Sn-S films with uncracked S8, and the ICP-off control in [24] [C-002] gave mainly metallic Sn. Both are Sn-S, the standard example.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-001; C-002
- **Summary:** Matsumura and Fukata found uncracked S8 gave sulfur-deficient films; consistent with the Sn control in Ref. [24].

### A-03: H2S toxicity and hydrogen impurities

**Check.** Established hazard; the hedged 'can introduce' is consistent with refs [9,10], which were not opened.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Abstract, sentence 2; Introduction
- **Summary:** Toxicity is established; hydrogen incorporation is stated as possible only.

### A-04: H2S-free sulfur-plasma platform

**Check.** The feed gases are elemental sulfur and Ar (Experimental Section), and Table 1 lists the films. 'H2S-free' holds for the feed. The chamber does form H2S (0.3-0.4 ppm in the pump exhaust during MoS2 growth, S5), which the paper reports; its bearing on film hydrogen is judged in B-09.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Abstract, sentence 3
- **Summary:** The feed is elemental sulfur and Ar, and four sulfides were deposited; the H2S found in the exhaust is disclosed.

### A-05: Independent control of metal and sulfur supply

**Claim (verbatim).** "The plasma supplies dissociated sulfur species carrying high chemical energy to the growth surface at a rate controlled independently of the metal supply." (Abstract, sentence 4; Sec. 2)

**Internal evidence.** RF power on the target and the sulfur crucible temperature are separate settings (Fig. 1, p. 4). No sulfur flux versus T_S, and no metal rate versus RF power with plasma on, is shown. Sulfur supply does change the metal rate (ratios 0.6-0.8, Table 2). The only two-point data with different RF power, the ZnS films, give a thinner film at 30 W (350 nm) than at 5 W (440 nm) in the same 5 h (Fig. 3c, Experimental Section).

**Literature.** Ref. [24] [C-002] gives the sulfur weight loss at 100 C as 3-7 mg/h, a spread of more than a factor of two, for the same apparatus.

**Alternatives.** The metal flux that sticks may depend on the sulfur flux and re-evaporation (Zn especially); nothing excludes this.

**Standard practice.** P-7: a flux calibration of each source with the other on and off.

**Strongest reading.** Sulfur and metal are fed by separately adjustable sources. That their fluxes at the substrate are independent is by design intent and not measured. The statement about species and energy is judged in C-01.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Abstract, sentence 4; Sec. 2
- **Would settle it:** Quartz-crystal or weight-loss calibration of both fluxes over a grid of RF power and T_S, each with the other source on and off.
- **Summary:** There are two separate knobs, but neither flux was measured at the substrate and their cross-effects were not tested.

### A-06: 1-3 % of supplied sulfur is incorporated

**Check.** S in film per 40 x 40 mm substrate: 2 x 4.0e16 x 16 cm2 = 1.3e18 atoms/h = 0.068 mg/h (WS2); 2 x 5.9e16 x 16 = 1.9e18 atoms/h = 0.10 mg/h (MoS2). Divided by 3-7 mg/h [C-002] this gives 1.0-2.3 % and 1.4-3.4 %. The weight loss was measured at 100 C (WS2 used 105 C). It inherits the rate uncertainty of E-01.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-002; paper: Table S2
- **Summary:** Recomputes to 1-3 % from Table S2 and the 3-7 mg/h weight loss in Ref. [24].

## Group A summary

- Verdicts: 4 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-05
- Registry changes made in this phase: none
