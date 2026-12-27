# Group B: Gap tracking and comparison with DC transport

### B-01: The RF readout tracks the opening of the gap

**Claim (verbatim).** "The microwave readout reliably tracks the opening of a displacement field-induced band gap in the device." (Abstract; Sec. III)

**Internal evidence.** Fig. 3a (R4P) and Fig. 3c,e (|S11| and phase at fRO) show the same line along n = 0 whose contrast grows with |D|. In the linecuts (3b,d,f), D = 0 gives a small bump and D = 4.5e8 V/m gives a large peak in R4P and |S11| and a dip to -25° in phase (read ± 2°). Fig. 4a and S6a show a lowered extracted capacitance only for D ≳ 3e8 V/m or D ≲ -3e8 V/m; colour-bar readings along n ≈ 0 are 10.5 fF for |D| ≤ 2e8 and 5.0-5.8 fF at D = +5e8 to +8.4e8 (± 0.3 fF). The same map therefore shows the opening with D. The simultaneous DC resistance gives an independent check of where the gap is.

**Literature.** The same gap-dependent capacitance change was measured with a gate-coupled microwave cavity on BLG in [56] (C-002) and with source-contact reflectometry in [57] (C-005: "The DC and RF gate maps share the same gate-dependent features"). The behaviour is established.

**Alternatives.** A resistive cutoff rather than a thermodynamic gap could also produce a drop in the response where R4P is high (see B-10); it would also be located on the n = 0 line and would also grow with |D|, so it does not weaken the narrow statement here, only its interpretation in B-10.

**Standard practice.** A map against n and D with a simultaneous DC reference (P-6) is what is normally shown. Only one device (P-19).

**Strongest reading.** In this device the RF magnitude, phase and extracted capacitance change along the charge-neutrality line where the DC resistance rises, with a contrast that grows with |D|.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3a,c,e; Fig. 4a; C-002; C-005
- **Summary:** The RF maps follow the n = 0 gap line and its growth with |D|, as in earlier work on BLG.

### B-02: Resonance shift δf0 ≈ 1 MHz

**Check.** In the cropped Fig. 2c the steep rising edge of the phase curve of the insulating trace lies 1.0 ± 0.3 MHz above that of the metallic trace (about 5 px at 4.8 px/MHz); the |S11| minima differ by less than the line width. This agrees with the quoted value.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** About 1 MHz is what Fig. 2b,c shows.

### B-03: Frequency increase implies lower capacitance

**Check.** Eq. 2 gives f0 ∝ (Cc + CΣ)^(-1/2), so an increase of f0 means a smaller CΣ at fixed L. The sign follows. Fig. 2b,c shows the increase.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** A higher resonance frequency at fixed inductance means a lower capacitance; Fig. 2 shows the higher frequency.

### B-04: Larger magnitude and lower phase in the gap

**Check.** Fig. 3c-f: |S11| rises from about 4.5e-2 to 7e-2 and the phase falls from about +30° to -25° (± 3°) at n = 0 for D = 4.5e8 V/m. Both are as described. In the lossless picture the sign is that of an upward resonance shift when fRO sits just above the resonance.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The magnitude and phase changes are as stated in Fig. 3c-f.

### B-05: Gap of 15 meV from the DC region R4P > 500 kΩ

**Check.** In Fig. 3i the region above 500 kΩ is a thin sliver about ± 7 ± 3 mV tall in Vbias and about 1.3e15 m^-2 wide in n (read from the crop). A full height of order 15 mV is consistent with it. The number depends on the resistance threshold (500 kΩ), on the way the bias drop is shared between the two contacts, and on the convention (compare C-003: "Egeff = e (Vsd,th + |Vsd,th|)/2", a threshold definition); none is stated. At a lower threshold the same map would give a larger gap, and the text itself says the resistance rise "resembl[es] a diamond shape with blurred edges" over the larger region.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Would settle it:** The threshold and bias convention, and the gap from several thresholds or from the temperature dependence of the maximum resistance.
- **Summary:** About 15 meV matches the sliver in Fig. 3i, but the threshold and convention that define it are not given.

