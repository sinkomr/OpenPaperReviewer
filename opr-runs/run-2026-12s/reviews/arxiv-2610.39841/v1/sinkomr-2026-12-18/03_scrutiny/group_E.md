# Group E: Temperature dependence and interlayer coupling

### E-01: Non-monotonic coercivity of the top layer in the 5 and 6 nm devices

**Check.** Fig. 6b (open symbols, ±0.1 mT) for 5 nm: 1.8 (325 K), 1.9 (275 K), 1.85 (250 K), 1.5 (225 K), 0.5 (200 K), 0.35 (175 K), 0.45 (125 K), about 0.8 (50-75 K). For 6 nm: 1.4 (325 K), 1.75 (225 K), 1.05 (150 K), 0.5 (125 K), 1.0 (10 K). So the sequence rise, fall and rise appears in both. Below the temperature where the AP window closes (about 200 K for 5 nm, 125 K for 6 nm) there is one switching, so the quantity plotted is the combined switching field, not that of T-YIG alone; the assignment of the dashed line to "T-YIG" is the authors'.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fig. 6b shows rise, fall and rise of the switching field on cooling for 5 and 6 nm.

### E-02: The dip in coercivity shows stronger coupling at low temperature

**Claim (verbatim).** "This anomalous behavior suggests that the coupling between the two YIG layers becomes stronger as temperature decreases." (Sec. 2, p. 13)

**Internal evidence.** The only evidence is the dip of the switching field (E-01) and the disappearance of the AP window (Fig. 5d,e). No measurement of coupling is shown (no minor loops, no shift of the T-YIG loop, no FMR mode splitting). The word "coupling" is also used to explain why the AP state disappears, so the same observation is the evidence and the conclusion. A sanity check: if the layers were rigidly coupled, the combined Hc would be about the thickness-weighted mean of the two layers' Hc. With T-YIG at 6.8 mT and B-YIG at 0.16 mT (Fig. S4d,c, 50 K, different films) that mean is (30 × 6.8 + 40 × 0.16)/70 = 3.0 mT. The 5 nm device shows about 0.8 mT at 50-75 K, four times lower, and the 7 nm device shows 4.5 mT. So "switch together" (p. 13) does not follow from simple coupling of the layers as measured separately, and the T-YIG of the 5 nm device must itself behave differently (a sample difference or a depinning). The film Hc values come from other samples, so this is a flag, not a proof.

**Literature.** [8] (C-001) reports that the layer dominating the SSE changes with temperature and states that the temperature dependences of the two layers' SSE coefficients and of the thermal conductivities "will eventually affect the magnon valve effect". The abstracts of [25] (C-003: spin transport in GGG up to 7 nm at room temperature) and of the uncited Oyanagi et al. (C-005: over several microns, 1.8 µm at 5 K, persisting up to 100 K) report transport lengths in GGG that differ by orders of magnitude between room and low temperature; neither abstract gives a temperature series, and the two studies differ in method.

**Alternatives.** (1) Different temperature dependences of the two layers' own coercivities that bring the two switching fields together (Fig. S4c: a plain YIG(40) film, taken as a stand-in for B-YIG, has Hc rising 16-fold on cooling); (2) different T-YIG states in each device, since each tGGG is a separate film (T-YIG Hc at 50 K: 0.8 mT for 5 nm, 4.5 mT for 7 nm); (3) the Gd moments of GGG polarising on cooling, which couples the layers through the spacer by its paramagnetism, which is a property of the spacer, not a tuned coupling; (4) pinholes or Fe-rich bridges (A-05). None is excluded.

**Standard practice.** An independent coupling measurement at each temperature (P-8, P-28).

**Strongest reading.** In the 5 and 6 nm devices the two switching fields merge on cooling; the cause is not identified.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 5d,e, 6b, S4, p. 13; C-001; C-003; C-005
- **Would settle it:** Minor loops or field-cooled shifts of the two layers at each temperature, and single-layer devices with the same spacer.
- **Summary:** No measurement of coupling is shown; merging switching fields have other ordinary explanations.

### E-03: Interlayer coupling enhances the MJR

**Claim (verbatim).** "The interlayer coupling between the two ferrimagnetic insulators is found to enhance the MJR." (Abstract, p. 2; Sec. 2, p. 15-16; Conclusion, p. 16)

**Internal evidence.** Fig. 6b: for 6 nm the MJR falls from 29% (300 K) to 17% (225 K) and rises to 34% (150 K) while the switching field falls from 1.75 to 1.05 mT; for 5 nm the MJR is about 20-23% from 325 to 250 K and 43% at 225 K, with no value below because the AP state is gone; for 7 nm both are monotonic. So the claim rests on one device at six temperatures and a single point on another. The coupling is itself not measured (E-02), and the MJR exists only where the AP window exists, so the two quantities share their cause. A direct-reading check: the 5 nm rise is one 20 point step between 250 K and 225 K. The paper offers no mechanism by which coupling raises (V_P − V_AP)/(V_P + V_AP); a ferromagnetic coupling favours the parallel state.

**Literature.** [16] (C-002) has no interlayer coupling in its model. [8] (C-001) reports that the layer dominating its SSE changes with temperature and that the spacer's magnon decay length varies with temperature (3.5-4.5 nm between 100 and 200 K).

