# Group C: Mechanism and current budget

### C-01: direct observation of VAP dynamics

**Claim (verbatim).** "Here, we report the direct observation of photon-induced VAP dynamics in a current-carrying superconductor as quantized voltage signals following photon absorption." (Abstract)

**Internal evidence.** The observation is a voltage at the shunt, filtered with L/Rs between 0.46 and 4.6 µs, while the paper's own estimate of the vortex transit is 800 ps. No individual vortex, pair or trajectory is resolved. What is resolved is the net flux per pulse.

**Literature.** Pair nucleation after absorption is a theoretical prediction [C-001]; vortex-assisted counts have been treated theoretically [C-006].

**Alternatives.** Edge-vortex entry, interior pairs, phase-slip lines and brief hotspots all give nΦ0 (B-03).

**Standard practice.** A claim of direct observation of vortices normally rests on a probe that is specific to vortices (P-5, P-9).

**Strongest reading.** Photon absorption in this film produces voltage pulses whose first step carries one flux quantum and whose heights form a comb, as expected for phase slips and consistent with vortex motion.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** B-03
- **Basis:** paper: Figs. 3–6, Sec. III B
- **Would settle it:** A vortex-specific control: field, width or edge dependence.
- **Summary:** Quantized phase-slip steps are observed; vortex–antivortex dynamics are inferred.

### C-02: distinct from resistance variation

**Claim (verbatim).** "These results indicate that photon detection in a VBD is governed by a mechanism fundamentally distinct from that of resistance variation." (p. 3)

**Internal evidence.** The step size is independent of Ib and Tb (B-01, B-02), which a fixed resistance change would not give. But a resistive region of short life also ends with area nΦ0 (B-03), its n varying with Ib and Tb.

**Literature.** Zotova and Vodolazov [C-001] find pair nucleation, Joule heating and in some regimes a normal domain in one process.

**Alternatives.** Transient dissipation that recovers, which is how current-biased strips reset.

**Standard practice.** Compare with a model of a resistive transient in the same circuit (P-9).

**Strongest reading.** The step size is set by flux quantization, not by the value of a resistance.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 4, 5, Sec. II B
- **Would settle it:** Time-resolved pulses with bandwidth above 1 GHz showing discrete slips.
- **Summary:** A fixed-resistance response is excluded; a transient resistive one is not.

### C-03: phase dynamics, not resistive transitions

**Claim (verbatim).** "Our results reveal a detection mechanism governed by phase dynamics rather than conventional resistive transitions." (Abstract)

**Internal evidence.** At low index the integrals equal nΦ0. Fig. 6(a) filled symbols leave that line above index 17 at 6 µA (about 145 fWb at 34, against 70) and lie near three times nΦ0 at 3 µA, 98 mK. The paper attributes the excess to a resistive change (B-06). At 98 mK the slow part carries most of the area.

**Literature.** As C-02.

**Alternatives.** A mixed response: a flux step followed by heating.

**Standard practice.** The regime of the claim should be stated (P-5).

**Strongest reading.** At low temperature and up to about 17 steps at 6 µA, the integrated response is that of flux steps alone. The paper's reply is that resistance appears only after the vortices cross (Sec. III A) and that the fast part keeps nΦ0; that supports a phase-slip trigger, but the Abstract and Sec. IV state the contrast with resistive transitions without this limit, and the Fig. 8 operating point lies where the excess is large.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 6, Sec. III A
- **Would settle it:** Fraction of events and of area beyond nΦ0 at each operating point, including the one used for Fig. 8.
- **Summary:** Holds in part of the operating range; the paper's own data show large non-quantized area elsewhere.

### C-04: envelope modulations mean unstable generation

**Claim (verbatim).** "This behavior indicates enhanced fluctuations in the number of VAP events under these operating conditions, suggesting that the VAP generation process is not fully stabilized" (p. 4)