### B-06: Egap ≈ 70 meV at D = -7e8 V/m

**Check.** The value is a theoretical estimate "following" refs. [2, 13]. C-003 reports transport gaps up to 120 meV in graphite-gated BLG "in good agreement with theory", so tens of meV at 0.7 V/nm is plausible. The screening and band parameters used are not given, so I cannot reproduce 70 meV; it carries an unstated model uncertainty. The cyan outline's top and bottom vertices are at |Vbias| ≈ 70 ± 2 mV (Phase 7 re-read), consistent with Egap = 70 meV; how the bias drop is shared between the contacts is not stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** An order-of-magnitude-correct theory value for the field, with its parameters not given.

### B-07: The reduced DC gap is attributed to disorder

**Claim (verbatim).** "We attribute the apparent reduction of the band gap to the effect of a disorder potential present in the measured heterostructure." (Sec. IV, p. 4)

**Internal evidence.** The DC gap from the high-resistance region (15 meV, B-05) is about a fifth of the theoretical 70 meV (B-06). The text cites [68] and [13]. No data in the paper separate disorder from other causes: no temperature dependence or activation fit, no mobility or charge-inhomogeneity estimate, no edge-free (Corbino) geometry, no comparison with another device.

**Literature.** [68] (C-004) computes that charge impurities can suppress the apparent transport gap by percolation: "The huge suppression of ∆cr compared with ∆ provides a possible explanation for the large difference between the theoretical band gap ∆ and the experimentally extracted transport gap." That makes it a plausible mechanism, not a diagnosis of this device. [13] (C-003) shows that a graphite-gated BLG device can have "as good as no subgap states" with gaps up to 120 meV, so a graphite back gate does not by itself imply high disorder; this device differs by the WSe2 layer, the etched Hall bar and the Al2O3/Au top gate.

