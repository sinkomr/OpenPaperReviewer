# Group C: Matching and interfaces

### C-01: spin-down SLD match

**Check.** Table S2: 7.139 − 4.338 = 2.801 against 2.806 (×1e-6 Å⁻²); the 68% intervals are about ±0.2. The match is a property of the fitted values, conditional on the model.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Recomputed from Table S2.

### C-02: spin-down Q1 absent

**Check.** Fig. 2 shows no spin-down peak where the spin-up Q1 peak sits, and the forward calculation agrees. That position is about 0.070 Å⁻¹ (period 93 Å), not 0.08, which matches the uncorrected XRR peak (0.082) instead.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The peak is absent; its quoted position is slightly high for the neutron data.

### C-03: contrast and Q1 grow with Co

**Check.** Table S2 gives 2.696 − (5.597 − 4.474) = 1.573 and 2.643 − (4.630 − 4.434) = 2.447. Fig. 2 spin-down Q1 rises from about 3e-3 (Fe60) to 1e-2 (Fe45).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Numbers and figure agree.

### C-04: Q2 peak from reduced-moment interfaces

**Claim (verbatim).** "the Bragg peak at 𝑄 ≈ 0.14 Å−1 in this channel can be attributed to the interfacial regions at the top and bottom of each magnetic layer, where the reduced magnetic moment leaves a region with a small SLD contrast" (§3.1)

**Internal evidence.** Fig. 2 shows a spin-down peak near 0.136 Å⁻¹ for Fe80, reproduced by the fit. 0.14 Å⁻¹ is the second order of the 93 Å period, as the text says (Λ/2). The model fixes the interface nuclear SLD to that of the magnetic layer and lets only the moment vary. The forward calculation shows the fitted reduction raises Q2 about five-fold over a full-moment model.

**Literature.** Reduced interface moments in amorphous FeZr-based multilayers are reported [C-003]; this makes the reading plausible but does not test it in these samples.

**Alternatives.** (i) Chemically intermixed or lower-density interfaces with a different nSLD: not fitted in the paper; a crude full-moment scan recovered about half to two thirds of the Q2 height. (ii) Unequal nuclear thickness or different top and bottom interface widths: spin-up also shows weak even-order structure; not tested. (iii) Polarisation leakage: spin-up has only a weak peak there, so leakage is unlikely to produce it.

**Standard practice.** An alternative model with independent interface nSLD and mSLD, compared by evidence (P-8, P-25).

**Strongest reading.** The data favour, within the fitted model family, an interfacial deviation from the simple two-layer contrast, consistent with a reduced moment. A magnetic origin has not been separated from a nuclear one.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: §2.3, §3.1, Fig. 2; C-003
- **Would settle it:** Refit with free interface nSLD (and separate top/bottom widths) and compare evidences, ideally with XRR co-refined.
- **Summary:** The magnetic attribution is built into the model; a nuclear interface layer was not tested.

### C-05: interface regions in all samples

**Claim (verbatim).** "These interfacial regions are present in the SLD profiles of all samples, though most clearly resolved in Fe80 Co10 Al8 Zr2" (§3.1)

**Internal evidence.** Table S2 gives internal interface slabs for all four samples (2.5–5.5 Å, magnetic fraction 0.07–0.28 with upper intervals to 0.68). The slabs are part of the imposed model, so their presence in every profile is expected. The 5.2–5.5 Å roughness exceeds the slab thickness in most cases, so the plotted SLD in Fig. 2 never reaches the slab value (spin-down bumps reach about 3.6 against a nominal 6.5e-6 Å⁻² for Fe80).

**Literature.** No citation.

**Alternatives.** As for C-04.

**Standard practice.** Slab roughness should be small compared with slab thickness, or a continuous profile used (P-26).

**Strongest reading.** A model containing such regions fits all samples.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** C-04
- **Basis:** paper: Table S2, Fig. 2
- **Would settle it:** The comparison fits of B-03 for all samples.
- **Summary:** The regions are a model ingredient with weakly constrained parameters.

### C-06: deficit better constrained than thickness

**Check.** Forward calculation from Table S2: replacing (thickness d, fraction f) by (d(1−f), 0) leaves the Fe80 Q1–Q3 peak heights essentially unchanged in spin-down, and doubling d at fraction 0.5 changes them little, which supports the stated degeneracy. The integrated deficit and its interval are not reported, although the posterior samples would give them.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** A degeneracy check agrees; the deficit itself should be quoted.

### C-07: about 1 nm reduced-moment region