**Internal evidence.** Fig. 4(b) has envelope maxima near indices 2, 7, 12, 16 and Fig. 4(d) near 2, 4–5, 7, 10, 13 (read ±1). Regular maxima in a count distribution mean the counts cluster around multiples of a preferred number. With 3.8 detected photons per pulse (µin = 5, η = 0.76) and several steps per photon, that is what photon-number structure looks like, and Fig. 8(a) shows exactly such humps, spaced by about 3 steps. Panels (a) and (c), without modulation, are the broad ones relative to photon number.

**Literature.** None needed.

**Alternatives.** Photon-number peaks (above). Binning or interference artefacts are unlikely.

**Standard practice.** Compare the modulation period with the steps per photon from Eq. (4) and with µin (P-11).

**Strongest reading.** Fig. 4(b) and (d) have structure that (a) and (c) lack. The paper uses this only as motivation for the statistics of Sec. III (p. 4); its headline claims rest on Figs. 7 and 8, so correcting the sentence leaves them as they are.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(b), 4(d), Fig. 8(a)
- **Would settle it:** Fig. 4(b) and (d) repeated at two values of µin, and fitted as in Eq. (5).
- **Summary:** The modulations look like photon-number peaks, the opposite of a sign of instability.

### C-05: cutoff set by the bias current

**Claim (verbatim).** "…the pulse heights in Fig. 4(d) are truncated at around 8 nV because the Ib = 3 µA" (p. 3)

**Internal evidence.** The text gives 0.45 nV per step = 0.2 µA diverted into the shunt. Then 8 nV is 8/0.45 × 0.21 µA = 3.7 µA, more than the 3 µA bias. The same holds elsewhere: Fig. 4(b) reaches about 15 nV = 7.0 µA at 6 µA bias; Fig. 4(c) about 7.4 nV = 3.5 µA at 3 µA; Fig. 4(a) about 9 nV = 4.2 µA at 4 µA (the last within reading error of the limit). Fig. 4(d) marks 20 peaks (index 0–19) where 3 µA allows about 14 flux steps; their spacing narrows from about 0.46 to 0.38 nV above 4 nV. In Fig. 6(a) the fast-component area at index 33–34, 68 fWb, divided by L = 9.8 nH is 6.9 µA at 6 µA bias. The current diverted from the film by flux slips driven by Ib cannot exceed Ib (P-8).

**Literature.** Not needed.

**Alternatives.** Rs, Ib or the step calibration differs from what is stated; the pulse-height filter overshoots on large pulses; records with two laser pulses or noise. The paper addresses none. "Approximately 0.2 µA" leaves no room for the excess of 25 % or more.

**Standard practice.** A linearity and current-budget check of the readout (P-2, P-8).

**Strongest reading.** The histograms end near, and somewhat above, the current limit Ib·L/Φ0. The first-step calibration (B-02) and the Fig. 8 range (up to 14 steps) are within the limit; what needs evidence is that peak index equals the number of flux steps at large index.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. II B, Fig. 4, Fig. 6(a)
- **Would settle it:** Measured Rs, Ib and pulse-height calibration for each panel, with raw traces of the largest pulses.
- **Summary:** The largest pulses imply more diverted current than the bias supplies.

### C-06: Fig. 3(b) step ten times smaller

**Claim (verbatim).** "…the minimum peak amplitude in Fig. 3(b) is approximately an order of magnitude smaller than that in Fig. 4" (p. 3)

**Internal evidence.** The lowest band in Fig. 3(b) is about 3.3 nV; the step in Fig. 4 is 0.45 nV. Fig. 3(b) used Rs = 21.4 mΩ, ten times 2.13 mΩ, so Φ0·Rs/L = 4.5 nV before filtering: larger, not smaller.

**Literature.** Not needed.

**Alternatives.** A swapped wording is the likely reading of the text.

**Standard practice.** Not applicable.

**Strongest reading.** The two differ by about an order of magnitude, with Fig. 3(b) the larger.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3(b), Fig. 4, Sec. II B
- **Would settle it:** Correcting the sentence.
- **Summary:** Fig. 3(b)'s step is several times larger than Fig. 4's, not smaller.

## Group C summary

- Verdicts: 0 Supported, 3 Partially Supported, 1 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-02
- Registry changes made in this phase: none