**Alternatives.** Conduction along the etched edges (the paper's own Intro refers to edge states [47-50]; the abstract of [47] (C-011) reports that Hall-bar resistance of gapped graphene saturates at a few resistance quanta because of edge conduction, unlike edge-free Corbino devices; the present peak of 0.65-1 MΩ is higher than that, so edge conduction would have to be weaker here, but nothing in the paper tests it); a parallel channel through the WSe2 at large D; bias heating at the larger bias; leakage through the 1 MΩ gate resistors or contacts. Nothing in the paper excludes them.

**Standard practice.** The gap is usually accompanied by thermally activated transport, which separates bulk subgap states from edge channels (P-25).

**Strongest reading.** The DC gap in this device is far below the expected one for a reason that is not identified; disorder-driven percolation is one candidate.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** none
- **Basis:** paper: Sec. IV, no test; C-003; C-004
- **Would settle it:** The temperature dependence of the peak resistance and of the bias-diamond width, or the same measurement in an edge-free (Corbino) geometry.
- **Summary:** Disorder is a plausible cause cited from theory, but no measurement in the paper tests it against edge or parallel conduction.

### B-08: The RF diamond "aligns well" with the expected diamond

**Claim (verbatim).** "The reflected phase recorded at finite displacement captured a phase decrease in a sharp, diamond-shaped region which aligns well with the theoretically expected diamond size." (Fig. 3 caption, j)

**Internal evidence.** Fig. 3j shows a region of lowered phase (down to about -115°) around n = 0 with a cyan outline drawn on top. Re-read in Phase 7 from the 300-dpi crop: the outline is a skewed diamond with left and right vertices at n ≈ -0.073e16 and +0.061e16 m^-2 (zero bias) and top and bottom vertices at Vbias ≈ +70 and -69 mV (± 2 mV), that is drawn for the stated 70 meV. In the zero-bias row the phase falls gradually from -85° at n = -0.18e16 to -114° near n = -0.02e16 and rises sharply at the right edge; its half-depth points (about -100°) lie at n ≈ -0.082e16 and +0.066e16 (± 0.01e16), within about 0.01e16 of the outline's vertices. The agreement is therefore real at zero bias. What is missing is an edge extraction by a stated rule from both maps, with an uncertainty, and the same for the DC map (Fig. 3i), where the paper itself describes "a diamond shape with blurred edges" at 100-400 kΩ. Fig. S4 (D = -3 to -7e8 V/m) is compared only by the overlay.

**Literature.** The expectation is the theory of B-06 (C-003, C-009); its parameters are not given.

**Alternatives.** That the RF diamond has the size of a 70 meV gap does not show that it is a gap: the dark region is also the region where the DC resistance exceeds about 100 kΩ, above the lumped charging scale R* ≈ 21.5 kΩ at 686 MHz (B-09). That concerns the interpretation (B-10), not the alignment itself.

**Standard practice.** Quantify the edges (half-maximum contour) and give the gap with an uncertainty (P-3, P-21).

**Strongest reading.** In Fig. 3j the half-depth edges of the RF phase diamond match the outline drawn for 70 meV to about 0.01e16 m^-2 at zero bias.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3i,j, Fig. S4
- **Would settle it:** Extracting the diamond edges from the phase map and the DC map by the same contour rule and comparing them with theory. (Verdict re-judged in Phase 7: the review's earlier reading of the outline as reaching only ±57 mV was wrong; see 07_verification.md.)
- **Summary:** The half-depth edges of the RF phase diamond match the 70 meV outline at zero bias; the edges are not extracted by a stated rule.

### B-09: RF is uniform because it averages over the whole flake

**Claim (verbatim).** "The response in the insulating state is more uniform because the RF readout averages the quantum capacitance across the entire gated flake, and it is not selective to conducting channels." (Sec. IV, p. 4)

**Internal evidence.** The statement is a reason given in words; no data show the averaging. At 685.7 MHz (ω = 4.31e9 s^-1) a gate capacitance CT0 = 10.81 fF has admittance ωC = 4.66e-5 S, so the charging time constant of the gated BLG through a resistance R reaches ωRC = 1 at R* = 1/(ωC) ≈ 21.5 kΩ (calculation). In the metallic state R4P ≈ 2.7 kΩ gives ωRC ≈ 0.13; in the diamond of Fig. 3i the DC resistance is 100-400 kΩ (ωRC ≈ 5-20), and 650 kΩ at the Fig. 2 insulating set-point (ωRC ≈ 30). For ωRC ≫ 1 the BLG cannot exchange charge with the grounded contacts in a period; the gate then sees its capacitance in series with the layers floating over the back gate, which is the penetration capacitance Cpen of Fig. 4d. A resistive region therefore also lowers the capacitance. The signal is thus selective to regions that are electrically connected to the contacts at 686 MHz, which depends on the lateral resistance, not only on compressibility. R* is a lumped, single-pole estimate. For a gated strip charged along its length the roll-off is gradual (Phase 7 calculation of a uniform RC line contacted at both ends: 83%, 59%, 34% and 26% of the capacitance remain at ωRC = 5, 10, 20 and 30; contacted at one end: 34%, 22%, 16% and 13%), and which resistance enters (R4P is a four-terminal value across the Hall bar) and the contact geometry are not given. The paper's own maps support a gradual roll-off: outside the diamond (n ≈ +0.1e16 m^-2) R4P reads about 20-30 kΩ from the colour bar (± 10 kΩ) while the phase stays at the D = 0 baseline of about -70° (Fig. 3h,j), so the response is not cut at 21.5 kΩ. At 100-650 kΩ lateral resistance can still lower the response by an amount of the order of the observed drop (6 of 10.8 fF, 55%).

**Literature.** C-006 (Young et al.) notes, for monolayer graphene in a low-frequency two-terminal bridge measurement, that a spurious contribution from the device and contact resistance adds in parallel: "capacitance and conductance resemble each other closely due to the fact that both contain a spurious contribution adding 'in parallel'" (Fig. 2 caption). They confirm the capacitive nature of the signal in a magnetic field. The present paper makes no such check. That source shows contamination at low frequency; it gives no high-frequency crossover. C-001 states that capacitance probes all states equally in the sense of compressibility, but for a device fully connected to the contacts.

**Alternatives.** (i) Dispersion from the lateral RC; (ii) saturation of the resonator response once the shift exceeds the line width (uniform colour in Fig. 3j may reflect saturation of ∠S11); (iii) a real averaging effect. The paper tests none.

**Standard practice.** The frequency of the readout should be below the inverse charging time over the gated area, or the frequency dependence should be shown (P-24).

**Strongest reading.** Within the diamond the RF phase is smoother than the DC resistance; the reason is not established, and a resistive cutoff is a competing explanation.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** none
- **Basis:** paper: Sec. IV, Figs. 3i,j, 4d; C-006
- **Would settle it:** The response at a second readout frequency (or the capacitance at 100 kHz in a bridge) at the same set-points, and a check in a magnetic field as in C-006.
- **Summary:** The averaging argument is asserted; at 686 MHz the stated resistances exceed 1/(ωC) ≈ 21.5 kΩ, so the signal also depends on lateral resistance.

### B-10: The RF signal is less affected by percolating channels than DC

**Claim (verbatim).** "Compared to simultaneous DC transport measurements, the RF signal proves to be less affected by the percolating transport channels caused by sample disorder." (Abstract; Sec. IV; Conclusion)

**Internal evidence.** The evidence is Fig. 3g-j and S4: at D = -7e8 V/m the DC region above 500 kΩ is small (about 15 meV, B-05), whereas the phase map shows a region of the size of the 70 meV outline (B-08). So in this device the RF contrast extends over a larger bias window than the DC peak resistance. The text also describes the DC map as a diamond with blurred edges, so the diamond is visible in DC at a lower threshold; the difference between the two maps is partly a difference of threshold. No gap is extracted from the RF data alone. The 70 meV outline is itself from an unparametrised model (B-06).

**Literature.** C-004 and C-003 (disorder and subgap states). C-001: capacitance can be used where transport is dominated by few states.

**Alternatives.** (1) The RC roll-off of B-09: the RF response is lowered where R is of the order of or above R* = 21.5 kΩ (lumped estimate; gradual in a distributed flake, B-09), far below the 500 kΩ threshold. A smaller RF-vs-DC gap difference is expected from a roll-off alone. (2) Edge conduction in the DC (B-07), which a capacitance readout would also not see. (3) Phase saturation. The attribution of the effect to disorder-induced percolation is therefore untested.

**Standard practice.** An RF-versus-DC comparison would use the same contour rule on both, show the frequency dependence and a second device or temperature (P-12, P-24, P-25).

**Strongest reading.** In this one device, the RF phase maps a region of lowered capacitance whose extent matches a gap of the order of tens of meV, whereas the DC resistance above 500 kΩ covers a smaller region; the cause of the difference is not established.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** none
- **Basis:** paper: Fig. 3g-j, Fig. S4; C-004; C-006
- **Would settle it:** Frequency dependence of the diamond, or the same maps in a Corbino geometry or at higher temperature, with edge contours extracted by one rule.
- **Summary:** The RF diamond is larger than the DC high-resistance region, but a resistive cutoff, edge conduction or threshold choice could produce this and none is excluded.

### B-11: Complementary information

**Check.** Fig. 3g-j show different contrast in the two readouts in the same sweep (R shows a resistive sliver, the phase shows a broader region), and C-001 states the general point that capacitance probes all states while transport samples a few. "Complementary" holds as a statement about the two signals having different content, even if the interpretation in B-10 is open.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The two readouts carry different information in the same data.

## Group B summary

- Verdicts: 7 Supported, 2 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate (B-01, B-02, B-03, B-04, B-06, B-08, B-11 Supported; B-05, B-10 Partially Supported; B-07, B-09 Unsupported)
- Claims that other groups depend on: B-05 to B-09 feed B-10
- Registry changes made in this phase: none
