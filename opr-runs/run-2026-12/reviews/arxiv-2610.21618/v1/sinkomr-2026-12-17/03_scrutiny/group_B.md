# Group B: Zero-bias plasticity in batch A (Figs 1 and 2, Table 1)

### B-01: Similar initial photocurrents

**Check.** Read from Fig. 1b (300 dpi, +/- 10 nA): 365 nm pulses 3 to 5 at about 565, 605 and 633 nA (mean about 601); 455 nm pulses 3 to 5 at about 627, 593 and 613 nA (mean about 611). Agrees with 600 and 611 nA. Similar starting values do not show that the two trains started from the same device state (order and rest are not stated, see B-03).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Pulse 3 to 5 means read from Fig. 1b agree with 600 and 611 nA.

### B-02: +38 % at 365 nm and -22 % at 455 nm at equal flux

**Claim (verbatim).** "the photocurrent increases by 38 % under 365 nm (potentiation), with most of the change happening within the first 20 pulses, while it decreases by 22 % under 455 nm (depression)" (Sec. 3.1, p. 4)

**Internal evidence.** Fig. 1b,c show the two trains. Read from Fig. 1b: 365 nm from about 600 to about 820 nA at pulse 60 (+37 %, +/- 2 %); 455 nm from about 610 to about 480 nA (-21 %, +/- 2 %); Fig. 1c ends at about 1.37 and 0.78 to 0.80; Table 1 gives x1.38 and x0.78. Fig. S3 gives the raw samples. The direction of the change is visible in every sample group of both runs (A-02); the size of the 455 nm change depends on which samples are counted (about 12 % for the highest samples, 22 % for the mean). One device, one run per wavelength, no repeat or uncertainty (P-3, P-20). Scatter: pulse-to-pulse standard deviation 9 to 13 nA on a change of 140 to 270 nA, so the change is far beyond noise.

**Literature.** The behaviour belongs to the known light-soaking family of thin-film photodiodes [10]; nothing contradicts a metastable photocurrent change of this size.

**Alternatives.** (i) History: the two trains were "recorded three minutes apart" and the order and the prior rest are not stated (see B-03). (ii) Response-kinetics or sampling change (A-02). (iii) Drift of the LED output or of the device between runs: no stability record of the photocurrent without light history is given for batch A (Fig. S1 is for batch B in the dark). Each is partly addressed by the similar starting values (B-01) and by the opposite signs.

**Standard practice.** A repeat on the same device and on other devices, with the order alternated, is the usual minimum (P-7, P-20); the paper states that device statistics are left to future work.

**Strongest reading.** In one batch-A device, under the stated protocol, the pulse-averaged photocurrent as defined in Sec. 2 rose by 37 to 38 % under 365 nm pulses and fell by 21 to 22 % under 455 nm pulses at the same nominal flux, in trains recorded three minutes apart. This is the claim as written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1b,c, p. 4; Fig. S3, p. 21
- **Summary:** Numbers reproduce from Fig. 1b; one device and one run each, so the size is not shown to be reproducible.

### B-03: "Direction of change set by the photon energy alone"

**Claim (verbatim).** "with a direction of change set by the photon energy alone" (Abstract; also Sec. 3.1, p. 4; Conclusions, p. 15)

**Internal evidence.** What is shown: (a) batch A, one device, two wavelengths (365 and 455 nm) at 3.2e14 photons cm-2 s-1, 5 ms pulses, opposite signs (Fig. 1b,c); (b) batch B, one device, dark current after cumulative 5 min exposures at seven wavelengths in order of increasing photon energy (Fig. 3a), with potentiation at 455 and 365 nm; (c) batch B zero-bias photocurrent, 455 nm only, potentiating (Fig. 5a,b). Points against "alone": (1) the same photon energy (455 nm, 2.73 eV) depresses the zero-bias photocurrent in batch A and potentiates it in batch B, which the paper attributes to the sample (p. 6), so the sign is not set by photon energy alone across samples; (2) within batch A the depression at 455 nm depends on dose (30 % at 4.7 times the flux, Fig. 1c; deeper for higher frequency and longer pulses, Fig. 2b,d), and only two wavelengths were measured; (3) in the Fig. S2 pair the 365 nm train starts at about 650 nA and the 455 nm train at about 1650 to 1750 nA, while the 455 nm trains of Fig. 2b,d start at about 600 to 640 nA at the same flux (with longer pulses, 25 to 45 ms against 10 ms; pulse 3 of the S2 train is at about 1520 nA, pulses 1 and 2 being the excluded 1750 and 1660 nA), and both Fig. S2 trains end at about 1150 to 1190 nA: this is what a common steady level approached from below and from above looks like, and with the order of the trains unstated, the 455 nm train may be erasing a state written three minutes earlier; (4) the Conclusions (p. 15) say that "the photon energy and the density of carriers generated at the interface" decide the sign "together", and Sec. 3.2 says the larger interface carrier density "favours the capture" at 365 nm: the paper's own mechanism is therefore not "photon energy alone". The spectral evidence (b) is cumulative (the paper says history and wavelength "are not independent"), on dark current, not on the zero-bias weight.

