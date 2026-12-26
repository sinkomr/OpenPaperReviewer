# Phase 3: Group C, Electronic structure and orbital order

### C-01: Cmcm Neel degeneracy

**Claim (verbatim).** "In the high-symmetry Cmcm Néel state [Fig. 4(a)], the up- and down-spin bands remain degenerate throughout the Brillouin zone" (Sec. IV B, p. 4)

**Internal evidence.** No splitting is visible.

**Literature.** Expected when a symmetry operation combined with spin flip maps k to k [C-018].

**Alternatives.** None.

**Standard practice.** Routine.

**Strongest reading.** As stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4(a)
- **Summary:** Fig. 4(a) shows degenerate bands.

### C-02: Splitting in Pnma Neel state

**Claim (verbatim).** "a pronounced momentum-dependent splitting between the up- and down-spin bands appears, particularly along the R–Γ direction" (Sec. IV B, p. 5)

**Internal evidence.** Red and blue bands separate along R-Gamma.

**Literature.** Such nonrelativistic splitting is the altermagnetic case [C-018].

**Alternatives.** Numerical noise is excluded by the size of the splitting.

**Standard practice.** Routine.

**Strongest reading.** As stated for the computed Pnma Neel state, which is not an observed magnetic ground state.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4(b); C-018
- **Summary:** Splitting along R-Gamma is visible in Fig. 4(b).

### C-03: Weak splitting in Stripe and Block-B

**Claim (verbatim).** "the P21 /c Stripe and Pc Block-B states [Figs. 4(c) and (d)] exhibit only weak spin splitting" (Sec. IV B, p. 5)

**Internal evidence.** No splitting is resolvable in (c) or (d); "weak" includes zero. No splitting energy is quoted.

**Literature.** Consistent with symmetry-enforced degeneracy [C-018].

**Alternatives.** Small splitting hidden by line width.

**Standard practice.** Quote the maximum splitting.

**Strongest reading.** No splitting is visible at the figure resolution.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(c,d)
- **Summary:** No resolvable splitting in Fig. 4(c,d).

### C-04: Symmetry does not prohibit splitting

**Claim (verbatim).** "Although symmetry does not generally prohibit spin splitting in these magnetic structures" (Sec. IV B, p. 5)

**Internal evidence.** No symmetry analysis is given.

