# Group C: Layer dependence

### C-01: Bilayer QWS

**Check.** In Fig. 2a the first state alternates between about 0.4 V (odd d) and 0.9 V (even d).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** alternation is plain in Fig. 2a

### C-02: Layers decoupled

**Check.** Overlayer states have the wide spacing of a ~5 nm film, not that of the >40 nm film beneath (Fig. S2), which hybridised layers would not show.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** spacing matches the overlayer thickness alone

### C-03: LDOS estimate

**Claim (verbatim).** "we extract the QWS energy and linewidth (Fig. 2a) and extrapolate their spectral weight into the gap to estimate the LDOS at EF (Supplementary Note 1 and Figure S6)" (p. 7)

**Internal evidence.** E0 = 2E1 − E2 with E0's width copied from E1 and its height "estimated"; no uncertainties. The Fig. S6 example is labelled 16 ML with E1 ≈ 0.40 V and E2 ≈ 1.33 V, whereas the d = 16 trace of Fig. 2a has peaks near 0.95 and 1.77 V; S6 matches an odd thickness (d = 15). The 16 ML value in Fig. 2d is 0.5, while the S6 construction would give nearly zero.

**Alternatives.** Level spacing need not be linear near E_F; small changes of E0 move the estimate between zero and large values.

**Strongest reading.** A rough odd/even contrast in spectral weight at E_F.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 2a, 2d, S6; Supp. Note 1
- **Would settle it:** the fit table (E1, E2, width, height, E0) for all ten stacks
- **Summary:** qualitative parity contrast; the worked example does not match Fig. 2a

### C-04: E_C bilayer oscillation

**Claim (verbatim).** "EC exhibits a bilayer oscillation in its value" (p. 7)

**Internal evidence.** The paper defines E_C as the α–α separation (Fig. 1c) and warns that taking β gives a wrong E_C. Digitising Fig. 2b, the odd-d points of Fig. 2d are instead β–β separations (d = 13, 15, 17, 19, 21: 33.5, 33.9, 39.9, 35.7, 29.3 mV; plotted 33.8, 34.0, 40.2, 35.7, 29.0). Even-d values (14–22: 29.3, 27.0, 27.9, 28.9, 14.8) come from the strong pair (at d = 22 the inner of two negative-side peaks). With α–α for odd d (27.7, 27.4, 34.1, 29.9, 22.8) the odd mean is 28.4 mV and the even mean 28.3 mV without d = 22 (25.6 with it).

That substitution is right only if the even-d strong peak is an α-type process. The paper's data suggest it is β-type: in Fig. S5a (10 ML) the central strong pair is about 52.8 mV apart and the repeat step about 45.9 mV, the same ~7 mV excess as between the strong peaks of Fig. 3a (33.0 against 26.5). Then Fig. 2d compares like with like, and the strong-peak separation does alternate: each odd value exceeds its even neighbours (d = 21 only marginally over d = 20). The price is that the offset exists in even layers too (C-08).

One island per thickness is compared with no lateral area. A 15 ML stack has α–α ≈ 64 mV in Fig. 1c and 27 mV in Fig. 2b, far more than the ~6 mV odd–even contrast, so thickness is not isolated from island size.

**Literature.** Charging gaps of Pb nanocrystals scale with contact area [C-001, C-002].

**Alternatives.** Island-to-island area (capacitance).

**Standard practice.** Several islands per thickness, E_C against area, one peak definition (P-9, P-11, P-12).

**Strongest reading.** In one island per thickness, the separation of the strong peaks was larger for odd d than for the neighbouring even d.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 1c, 2b, 2d, S5a; C-001, C-002
- **Would settle it:** E_C from one stated peak definition against d for many islands of measured area
- **Summary:** strong-peak gap alternates in ten islands; definition differs from the paper's and island size is uncontrolled

### C-05: E_C and LDOS

**Claim (verbatim).** "we observe that EC is largest for overlayers with the lowest estimated LDOS at EF (Fig. 2d)" (p. 7)

**Internal evidence.** As plotted, the four largest values (d = 17, 19, 15, 13) belong to stacks with estimated LDOS near zero. The fifth such stack, d = 21 (29.0 meV), equals d = 20 and lies below d = 14 (29.5 meV), the stack with the highest LDOS. The odd values include the β offset (C-04), so the correlation is between LDOS and the strong-peak separation; with α–α values for odd d only (27.7, 27.4 mV at d = 13, 15, below d = 14) it would weaken, but that compares unlike peaks if the even strong peak is β-type (C-04).

