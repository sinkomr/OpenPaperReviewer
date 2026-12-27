# Phase 3: group D, Interpretation and mechanism

### D-01: microsecond limit is not fundamental

**Claim (verbatim).** "Here we show that this limitation is not fundamental." (Abstract)

**Internal evidence.** The ringdown itself, independent of κe or loss subtraction, is about three orders above the 0.4–1.2 µs listed for earlier LN phononic crystals in Table III.

**Literature.** Ref. 5 reports about 1 µs fast decays with slower components of 10–90 µs [C-007], far below 4.9 ms.

**Alternatives.** No ordinary artefact gives a single exponential over 15 ms that scales with electrode design.

**Standard practice.** Raw decay shown.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1b
- **Summary:** A directly measured 4.9 ms total lifetime in an LN nanoresonator settles it without any model.

### D-02: prior lifetimes microseconds

**Check.** For gigahertz LN phononic crystals the cited work gives microsecond-scale decays [C-007]. Table III's own quartz entry (ref. 24, 1.02 ms at 97 MHz [C-006]) is outside the gigahertz scope of the sentence. The "widely attributed" part is background.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-007; paper: Table III
- **Summary:** Fair for gigahertz piezoelectric nanoresonators; a 100 MHz quartz resonator had 1 ms.

### D-03: comparable to the best mechanical materials

**Claim (verbatim).** "This establishes that lithium niobate, once fabrication-induced surface damage is removed, achieves an intrinsic quality comparable to the best mechanical materials" (Abstract (also p. 3: "comparable to the best silicon nanomechanical resonators [2]"; Sec. V))

**Internal evidence.** Table III compares with ref. 2 (Qi = 6.49×10^8) and omits ref. 1.

**Literature.** Ref. 1 reports Q = 4.9×10^10 at 5 GHz (τ ≈ 1.5 s) in silicon at millikelvin temperature, including low-phonon ringdowns [C-001]. That is about 100 times the Qi = 5×10^8 here and 200 times the single-phonon 2.4×10^8. Ref. 2 reports about 20–25 ms in electrostatically coupled silicon [C-002], about twice the single-phonon 11 ms here.

**Alternatives.** Ref. 1 is read out optically, not electrically; the sentence as written is about materials, so it counts.

**Standard practice.** A "best" comparison should include the best known value (P-14).

**Strongest reading.** The inferred Qi of the best LN device is within a few times that of electrically coupled silicon resonators.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** C-001; C-002; paper: Table III
- **Would settle it:** Including ref. 1 in the comparison and narrowing the wording to electrically read-out resonators.
- **Summary:** Comparable to ref. 2 silicon, but about 100 times below silicon in the paper's own ref. 1.

### D-04: strong coupling retained

**Claim (verbatim).** "while remaining an intrinsically piezoelectric platform with strong electromechanical coupling" (Abstract)

**Internal evidence.** k2eff = 5.2×10^-4 to 3.5×10^-3 for the 4760 nm device, against 0.19 for the earlier LN phononic crystals in Table III (0.19/5.2×10^-4 = 370; 0.19/3.5×10^-3 = 54). The strongly coupled 360 nm device has T1,in = 8 µs.

**Literature.** Values for refs. 4 and 5 are the paper's estimates.

**Alternatives.** Not applicable.

**Standard practice.** State the coupling of the device that has the lifetime next to "strong" (P-14).

**Strongest reading.** A piezoelectric resonator with k2eff of order 10^-3, far above electrostatic silicon, has a long lifetime.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Table III
- **Would settle it:** Lifetime and k2eff measured together over several gaps.
- **Summary:** Piezoelectric, yes; the long-lived geometry has k2eff of 0.0005–0.0035, 50–370 times below earlier LN devices.

### D-05: access at any coupling strength

**Claim (verbatim).** "this material quality can in principle be accessed at any coupling strength: the electrode spacing is a design parameter, not a fundamental constraint" (Sec. I, p. 2)

**Internal evidence.** Table II: Qi = 2.1×10^5 at 360 nm against 5×10^8 at 4760 nm. The routes named (better metal, near-field coupling without metal) are not tested.

