# Phase 3: Group C, Controls and alternative explanations

### C-01: Annealed pristine flakes

**Claim (verbatim).** "none exhibited resistances below 150 kΩ, thereby excluding processing-induced changes in the electrical properties" (p. 11)

No figure, number of flakes, thickness list, contact geometry or temperature of measurement is given. The control concerns CGT alone on its substrate. It does not bear on reactions that need a WTe2 or metal contact.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 11
- **Would settle it:** Tabulate the flakes; add an annealed and unannealed CGT/WTe2 pair.
- **Summary:** Shows CGT alone does not become conducting; no data, count or method are given, and no interface was annealed.

### C-02: Stray fields too weak

**Claim (verbatim).** "Moreover, the stray fields are too weak to cause the observed AHE-like switching" (p. 11)

In Fig. S12 the switching amplitude of about 0.3 ohm on a slope of about 0.25-0.36 ohm/mT corresponds to roughly 1 mT (order of magnitude), compared with at least 50 mT needed. A separate flake and geometry were used, but the margin is large.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: SI pp. 15-17
- **Summary:** Required fields of 0.05-4 T far exceed the millitesla-scale signal of a CGT flake.

### C-03: Coercivity unchanged by annealing

**Claim (verbatim).** "remains unchanged after annealing" (p. 11)

One flake, annealed to 280, 330 and 400 C. Peak heights vary by about ±25% with no trend in width.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. S12b
- **Summary:** Switching near ±20 mT in all four curves of one flake.

### C-04: Controls rule out artefacts

**Claim (verbatim).** "control experiments rule out processing- or stray-field-induced artifacts" (Abstract)

**Internal evidence.** Stray field: supported (C-02). Processing: only CGT without WTe2 was annealed (C-01, C-03).

**Literature.** Two studies of CGT/WTe2 with no post-transfer anneal described report that the proximity signals vanish at the CGT Curie temperature: monolayer WTe2, about 61 K [C-001]; few-layer WTe2, about 60 K [C-002, preprint]. Annealing CGT against a W layer at 400 C raises TC above 150 K, attributed by those authors to interfacial W-Te bonding [C-008].

**Alternatives.** An anneal-activated interfacial reaction or phase (280-320 C here) is not excluded. It is a hypothesis; the EDS maps limit its thickness but do not rule it out.

**Strongest reading.** Stray fields and annealing of isolated CGT do not produce the signals.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 11; SI pp. 15-17; C-001; C-002; C-008
- **Would settle it:** The same stack measured before and after the 280 C anneal, or an unannealed device.
- **Summary:** Stray fields are excluded; processing is excluded only for CGT alone, not for the annealed CGT/WTe2 interface.

### C-05: Not WTe2 magnetism alone

**Claim (verbatim).** "provide strong evidence against a scenario in which the enhanced TC originates solely from proximity-induced magnetism" (p. 12)

Induced magnetization in WTe2 follows the CGT that induces it. An AHE persisting to 90-155 K therefore needs an enhanced ordering in CGT or in an interfacial phase.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 12
- **Summary:** A proximitized semimetal moment cannot by itself order above the ordering temperature of its source.

### C-06: Against alloying and bulk change

**Claim (verbatim).** "arguing against chemical alloying or changes in bulk CGT, respectively" (p. 12)

The microscopy limits intermixing at the scale of its resolution (about a nanometre; not stated). The annealing control involved no WTe2, so it says nothing about a reaction at the interface. Zhu et al. [C-008] raise TC by annealing with W while reporting little W diffusion, assigning it to W-Te bonding at the interface, a case that 'no detectable intermixing' does not exclude.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. S8; SI p. 16; C-008
- **Would settle it:** Core-level EELS or XPS depth profiling of the Cr valence at the annealed interface.
- **Summary:** Bulk CGT change is disfavoured; atomic-scale interfacial bonding or alloying is not.

### C-07: PMA retained

**Claim (verbatim).** "the coercive field increases dramatically while PMA is retained" (p. 4)

Remanent, hysteretic AHE in Bz shows a perpendicular easy-axis component. No in-plane or angle-dependent sweep was made, so the anisotropy is not quantified.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3
- **Summary:** Out-of-plane hysteresis with zero-field remanence indicates a perpendicular component.

### C-08: Doping alone incompatible with PMA

**Claim (verbatim).** "a doping-only mechanism, analogous to ionic gating, would soften the perpendicular anisotropy or reorient it in-plane22 (as confirmed by our first-principles calculations; see below), and is thus incompatible with the robust PMA observed in our devices." (p. 12)

**Internal evidence.** Table S1 gives 2.1e13 electrons/cm^2. In Fig. 5c pristine CGT at magnitude 2e13 has MAE about +60 µeV (perpendicular); it changes sign near 3.5e13. Softening occurs (about 131 to 60 µeV), reorientation does not. The first half of the sentence is therefore right; the inference of incompatibility with PMA is what fails.

**Literature.** [C-003] finds reorientation under electron densities near 1e14 cm^-2 and above; its DFT MAE changes sign above 3e14 cm^-2, an order of magnitude more than here.

**Sign.** Fig. S16 states that negative density is hole doping and p. 16 says the Fig. 5c trend is 'with hole doping', while p. 14 calls the same trend electron doping and the interface donates electrons. If the Fig. 5c sign is holes, it does not describe this interface at all.

**Authors' reply.** 'Robust' PMA with enhanced Hc is hard to get from an anisotropy that doping halves, and the model gives doping alone a much smaller TC rise (Fig. 5a). The second point supports 'more than doping' through TC, not through loss of PMA; the first is a judgement, hence Medium confidence.

**Strongest reading.** Doping by itself would reduce the anisotropy; it does not make perpendicular anisotropy impossible at this density.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5c; Table S1; C-003
- **Would settle it:** State the carrier sign and show MAE of pristine CGT at +2.1e13 electrons/cm^2.
- **Summary:** Doping softens but does not remove PMA: at 2e13 cm^-2 the paper's pristine MAE stays positive, and the cited DFT changes sign above 3e14 cm^-2.

## Group C summary

- Verdicts: 4 Supported, 3 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-08
- Registry changes made in this phase: none
