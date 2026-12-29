# Group C: Atomistic simulations

### C-01: Minimum at zero twist

**Claim (verbatim).** "The total potential energy, comprising the internal energies of the graphene substrate and of the Pb island and their mutual interaction, exhibits a well-defined global minimum at 0◦" (Sec. II.B, Fig. 3(b))

**Internal evidence.** The deposited table for System 1 rises monotonically within errors from 0 to 0.580 eV (standard errors ≈ 0.005 eV); Systems 2 and 3 give 1.02 and 1.55 eV (C-002).

**Literature.** No outside source is needed.

**Alternatives.** An annealing artefact is unlikely across three sizes. The C–Pb interaction is Lennard-Jones only (P-14); no DFT or second potential tests it, so absolute depths are model values.

**Standard practice.** P-13 is met; P-14 is not, and is a caveat on magnitudes, not on the sign.

**Strongest reading.** The claim as written, for this force field.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3b, Fig. S9; C-002
- **Summary:** Deposited corrected totals rise from 0 to 0.58 eV at 30° with per-point errors near 5 meV; larger systems agree.

### C-02: Interface gain against elastic cost

**Claim (verbatim).** "The aligning energy grows in proportion to the contact area, the interfacial gain is twice the elastic cost paid by the sheet" (Abstract)

**Internal evidence.** 1.05/155.8, 1.76/263.9 and 2.58/395.9 give 6.74, 6.67 and 6.52 meV/nm²; the log–log slope is about 0.97. The top-layer to interface ratio at 30° is 0.50 (System 1, Fig. 3b), 0.48 and 0.49 (Systems 2, 3), consistent with linear response. The claim bundles two results that both hold.

**Literature.** No outside source is needed.

**Alternatives.** Edge-localised energy would scale as A^0.5 (perimeter up 1.33, 1.65); excluded.

**Standard practice.** Three sizes over a factor 2.5 in area is a short lever arm but enough to separate exponents 0.5 and 1.

**Strongest reading.** The claim as written, in these simulations.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. II.B, SI S10; C-002
- **Summary:** Areas and wells give 6.5–6.7 meV/nm²; top-layer cost is 0.43–0.49 (System 1 about 0.5) of the interface variation.

### C-03: Selection traced to out-of-plane corrugation

**Claim (verbatim).** "Molecular dynamics simulations trace this selection to picometer-scale out-of-plane moiré corrugations of the graphene." (Abstract)

**Internal evidence.** Restraint at k = 100 N/m cuts the 30° total from 0.58 to 0.14 eV (System 1) and 1.55 to 0.33 eV (System 3), and the interface variation from 1.05 to 0.05 eV and 2.57 to 0.15 eV (C-002). The remainder is not resolved: it does not have the component pattern expected of weakened flexure (C-04).

**Literature.** Ref. [15] finds out-of-plane corrugation together with substrate compliance removes misalignment for graphene on h-BN [C-005].

**Alternatives.** Pb relaxation accounts for about 0.14 eV of the restrained System 3 residual (S10 reports up to 0.25 eV free) and favours the same orientation; it is small beside the flexural terms. A run with carbon z frozen would separate the channels.

**Standard practice.** P-4: the restraint is the control; it is incomplete (see C-04). P-14: one force field.

**Strongest reading.** In this model, flexure supplies most of the angular selection.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3, SI S16; C-002
- **Summary:** Restraining carbon in z removes about 75–80% of the aligning energy and about 95% of the interface variation; the origin of the remainder is not resolved.

### C-04: Flattening under restraint

**Claim (verbatim).** "Suppressing this flexure flattens the rotational energy landscape, even though in-plane relaxation remains free." (Abstract)

**Internal evidence.** The restrained totals rise from 0° to 30° by 0.14 eV (System 1) and 0.33 eV (System 3), with minima at 0° (C-002). The bound of about 0.15 eV in Sec. II.B and the Fig. 3 caption holds for System 1 only. System 3 rises at each of four angles; System 1 is not monotonic and scatters by about 0.05 eV, well above its quoted 5 meV errors. In System 1 the uncorrected potential energy is flat (−0.001 eV at 30°) and the 0.14 eV comes from the kinetic-energy correction. In System 3 the uncorrected components are interface 0.15, Pb island 0.14, graphene 0.11 eV.

**Literature.** No outside source is needed.

**Alternatives.** The authors can reply that Eq. 1 vanishes for a rigid substrate and that k = 100 N/m is finite. The plate model does predict a survival fraction near 0.21, but its remnant would have interface = 2 × total and graphene = −total; the runs do not show that (C-002). So the residual may be incomplete suppression, island relaxation or run-to-run scatter; these runs do not decide.

**Standard practice.** A control meant to remove a channel should remove it, or the residual should be quantified against the plate model.

**Strongest reading.** Restraint at 100 N/m reduces the aligning energy about four to five times; zero twist is still preferred.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3e, Fig. S10; C-002
- **Would settle it:** Repeat with carbon z frozen (or k of order 10⁴ N/m, adjusting the time step) for Systems 1 and 3.
- **Summary:** Restrained totals still differ between 0° and 30° by 0.14 and 0.33 eV, about a quarter and a fifth of the free values; a narrower claim of strong reduction holds.

### C-05: Flexure erases selection

**Claim (verbatim).** "Suppressing this flexural channel erases angular selection entirely." (Sec. III)

**Internal evidence.** Headline is set to no: the abstract form is C-04; this is the stronger wording of the conclusions. System 3 at k = 100 N/m rises to 0.33 eV with its minimum at 0° (Fig. S10), and System 1 to 0.14 eV (Fig. 3e). The SI caption says the dependence "nearly vanishes".

**Literature.** No outside source is needed.

**Alternatives.** Best reply: the sentence concerns complete suppression, where Eq. 1 gives zero (Sec. II.D). But no run reaches that limit, and part of the System 3 residual is Pb island energy (0.14 eV; S10 says the island term favours the aligned orientation), which stiffening the sheet need not remove.

**Standard practice.** P-7: the conclusion outruns the result.

**Strongest reading.** Strong restraint removes most of the angular selection.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. S10, Fig. 3e; C-002
- **Would settle it:** The fully frozen control of C-04.
- **Summary:** The only suppression tested, k = 100 N/m, keeps a 0° preference of 0.14 to 0.33 eV, so "entirely" is not what the runs show.

### C-06: Twisted substrates

**Claim (verbatim).** "The mechanism is also robust to the stacking variations present in multilayer graphene." (Sec. II.B; SI S11)

**Internal evidence.** Fig. S11a shows aligned islands over several moiré periods; the table lists domains with 1–17 nm periods. One simulation at about 10° twist keeps the minimum; its larger 30° depth rests on one point, as stated.

**Literature.** No outside source is needed.

**Alternatives.** None that would reverse the statement.

**Standard practice.** One simulated twist angle is limited but the measurements span several.

**Strongest reading.** The claim as written, for the cases tested.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. S11; C-002
- **Summary:** Five measured twisted domains and one twisted simulation keep the 0° minimum.

## Group C summary

- Verdicts: 4 Supported, 1 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