**Literature.** Ref. 12 found electrode loss grows with coupling [C-004].

**Alternatives.** Metal and interface loss scale with mode–electrode overlap, the same quantity that sets coupling.

**Standard practice.** An "in principle" statement needs a calculation or a demonstration.

**Strongest reading.** High coupling with high Q is not excluded; it has not been shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Table II
- **Would settle it:** A device with k2eff near 0.1 and Qi above 10^8, or a loss model showing the route.
- **Summary:** In the paper's own data the strongly coupled device has Qi 2×10^5, about 2000 times lower.

### D-06: historical trade-off not fundamental

**Claim (verbatim).** "The historical coupling–coherence tradeoff that has shaped the field was not a fundamental constraint but a consequence of how these devices were made." (Sec. V, p. 5)

**Internal evidence.** Fig. 3 places this work at k2eff 5×10^-4–3.5×10^-3, not at the ~0.2 of the earlier LN devices; the paper's own three devices trade coupling for lifetime (8 µs to 21 ms). "Coherence" was not measured; only T1.

**Literature.** None.

**Alternatives.** Weaker coupling alone reduces electrode and circuit loss.

**Standard practice.** Conclusions matched to results (P-14).

**Strongest reading.** At k2eff ~ 10^-3, LN resonators can have Qi far above the earlier trend.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table II; paper: Fig. 3
- **Would settle it:** A strongly coupled device (k2eff ~ 0.1) with long T1 and T2.
- **Summary:** New devices move off the old trend at low-to-moderate coupling; they do not show high coupling with high Q, or coherence.

### D-07: earlier poor performance was surface damage

**Claim (verbatim).** "the poor coherence of previous LN nanomechanical resonators was a consequence of fabricationinduced surface damage" (Sec. I, p. 2)

**Internal evidence.** Earlier-style devices here also differ in substrate (C-02). Earlier devices also had electrodes on or near the mode, a second cause of loss that the new design changes. Coherence (T2) is not reported; κtot shows strong dephasing remains.

**Literature.** Ref. 9 supports surface TLS limiting high-surface-participation devices [C-003]; ref. 12 shows electrode loss limited on-defect devices [C-004].

**Alternatives.** Electrode loss, substrate, film thickness.

**Standard practice.** A causal claim needs the single change isolated (P-6).

**Strongest reading.** Surface processing and electrode placement together account for much longer energy lifetimes.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table IV; C-003; C-004
- **Would settle it:** Old and new processes on one wafer and design, with T1 and T2.
- **Summary:** Process matters, but there is no like-for-like control, and coherence was not measured.

### D-08: congruent LN defect density

**Claim (verbatim).** "congruently grown LN is an extremely defective crystal, with approximately one niobium antisite defect per cubic nanometer [18]" (Sec. V, p. 5)

**Internal evidence.** Background to the outlook only.

**Literature.** Not opened [C-009]. From recollection, unverified: about 1 % of Li sites carry antisite Nb, which would be near 0.2 per nm³.

**Alternatives.** Not applicable.

**Standard practice.** Cite a page for a number.

**Strongest reading.** Congruent LN is non-stoichiometric with many antisite defects.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: ref. 18
- **Would settle it:** The page of ref. 18 giving the density.
- **Summary:** The book was not opened; the devices are MgO-doped, so congruent-crystal numbers may not apply.

### D-09: orders of magnitude remain

**Claim (verbatim).** "we anticipate that orders of magnitude of improvement in T1 remain accessible" (Sec. V, p. 5)

**Internal evidence.** Internal loss is comparable to external loss at 4760 nm, so its floor is not known.

**Literature.** Ref. 9 reports a bulk TLS limit in LN [C-003], which does not by itself support large further gains.

**Alternatives.** Not applicable.

**Standard practice.** A forecast should be labelled as one; this one is.

**Strongest reading.** Further improvement is possible.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. V
- **Would settle it:** A measured or modelled floor for the remaining internal loss.
- **Summary:** An expectation with no loss budget behind it.

## Group D summary

- Verdicts: 2 Supported, 4 Partially Supported, 2 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: D-04
- Registry changes made in this phase: none