**Alternatives.** (1) The temperature dependence of J_B/J_T and of transmission through GGG, including the different transport lengths reported in GGG at room and at low temperature (C-003, C-005); (2) V_AP read at the dV/dH minimum as the AP window collapses, with the layers partly mixed; (3) device-to-device variation (one device per tGGG; T-YIG Hc at 50 K 0.8 against 4.5 mT); (4) the MJR is a ratio, so a change in the T-YIG's own SSE with temperature moves it (D-06).

**Standard practice.** Replicates, an independent coupling measure and a model fitted to separately measured layer coefficients (P-8, P-13, P-19, P-28). None is shown.

**Strongest reading.** In the 6 nm device (and at one point in the 5 nm device) the MJR rises where the switching fields merge on cooling; a device without merging (7 nm) shows no rise. A causal role for interlayer coupling is not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** E-02
- **Basis:** paper: Fig. 6b, Fig. 5d,e, p. 15-16; C-001; C-002; C-003; C-005
- **Would settle it:** Repeat devices for each tGGG, plus an independent measure of coupling at each temperature, and SSE of single-layer stacks with the same spacer to separate the layers' own temperature dependence.
- **Summary:** A correlation in one device and one point in a second; causation by coupling is not tested.

### E-04: MJR is non-monotonic in temperature for 5 and 6 nm

**Check.** For 6 nm the MJR goes 29% (325 K and 300 K), 22% (275 K), 19% (250 K), 17% (225 K), 21% (200 K), 21.5% (175 K), 34% (150 K): clearly non-monotonic. For 5 nm it goes 23% (325 K), 21% (300 K), 20% (275 K), 23% (250 K), 43% (225 K): the first decrease is about 3 points against a reading uncertainty of ±1.5, and the increase depends on the 225 K point, with nothing below. No uncertainty on any point.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Summary:** Clear for 6 nm; for 5 nm the decrease is marginal and the increase rests on one point.

### E-05: The MJR increase coincides with the coercivity decrease

**Claim (verbatim).** "the increase in MJR coincides with the coupling-induced decrease in the coercivity of the T-YIG layer upon cooling" (Sec. 2, p. 15; Fig. 6b)

**Internal evidence.** 6 nm: MJR rises from 17% (225 K) to 34% (150 K) while Hc falls from 1.75 to 1.05 mT, and then keeps falling to 0.5 mT at 125 K with the MJR undefined. 5 nm: MJR rises between 250 and 225 K (23% to 43%) while Hc moves 1.85 to 1.5 mT; below 225 K, Hc falls to 0.35 mT with no MJR. So the coincidence holds in range for the 6 nm device and at one step for the 5 nm one. "Coupling-induced" is E-02.

**Literature.** None needed.

**Alternatives.** As E-03.

**Standard practice.** A correlation across devices with uncertainties (P-21, P-22).

**Strongest reading.** In the 6 nm device the MJR rises over the temperature range where the switching field falls; the 5 nm device shows this at one step.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** E-02
- **Basis:** paper: Fig. 6b
- **Would settle it:** The same comparison on repeat devices.
- **Summary:** Coincidence holds for the 6 nm device over several points and for the 5 nm one at a single step.

### E-06: MJR of the 7 nm device falls monotonically on cooling

**Check.** Fig. 6b, 7 nm, read ±1.5 points: 28.5% (325 K), 26% (300 K), 23% (275 K), 19.5% (250 K), 17.5% (225 K), 17% (200 K), 16.5% (175 K), 14.5% (150-100 K), 14% (75 K), 12% (50 K): monotonic non-increasing, with a few steps (200-175 K) inside the reading uncertainty. The trend itself exceeds it (28.5 to 12).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The 7 nm MJR declines from about 28% to about 12% between 325 and 50 K.

### E-07: The 7 nm device stays weakly coupled from 50 to 300 K

**Claim (verbatim).** "the coupling between the two YIG layers remains weak throughout the 50 K - 300 K temperature range, allowing the AP state to continuously persist." (Sec. 2, p. 13; Fig. 5c,f)

**Internal evidence.** The AP structure persists in Fig. 5f over the range, and the switching field of T-YIG rises monotonically (1.7 to 4.5 mT), as the standalone film does (Fig. S4d). Weak coupling is inferred from the persistence of the AP window; there is no independent measure, the same circularity as E-02.

**Literature.** None needed.

**Alternatives.** The persistence of the AP state fits any case in which the two coercivities stay apart.

**Standard practice.** As E-02.

**Strongest reading.** The AP state persists to 50 K in the 7 nm device; this is the paper's reference case for no collapse, not a measured coupling strength.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** E-02
- **Basis:** paper: Fig. 5f, Fig. S4d
- **Would settle it:** As E-02.
- **Summary:** AP persistence is shown; weak coupling is inferred from it.

### E-08: YIG coercivity rises on cooling

**Check.** The paper's own Fig. S4 shows it for two films: GGG//YIG(40) from about 0.01 mT (300 K) to 0.16 mT (50 K), and GGG//GGG(5)/Pt(1)/YIG(30) from about 3.3 to 6.8 mT, both monotonic. [31] was not accessible (C-008, metadata only; the title names sol-gel films with grains under 12 nm), so the general "expected" rests on S4. In the junction, the T-YIG at 300 K has Hc about 1.7-1.8 mT, about half the standalone film's 3.3 mT (S4d): the standalone film is not identical to T-YIG in the stack.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fig. S4 shows monotonic Hc(T) for two films; the cited source was not accessible.

## Group E summary

- Verdicts: 3 Supported, 4 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate (8 claims)
- Claims that other groups depend on: E-02
- Registry changes made in this phase: none
