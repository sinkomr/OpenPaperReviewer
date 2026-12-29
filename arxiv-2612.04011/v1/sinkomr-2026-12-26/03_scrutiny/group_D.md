# Group D: THz against infrared pumping

### D-01: Gradient ratio THz/IR

**Claim (verbatim).** "Estimations based on Eqs. 3 and 4 yield a ratio of ∂T /∂xi (this work) to ∂T /∂xi (Ref. [32]) of approximately 0.05" (p.4)

**Checks.** The main text gives no inputs. [C-001] describes a 50 nm film with a thickness gradient of about 10% per mm excited at 800 nm, against about 2% per mm here (Fig. 1b), so a smaller gradient here is expected in direction. Checklist: P-4.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p.4; C-001
- **Would settle it:** Supplementary Note 3.
- **Summary:** The calculation is only in an absent note.

### D-02: THz beats IR tenfold

**Claim (verbatim).** "The efficiency of the SHG under THz excitation is shown to exceed that of IR pumping by more than an order of magnitude." (Conclusion, p.6)

**Checks.** The body says it evaluates 'the difference in excitation efficiency in THz and IR ranges' by comparing temperature gradients, finds THz about 0.05 times [32], and discusses causes of 'such a large difference'. The conclusion says the reverse. A reading as yield per unit gradient (1/0.05 = 20) would need the two emitted signals compared, which the main text never does; under that reading the verdict would be Unsupported, with the same severity. [C-001] is an IR emission experiment (rectification) on a different film and reports no second harmonic. Supplementary Notes 3 and 5 are absent; a different efficiency definition there could exist, which is why confidence is Medium, but the main text gives no basis for the statement. Checklist: P-9, P-11.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: p.4 (ratio 0.05) against p.6; C-001
- **Would settle it:** A measurement of both pumps on one film at stated absorbed energy, or a corrected conclusion.
- **Summary:** The only comparison in the body gives the THz gradient at about one twentieth of the IR value.

### D-03: Carrier constancy under THz

**Claim (verbatim).** "In contrast, for THz pumping, the number of carriers remains constant, and the energy is transferred directly to the kinetic energy of the existing electron gas." (p.4)

**Checks.** A 0.7 THz photon (2.9 meV) cannot drive interband transitions across a Pauli-blocked cone with a Fermi level near 120 meV. Strong fields and hot carriers can still change the mobile-carrier population. [46-48] were not opened. Checklist: P-6.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: p.4
- **Would settle it:** THz-pump probe of the Drude weight.
- **Summary:** Intraband absorption dominates at 2.9 meV photon energy, but constancy is not measured.

## Group D summary

- Verdicts: 0 Supported, 1 Partially Supported, 0 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
