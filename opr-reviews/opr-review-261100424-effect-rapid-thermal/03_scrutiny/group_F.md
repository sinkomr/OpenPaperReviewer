# Group F: Significance and context

Re-read: abstract, §1 (pp. 1–3), §4.

### F-01: RTA in N2 is an effective post-deposition treatment for ALD TiN

**Claim (verbatim).** "Rapid thermal annealing in high-purity nitrogen is an effective post-deposition treatment for improving the superconducting and electrical properties of ALD-grown TiN thin films." (§4, p. 9)

**Internal evidence.** For 60 nm PEALD TiN on Si, Tc rises ≈24%, ΔT halves and Rs falls ≈29% (B-01, B-02, B-04, B-06, B-07), monotonically over six anneals. The monotonic trend gives some internal replication even though each temperature is one sample (P-20, P-48). The 20 nm result is in missing Fig. S4 (B-10). The statement generalises to "ALD-grown TiN" from one recipe, one thickness series and one substrate; no microwave loss or device property is measured.

**Literature.** Annealing changes TiN resistivity ([24], record only).

**Alternatives.** Sample-to-sample variation cannot produce a monotonic six-step trend of this size.

**Standard practice.** Repeat anneals and a second deposition run would make "effective" robust; optional for this scope.

**Strongest reading.** For this PEALD recipe on Si, RTA in N2 at 400–900 °C improves Tc, transition width and normal-state resistance.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### F-02: Low thermal budget, fabrication-compatible, practical route

**Claim (verbatim).** "Because RTA is a relatively low thermal budget and is a semiconductor fabrication compatible process, it offers a practical route to improve the quality of ALD-grown TiN for superconducting applications." (abstract)

**Internal evidence.** RTA is a standard front-end semiconductor tool, and 30 s is a short anneal: that part is uncontested. But the gains are concentrated at high temperature: at 400 °C, near the usual back-end-of-line limit, Tc rises only ≈0.06 K (2.38 → 2.44 K) and Rs ≈4%; most of the gain needs 800–900 °C (Fig. 1(b,c)). The paper says RTA can be applied "at thermally compatible intermediate stages" (§1) but does not show which stages tolerate 900 °C, nor that other device layers (Josephson junctions, Al wiring, dielectrics) survive it. "Quality … for superconducting applications" is inferred from DC properties; no resonator quality factor, loss tangent or kinetic-inductance measurement is reported. Whether the oxygen reduction persists after later air exposure or processing is not tested.

**Literature.** Xue et al. present low-temperature ALD TiN as BEOL-compatible [C-007], which frames 900 °C as outside that window.

**Alternatives.** None needed.

**Standard practice.** Demonstrate the improvement in a device metric and state the thermal-budget window (P-14).

**Strongest reading.** A short RTA, available in standard fabs, improves DC superconducting properties of PEALD TiN, mainly at 800–900 °C, where it is compatible with front-end but not back-end processing.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(b), 1(c); §1 p. 3
- **Would settle it:** resonator internal quality factors and kinetic inductance for as-deposited and RTA-treated films, plus the effect of the RTA on the other layers of a device stack.

### F-03: The method addresses oxygen-related chemical disorder, unlike strain engineering

**Claim (verbatim).** "In contrast to approaches based on epitaxial strain engineering, the present method addresses the oxygen-related chemical disorder characteristic of ALD-grown TiN using a short and CMOS compatible post-deposition treatment." (§1, p. 3)

**Internal evidence.** The measured O/Ti falls by half (D-02), so the treatment does reduce measured oxygen. That the Tc gain comes from addressing oxygen, rather than from structural or strain changes, is not isolated (E-01); the lattice parameter also changes by ≈0.9%, which in epitaxial TiN is the kind of strain that changes Tc [C-008].

**Literature.** Strain-tuned Tc in epitaxial TiN [C-008].

**Alternatives.** Strain relaxation as part of the effect.

**Standard practice.** As E-01.

**Strongest reading.** The treatment reduces measured oxygen and also changes lattice spacing; its contrast with strain engineering is one of process, not demonstrated mechanism.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** E-01
- **Basis:** paper: Figs. 2(b), 3(e); §4 p. 9
- **Would settle it:** as E-01.

### F-04: Xue et al.: oxygen in epitaxial ALD TiN gives Tc 2.53 K

**Check.** The abstract of [21] reports epitaxial PEALD TiN on α-Al2O3(0001) at 270 °C with Tc 2.53 K, and says XPS-detected oxygen incorporation "likely contributes to the higher resistivity and reduced Tc" [C-007]. The paper's "results in" is slightly firmer than the source's "likely contributes".

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### F-05: Zhang et al.: strain raises Tc in epitaxial TiN to a record 5.7 K

**Check.** The abstract of [14] reports Tc raised from 5.3 to 5.7 K by lattice strain, "a record value in the peer-reviewed literature" [C-008].

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

## Group F summary

- Verdicts: 3 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