**Claim (verbatim).** "Interpreting the fitted SLD profiles as a whole therefore indicates that the regions of reduced magnetic moment are approximately 1 nm in extent" (§3.1; Highlights ("∼ 1 nm interfacial magnetic dead layer"))

**Internal evidence.** Table S2 internal slabs are 2.55, 3.63, 4.06 and 5.50 Å per interface (+4 to +6 Å upper intervals). With the fitted fractions the equivalent fully dead thickness d(1−f) is 2.2, 3.4, 3.6 and 4.0 Å per interface. Per interface, 1 nm is above every median; the upper 68% widths are 8.4–9.9 Å. The sum of two interfaces is 5–11 Å (5 Å for Fe80). The text does not say which is meant and gives no interval. In its favour, "as a whole" may include the 5.2–5.5 Å roughness, which spreads each plotted transition over about 1 nm; that width is then partly structural, not magnetic. The outer slab at the cap is 17–28 Å with 2–9% of the moment, which the 1 nm does not describe. The highlight calls it a "dead layer", while the fitted fractions are non-zero.

**Literature.** The Co70Zr30 study cited gives about 1 nm at each interface (8–10 Å) [C-001]; the median slab widths here (2.5–5.5 Å) are smaller.

**Alternatives.** Roughness, intermixing or a nuclear interface layer (C-04); the value also depends on the common roughness.

**Standard practice.** Quote the integrated deficit with its credible interval and state per-interface or total (P-3, P-21).

**Strongest reading.** If the reduction is magnetic, the deficit is equivalent to a few ångströms of dead material per interface, of order 0.5–1 nm per magnetic layer.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: §3.1, Highlights, Table S2; C-001
- **Would settle it:** Posterior of the integrated magnetic deficit per interface for each sample.
- **Summary:** The 1 nm figure has no definition or interval, exceeds the median fitted width per interface, and "dead" is stronger than the fit.

### C-08: consistent with other work

**Claim (verbatim).** "consistent with similar phenomena observed elsewhere" (§3.1)

**Internal evidence.** Comparison only.

**Literature.** Kurichenko et al. report interface regions of about 1 nm in Co70Zr30 [C-001]. Korelis et al. report a moment that falls with Fe90Zr10 thickness and discuss a dead-layer picture as a first approximation; their Curie-temperature fit gives a critical thickness of 6.5 Å, and no 1 nm interface width was found [C-003]. The abstract of Huang et al. concerns Curie-temperature scaling in ultrathin films on Cu(001), not an interface moment deficit [C-004].

**Alternatives.** Different alloys, spacers, temperatures and probes.

**Standard practice.** State which quantity agrees (P-12).

**Strongest reading.** Reduced magnetism at interfaces of thin amorphous layers has been reported in related systems.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-001; C-003; C-004
- **Would settle it:** A table of the compared lengths and how each was defined.
- **Summary:** The qualitative agreement holds; the cited works do not all give a comparable length.

### C-09: matching isolates interfacial scattering

**Claim (verbatim).** "matching the SLDs of adjacent magnetic and non-magnetic layers for one neutron spin state isolates the scattering contributions from the interfacial regions between them, which would otherwise be difficult to resolve" (§4; Highlights)

**Internal evidence.** In Fe80 spin-down Q1 is absent and Q2 is visible. But Fig. 2 shows spin-down Q2 peaks of comparable or greater height for Fe60 and Fe45 (about 3e-4 and 5e-4), where the layers are not matched and Q1 is strong. In the forward calculation the Fe45 spin-down Q2 (3.7e-4) also drops (to 5e-5) when the interface moment loss is removed, so the unmatched samples carry the same information. Matching removes Q1; it does not by itself make Q2 appear.

**Literature.** Selective suppression of Bragg orders by design is established practice, cited by the paper.

**Alternatives.** Q2 also depends on the interface model (C-04), so what is isolated is not only interfacial magnetism.

**Standard practice.** Show what the matched sample determines better than an unmatched one, for example posterior widths (P-6, P-14).

**Strongest reading.** Matching removes the first-order peak and leaves the second-order feature easier to see by eye.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2, §3.1, §4
- **Would settle it:** Compare the constraint on the interface parameters (posterior width or Fisher information) between matched and unmatched samples.
- **Summary:** The interfacial peak is also visible without matching, so the claimed gain is not demonstrated.

### C-10: layers magnetically independent

**Check.** Korelis et al. state that a 40 Å Al75Zr25 spacer is thick enough to suppress significant interlayer coupling [C-003]; the spacers here are 40–45 Å of Al80Zr20.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Source and spacer thickness agree.

## Group C summary

- Verdicts: 5 Supported, 5 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-04
- Registry changes made in this phase: none