**Literature.** In the closest prior work the sign of the response is likewise set by the wavelength within one device [20][21] (C-005, C-006), but by different mechanisms; this says nothing about the present sign.

**Alternatives.** History or starting state (see (3)); dose and flux (see (2)); sample differences (see (1)); response kinetics (A-02). None is excluded by a dedicated measurement.

**Standard practice.** For a sign reversal attributed to wavelength: alternating sequences (up, down, up) from a defined reset state, at least two doses per wavelength, and several devices (P-6, P-7, P-8, P-12).

**Strongest reading.** In one batch-A device, trains of 365 nm and 455 nm pulses at equal nominal flux moved the pulse-averaged photocurrent in opposite directions; in a second batch, 455 nm light potentiated. That the sign is set by photon energy alone (and not also by dose, starting state and sample) is not established.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** none
- **Basis:** paper: Fig. 1b,c, p. 4; Fig. 3a, p. 6; Fig. 5a,b, p. 9; Fig. S2, p. 20; Conclusions, p. 15
- **Would settle it:** on several devices, from a defined reset state, apply alternating 365 nm and 455 nm trains in both orders and at two or more doses each, and record the sign of every step.
- **Summary:** Opposite signs at 365 and 455 nm are shown in one device; "alone" is undercut by the 455 nm sign flip between batches, dose dependence, an unstated train order and the paper's own conclusion.

### B-04: Depression of 30 % at 4.7 times the flux

**Check.** Fig. 1c: 455 nm at 1.5e15 cm-2 s-1 ends at about 0.70 (+/- 0.02); 1.5e15 / 3.2e14 = 4.7. Table 1 gives x0.70. Agrees.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 1c gives about 0.70 at 4.7 times the flux.

### B-05: 365 nm potentiation saturates within about ten pulses at 10 to 45 ms

**Check.** Fig. 2a,c: the 365 nm traces reach their plateau within about 10 pulses. Plateaus read from Fig. 2a (+/- 15 nA): about 900 to 950 (5 Hz, drifting down to about 895 at pulse 80), about 950 (10 Hz), about 960 to 975 (20 Hz): consistent with 906 to 963 nA. Fig. 2c plateaus rise from about 1050 nA (10 ms) to about 1200 nA (45 ms), a 14 % increase, which fits "slightly". Note that 10 to 45 ms pulses saturate within ten pulses while the 5 ms train of Fig. 1b takes about 30 to 50 pulses.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Plateaus and saturation read from Fig. 2a,c match the text.

### B-06: 455 nm depression depends on frequency and pulse length

**Check.** Fig. 2b: end-of-train values about 475 nA (5 Hz) and 402 nA (20 Hz); Fig. 2d: about 430 nA at the shortest pulse down to about 400 nA at 45 ms. The trend (higher frequency or longer pulse, deeper depression) is visible in both panels. The runs of a series were taken minutes apart (p. 5), yet the first pulses of all 455 nm runs in Fig. 2b,d start at about 600 to 640 nA, which shows that the starting level is regained between runs. The paper compares absolute photocurrents rather than normalised ones because of possible carry-over.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Trends and end values read from Fig. 2b,d match; runs were sequential.

### B-07: Fast saturating potentiation versus slow depression; rate tunable by dose

**Check.** The asymmetry is visible at equal flux (Fig. 1c: 365 nm nearly saturated by pulse 30 to 50, 455 nm still falling at pulse 60), and in Fig. 2. "the rate of plasticity can be tuned through the number of photon delivered per pulse" holds for the depression (Fig. 2b,d); for the potentiation the saturation within about ten pulses is the same for 5 to 20 Hz and 10 to 45 ms and the plateau moves by 6 to 14 %, so the rate is not tuned. The asymmetry in Fig. 2 compares fluxes that differ by a factor 4.8 (3.1e14 and 1.5e15).

**Strongest reading.** The depression, but not the potentiation, depends strongly on frequency and pulse length; potentiation saturates quickly in all tested settings.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a-d, p. 5; Fig. 1c, p. 4
- **Would settle it:** a dose series for the 365 nm branch at pulse parameters that do not saturate within ten pulses.
- **Summary:** Holds for the 455 nm depression; the 365 nm potentiation saturates quickly whatever the pulse parameters.