**Alternatives.** Capacitance set by island area, not reported. A charging energy is electrostatic, and no argument is given for why it should track the LDOS at E_F at these sizes.

**Strongest reading.** In these ten islands the four largest strong-peak separations belong to stacks with low estimated LDOS.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-04
- **Basis:** paper: Figs. 2b, 2d, 1c
- **Would settle it:** as for C-04, with uncertainties on the LDOS estimates
- **Summary:** holds for the plotted strong-peak gaps in most stacks; island size and peak assignment are open

### C-06: Inner peak only odd

**Claim (verbatim).** "the collective excitation appears only for odd-number-overlayer stacks" (p. 7)

**Internal evidence.** Fig. 2c shows the weak inner peak for d = 13, 15, 17, 19, 21 and none for even d, one stack each. Even-d spectra do show outer satellites 1.5–2.5 mV beyond the strong peak. The sentence after it says "no resolvable excitation is observed for odd-number-overlayer stacks", presumably meaning even.

**Alternatives.** α too weak to resolve in even stacks at this tunneling rate (Fig. 1e shows its height varies over a factor of tens with tip height).

**Strongest reading.** The inner peak is resolved only in the five odd stacks shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2b-c
- **Would settle it:** tip-height series on even stacks, with detection limit
- **Summary:** shown for one stack per thickness at one set point

### C-07: Range of ε

**Claim (verbatim).** "The values of 𝜀 vary from 3 meV to 3.4 meV, across 14 odd-number-overlayer stacks." (p. 7)

**Internal evidence.** Fig. 2e shows five values (3.0–3.3). Fig. S4 has 24 α–β entries from "24 stacks", about three of them below 3.0 meV. Fig. 1e shows ε = 2.6–3.2 meV with tip height, so the range is set-point dependent.

**Strongest reading.** ε is about 3 meV at the stated set point.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. 1e, 2e, S4
- **Would settle it:** a table of stacks, thickness, set point and ε
- **Summary:** typical value holds; sample counts and range do not agree across figures

### C-08: ε depends on LDOS

**Claim (verbatim).** "The collective excitation energy depends strongly on the LDOS at EF, and is not observed in even layers." (p. 10)

**Internal evidence.** ε is flat (3.0–3.3 meV) over the odd stacks. The only "dependence" is between those and even stacks, where ε = 0 is assigned because no inner peak was resolved; non-detection does not measure a zero energy. The LDOS estimates of d = 19 and 21 (≈ 0.01) and d = 22 (≈ 0.26) show no graded trend.

**Alternatives.** Peak intensity, not energy, differs with parity; or the even-d strong peak is β (C-04). Fig. S5a (10 ML, outside the Fig. 2 range) supports the latter: its central strong pair exceeds the repeat step by about 7 mV, as the strong pair of the odd stack in Fig. 3a does.

**Standard practice.** Upper limits on α for even stacks and more than one stack per thickness (P-9).

**Strongest reading.** A resolvable inner peak was found in odd, not even, stacks.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** C-03
- **Basis:** paper: Fig. 2c-e
- **Would settle it:** intensity and energy of the inner peak for several islands of each parity
- **Summary:** a parity difference in visibility, not a measured energy dependence on LDOS

### C-09: Why odd layers

**Claim (verbatim).** "when QWS are absent near EF and direct quasiparticle transport is suppressed, tunneling becomes more efficient through an inelastic channel via- the collective mode" (p. 7)

**Internal evidence.** No calculation or rate comparison. Even stacks also have far stronger main peaks than any α, so the premise that they transport "elastically" while odd stacks do not is an assignment, not a measurement.

**Alternatives.** As for B-03.

**Strongest reading.** Odd stacks show a weak peak below the strong one.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-03, C-03
- **Basis:** paper: Fig. 2
- **Would settle it:** a tunneling model reproducing the α/β ratio against LDOS
- **Summary:** mechanism asserted without model or test

## Group C summary

- Verdicts: 2 Supported, 6 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-03, C-04
- Registry changes made in this phase: none