**Literature.** Without spin-orbit coupling, a lattice translation that exchanges the spin sublattices enforces spin degeneracy at every k [C-018]. Stripe and block orders have nonzero propagation vectors, and the measured block phase of BaFe2Se3 has time reversal combined with a translation (magnetic space group Pmn21 1') [C-003].

**Alternatives.** The relaxed DFT cell could in principle break the translation.

**Standard practice.** State the spin space group of each relaxed state.

**Strongest reading.** Splitting is allowed only if the relaxed structure removes the spin-exchanging translation, which the paper does not show.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-018; C-003
- **Would settle it:** Spin-space-group analysis of the relaxed Stripe and Block-B cells.
- **Summary:** No analysis is given, and translation-type antiferromagnets like these are normally spin degenerate.

### C-05: Ferroic orbitals in Cmcm Neel

**Claim (verbatim).** "In the Cmcm Néel state [Fig. 5(a)], all Fe sites exhibit nearly identical orbital characters" (Sec. IV B, p. 5)

**Internal evidence.** All sites show the same lobes in Fig. 5(a).

**Literature.** Not applicable.

**Alternatives.** None.

**Standard practice.** Routine.

**Strongest reading.** As stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 5(a)
- **Summary:** Fig. 5(a) shows identical densities.

### C-06: Alternating tilt in Pnma Neel

**Claim (verbatim).** "resulting in an alternating orbital pattern within the ladder" (Sec. IV B, p. 5)

**Internal evidence.** The lobe tilt reverses from rung to rung in Fig. 5(b).

**Literature.** Not applicable.

**Alternatives.** None.

**Standard practice.** Routine.

**Strongest reading.** As stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 5(b)
- **Summary:** Fig. 5(b) shows the tilt alternating.

### C-07: Antiferroic order in Stripe

**Claim (verbatim).** "the occupied orbitals develop an antiferroic 3x2 − r2 /3z2 − r2 orbital arrangement, consistent with the orbital-ordering model proposed for the experimentally suggested Pmn21 structure" (Sec. IV B, p. 5)

**Internal evidence.** In Fig. 5(c) every Fe site shows the same four-lobed cross with arms along x and z; no alternation between x-elongated and z-elongated density is visible. No occupation matrix, projected DOS or isosurface level is given. Table III shows only a 0.04 A leg-bond alternation for this state.

**Literature.** Not tested elsewhere.

**Alternatives.** The 0.5 eV window may mix several states and hide an alternation; a modulation too weak to see.

**Standard practice.** Orbital occupation matrices per site (P-7).

**Strongest reading.** The Stripe density is four-lobed on all sites; the figure shows no antiferroic alternation.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5(c)
- **Would settle it:** Diagonalised e-orbital occupation matrix on each Fe site, or density of the single occupied minority e state.
- **Summary:** Fig. 5(c) shows the same cross-shaped density on every Fe site.

### C-08: Antiferroic order in Block-B

**Claim (verbatim).** "the Block-B state exhibits a different antiferroic orbital ordering" (Sec. V, p. 7)

**Internal evidence.** Sec. IV B calls it antiferroic 3x2-r2/3z2-r2. In Figs. 5(d) and 8(f) lobe shapes differ between sites (several are diagonal), but no alternation of x- and z-elongated dumbbells is visible. No occupations are reported.

**Literature.** The block phase is associated with orbital-selective physics [C-013]; no source read establishes this particular pattern.

**Alternatives.** Site-dependent hybridization inside the block rather than antiferroic occupation.

**Standard practice.** Occupation matrices (P-7).

**Strongest reading.** The Block-B density is non-uniform from site to site; its identification as antiferroic 3x2-r2/3z2-r2 order is not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 5(d), 8(f)
- **Would settle it:** Site-resolved e-orbital occupation matrices.
- **Summary:** Densities vary between sites, but the figures do not show the named antiferroic pattern and no occupations are given.

### C-09: Fe4Se cluster orbital

**Claim (verbatim).** "accompanied by strong Fe 3d–Se p hybridization, resulting in Fe4 Se cluster-like molecular orbitals" (Sec. V, p. 7)

**Internal evidence.** A ring of density sits on the Se at the centre of the same-spin four-Fe block.

**Literature.** Earlier calculations find Fe-d/Se-p states near the gap [C-001].

**Alternatives.** Se p density could appear without a coherent cluster orbital.

**Standard practice.** Projected DOS would quantify hybridization.

**Strongest reading.** Se density inside the spin block accompanies the Fe states.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5(d); C-001
- **Summary:** The density plot shows Se weight inside the ferromagnetic block.

### C-10: Staggered distortion only in Stripe and Block-B

**Claim (verbatim).** "it emerges only in the P21 /c Stripe and Pc Block-B states, where the ladders develop a staggered distortion perpendicular to the ladder direction" (Sec. IV B, p. 5)

**Internal evidence.** Table III, the only quantitative structural table, gives a leg tilt of 2.80-2.85 deg for the Neel state, as large as Stripe (2.8-3.0) and larger than Block-B (2.3-2.7). Fig. 8(f) does show a staggered displacement in Block-B. No displacement is shown for Stripe.

**Literature.** Not applicable.

**Alternatives.** The Neel tilt may be a different pattern (for example out of plane), which Table III does not resolve.

**Standard practice.** Give displacement components per site (P-11).

**Strongest reading.** Fig. 8(f) shows a staggered in-plane distortion in Pc Block-B; no evidence shows one in Stripe or singles out these two states against the tilted Neel state.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table III, Fig. 8(f)
- **Would settle it:** Table of Fe displacement vectors for all four states.
- **Summary:** A staggered distortion is shown for Block-B only; none is shown for Stripe, and Table III tilts the Neel state as much.

### C-11: Pmn21 alone does not give the Fig. 1(c) order

**Claim (verbatim).** "the orbital ordering schematically illustrated in Fig. 1(c) is not stabilized simply by adopting the proposed Pmn21 crystal structure" (Sec. IV B, p. 5)

**Internal evidence.** Under Neel order the Pmn21 start relaxes to equal leg bonds and no antiferroic pattern.

**Literature.** Block dimerization needs the spin order [C-009].

**Alternatives.** A constrained Pmn21 calculation without relaxation was not shown.

**Standard practice.** Routine.

**Strongest reading.** Relaxation under Neel order does not retain it.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Table III, Fig. 5(b); C-009
- **Summary:** Neel-order relaxation removes the dimerization.

### C-12: Magnetic order influences orbital ordering

**Claim (verbatim).** "the magnetic configuration strongly influences the stable crystal structure, orbital ordering" (Abstract)

**Internal evidence.** Densities in Fig. 5 differ clearly between Neel states (a,b) and Stripe and Block-B states (c,d). Magnetic order and relaxed structure change together.

**Literature.** Coupling of orbital and magnetic order is expected from the literature [C-013].

**Alternatives.** Structure rather than spin order could drive the change; the paper treats them as coupled.

**Standard practice.** Occupations would quantify it.

**Strongest reading.** The occupied-state density depends on magnetic order.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5; C-013
- **Summary:** Fig. 5 shows distinct densities for different magnetic orders.

## Group C summary

- Verdicts: 8 Supported, 2 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
