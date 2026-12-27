# Group B: Surface oxide

### B-01: oxide share at the surface

**Check.** Fig. 5a shows 70% oxide and 29% metal at 0 s. The oxide maximum in Fig. 5b reads 781.1 ± 0.2 eV, not 780 eV, and the metal component 778.4 ± 0.2 eV; neither affects the 70:30 split.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The figure shows the stated 70:30 split.

### B-02: oxidation confined to the surface

**Claim (verbatim).** "X-ray photoelectron spectroscopy shows oxidation confined to the top surface" (Abstract)

**Internal evidence.** In Fig. 5a the oxide falls from 70% at 0 s to zero at 45 s (about 2.5 nm) and stays at zero to 630 s, through Ir and into the bottom Co. The profile stops before Si, so the Si/Co interface was not tested. Only the 10 nm stack was measured.

**Literature.** Not needed.

**Alternatives.** Oxide at the Si/Co interface; deeper oxidation in the thinner stacks.

**Standard practice.** P-17: one sample stands for four.

**Strongest reading.** In the 10 nm stack, oxide is found only within the first 2.5 nm, with nothing detected down into the bottom Co layer.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 5a, p. 6
- **Would settle it:** A profile continued into the Si, on the 4 nm stack.
- **Summary:** True for the 10 nm stack down into the bottom Co; the Si/Co interface and the other stacks were not profiled.

### B-03: oxide and consumed Co thickness

**Claim (verbatim).** "about 1.1 nm of Co forms a CoO-rich layer about 2 nm thick" (Abstract)

**Internal evidence.** The estimate reproduces. With λ = 1.2 nm, normal emission and a Co density ratio of 1.76 between metal and oxide, d = λ ln(1 + 1.76 × 70/30) = 1.2 nm × ln(5.11) = 1.96 nm; divided by 1.76 this is 1.11 nm of Co. The inputs are not all written out: without the density ratio the result is 1.44 nm, and with λ = 1.5 nm it is 2.45 nm. The etch profile (oxide gone within one 2.5 nm step) agrees.

**Literature.** The overlayer method is standard, assumes a uniform overlayer, and holds up to about three mean free paths [C-002]. Two nanometres is inside that range.

**Alternatives.** A carbon or hydroxide overlayer, or a rough oxide, would shift the value by some tenths of a nanometre.

**Standard practice.** P-28 is met apart from the unstated take-off angle and the missing uncertainty. A range of about 1.4-2.5 nm of oxide (0.8-1.4 nm of Co) covers the inputs above.

**Strongest reading.** The claim as written, for the 10 nm stack, with "about" meaning roughly 25%. Whether it carries over to the other stacks is judged in B-05.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. 3.1.3, p. 4; Fig. 5; C-002
- **Summary:** The overlayer estimate reproduces for the 10 nm stack (1.96 nm of oxide, 1.11 nm of Co) and agrees with the etch profile.

### B-04: chemical identity of the oxide

**Claim (verbatim).** "the depth profile and the Co 2p spectrum show a Co2+ -rich surface layer, consistent with CoO [48], above metallic Co" (Sec. 3.1.3, p. 4)

**Internal evidence.** Fig. 5b shows a strong satellite near 786.5 eV beside the main line, as expected for Co²⁺, and a metal line below it.

**Literature.** The cited spectra collection [48] was not opened here (C-012, unverified).

**Alternatives.** Co(OH)₂ also contains Co²⁺ and forms in humid air. No O 1s spectrum is shown to tell them apart. The wording "consistent with" allows for this.

**Standard practice.** P-9.

**Strongest reading.** The claim as written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5b, p. 6
- **Summary:** The satellites show Co²⁺, which is consistent with CoO; a hydroxide share is not excluded, and the claim does not say it is.

### B-05: same oxide on every stack

**Claim (verbatim).** "we assume that they carry a similar oxide, and we test this assumption against the magnetization in Sec. 3.2.1" (Sec. 3.1.3, p. 4)

**Internal evidence.** The assumption is reasonable. The test is not one. Magnetization gives only the total missing moment, which cannot be divided between oxide and interfaces. The fitted equation (Eq. 2) contains no oxide term. If the total is used as the test, it fails: from Table 1, with M_0 = 1422 emu/cc, the stacks lack 2.4, 3.1, 3.9 and 2.4 nm (C-05), not a constant amount.

**Literature.** Not needed.

**Alternatives.** Oxide thickness may vary with roughness or grain structure of each stack.

**Standard practice.** P-17, P-27.

**Strongest reading.** Similar oxides are plausible because all stacks were handled alike.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eq. 2, p. 7; Table 1, p. 11
- **Would settle it:** The surface Co 2p spectrum of the 2, 4 and 6 nm stacks.
- **Summary:** The magnetization gives only a total loss, the fit has no oxide term, and the total is not constant, so the assumption is not tested.

## Group B summary

- Verdicts: 3 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-03, B-04, B-05
- Registry changes made in this phase: none