### B-08: Up to 19 distinguishable levels per branch

**Claim (verbatim).** "with up to 19 distinguishable levels per branch" (Abstract; Table 1; S2)

**Internal evidence.** Recomputed from the stated rule (excursion / 2 sigma + 1): 270/18.6 + 1 = 15.5 (printed 15); 139/26.6 + 1 = 6.2 (6); 226/26.2 + 1 = 9.6 (9); 471/25.6 + 1 = 19.4 (19); the printed values are truncated, not rounded. The count "19" belongs to the 455 nm train of Fig. S2 (10 ms pulses, 4.7 times the flux of the 365 nm train); its potentiation counterpart has 9 levels, and at equal flux and 5 ms the values are 15 and 6. "Up to 19 per branch" is therefore a maximum over conditions that no single condition reaches for both branches. The 19-level train starts at about 1650 to 1750 nA, whereas the same wavelength and flux start at 600 to 640 nA in Fig. 2b,d (longer pulses, 25 to 45 ms; the difference may in part come from the pulse length), so the train may be erasing a potentiated state (B-03). The criterion (levels spaced by 2 sigma along a fitted saturating curve, sigma from the last 20 pulses) is lenient, because two Gaussians 2 sigma apart overlap by about 16 % at the midpoint; levels are addressed by pulse number along one curve and the reproducibility of reaching a given level from a given start is not shown.

**Strongest reading.** By the stated rule, one 10 ms depression train has about 19 levels, the other branch of that pair 9; at equal flux, 15 and 6.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table 1, p. 13; S2 and Fig. S2, p. 20
- **Would settle it:** repeated trains from a common reset state and the level occupancy accuracy (how often each pulse count reaches the same level).
- **Summary:** 19 levels is correct by the stated rule for one 10 ms depression train; the other branch has 9, and at equal flux 15 and 6.

### B-09: No electrical energy spent

**Claim (verbatim).** "No electrical energy is spent for writing or reading however." (Sec. 3.3, p. 13)

**Check.** At the device terminals the bias is 0 V and the device delivers current, so no electrical energy is supplied to it. The light source and the readout instrument consume electrical energy that is not counted, and the incident optical energy is 56 to 530 nJ per pulse (B-10), which the paper states in the same paragraph and calls "larger than the values reported for micrometre-sized devices". For the electrical reset of batch B a -1 V bias is applied (Fig. 5). The abstract's "no electrical energy spent" and Table 1's "0" therefore hold for the device bias only.

**Strongest reading.** No bias is applied to the device for writing and reading in zero-bias operation; optical energy per pulse is 56 to 530 nJ.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 13; Fig. 5, p. 9-10
- **Would settle it:** state the energy per pulse of the LED driver and of the readout, or word the claim as "no bias applied to the device".
- **Summary:** True for the device terminals; the optical energy is large and the source and readout energy are not counted.

### B-10: Optical energy per pulse

**Check.** Recomputed: 0.17 mW cm-2 x 0.08 cm2 x 5 ms = 68 nJ; 3.2e14 photons cm-2 s-1 at 2.73 eV is 0.14 mW cm-2, giving 56 nJ; 0.66 mW cm-2 x 0.08 cm2 x 10 ms = 0.53 uJ. Agrees with 56 to 70 nJ and "up to 0.5 uJ".

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Energies recomputed from the stated flux, area and pulse length.

### B-11: Energy expected to scale with area

**Check.** The incident energy per pulse at fixed irradiance and pulse length scales with the illuminated area by arithmetic; the statement is phrased as an expectation. What is untested is that the plasticity (relative change against read noise) survives at the area of the devices the paper compares with; one area (8 mm2) was measured. This is a note on the comparison, not a flaw in the stated scaling.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Energy at fixed irradiance scales with area; operation at small area is not shown.

### B-12: Photocurrent at zero bias writes and reads the weight

**Check.** Fig. 1 and Sec. 2: the current is recorded in short circuit and the same pulse changes the state and reports it. This holds for batch A. A consequence stated in Sec. 3.1 is that the pulse is "at the same time the write signal ... and the read signal"; a read that leaves the state unchanged is not demonstrated, whereas the network simulation reads weights without altering them (G-05).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Photocurrent at 0 V both changes and reports the state in batch A.

## Group B summary

- Verdicts: 8 Supported, 4 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-02 (C-06, G-01, G-03), B-03 (H-02)
- Registry changes made in this phase: none
