# Scrutiny, group E: Electronic structure and symmetry

### E-01: Kramers degeneracy with SOC

**Claim (verbatim).** "the combined action of half-translation and time-reversal renders all bands t1/2 T locally Kramers degenerate and indeed the band structure is found to be doubly-degenerate everywhere" (Sec. II, p. 4; also p. 7 and Fig. 3c)

**Internal evidence.** Time reversal combined with a translation maps k to −k. It enforces E(k,n) = E(−k,n), not two states at the same generic k. That needs inversion combined with time reversal. In ↑↑↓↓ order on these sites there is none: inversion through a Eu site (z = 0 or c/2) does not map the sign pattern + + − − onto ± itself, and z = c/4 is not a crystal inversion centre (it would exchange Ag and As). The paper's own magnetic group, Amm2.1′a, is polar. Without SOC the spin translation does give degeneracy everywhere; the claim is made for bands with SOC.

**Literature.** The argument that does work for q = 0 order uses inversion together with the translation [C-002].

**Alternatives.** The splitting may be too small to see in Fig. 3c; that is a matter of size, not symmetry.

**Strongest reading.** Bands are degenerate without SOC and nearly so on the plotted scale with it.

**Severity.** Minor: altermagnetic splitting is defined and computed in the paper without SOC (Sec. II, p. 6; Fig. 4a), where the translation does give degeneracy, so the statement that the period-4 state is not a bulk altermagnet (Sec. I, p. 2) and the conclusions of Sec. III stand once the SOC statement is corrected.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. II (magnetic space group Amm2.1′a), Table S1
- **Would settle it:** Show the calculated splitting at a generic k point with SOC on a fine energy scale.
- **Summary:** The structure has no inversion, so a translation times time reversal cannot force degeneracy at every k.


### E-02: Gap at crossing

**Claim (verbatim).** "The crossing near Γ−A [compare it with panel (a)] is lifted, with a gap of 1.05 meV." (Fig. 3 caption, p. 5)

**Internal evidence.** Fig. 3c spans about 5 eV. The value equals the FM-z energy in Table I (1.05 meV); whether that is coincidence cannot be told.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c
- **Would settle it:** An enlarged view of the crossing with the calculation settings.
- **Summary:** A 1 meV gap cannot be seen on the plotted scale, and no enlargement is given.


### E-03: Topological surface states

**Claim (verbatim).** "Surface states on the (001) surface in the AFM phase, indicating the emergence of topological states in the vicinity of the (now gapped, with SOC) crossing along Γ − A." (Fig. 3f caption, p. 5)

**Internal evidence.** No invariant is computed for the (0,0,½) state; the panel does not separate surface states from the bulk projection.

**Literature.** Jin et al.'s invariants are for other (q = 0) states [C-001].

**Strongest reading.** There is surface spectral weight near the crossing.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3f
- **Would settle it:** A topological invariant or symmetry indicator for this state and a surface spectrum compared with the bulk projection.
- **Summary:** Surface intensity alone does not show that the states are topological.


### E-04: Weyl points in FM state

**Claim (verbatim).** "its band structure [Fig. 3(d)] which reveals the lifting of the four-fold degenerate crossing along Γ − A into two separate Weyl points." (Sec. II, p. 5)

**Check.** The FM calculation splits the crossing; Jin et al. find Weyl points on Γ–A in FM-z EuAgAs, including more than a simple pair [C-001]. Chirality is not computed in this paper.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3d; C-001
- **Summary:** Spin splitting separates the paramagnetic Dirac crossing in the FM calculation, as prior DFT found.


### E-05: AM splitting pattern

**Claim (verbatim).** "we observe the emergence of non-relativistic spin splitting along kx whenever kz ̸= 0, 1/2" (Sec. II, p. 6)

**Check.** Fig. 4a(i) and (vi) are degenerate and (ii)–(v) split, odd in kx, as the symmetry argument requires.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4a; C-003
- **Summary:** The plotted bands split only away from kz = 0 and 1/2, as symmetry requires.


### E-06: Splitting size

**Claim (verbatim).** "For particular values of kz , we find a spin splitting as large as 100 meV." (Sec. II, p. 6)

**Check.** Panels (iv) and (v) show splittings of roughly 0.1–0.15 eV in Eu-d bands about 1.5 eV above EF; these are not bands at the Fermi level.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4a
- **Summary:** Splittings of about 0.1 eV can be read from Fig. 4a.


### E-07: g-wave symmetry

**Claim (verbatim).** "With the addition of z → −z nonsymmorphic operations, the symmetry of this AM state is indeed g-wave, as stated in Ref. [12]." (Sec. II, p. 6)

**Check.** Šmejkal et al. list the 6/mmm class of CrSb and MnTe as g-wave [C-003]; EuAgAs A-type order with in-plane or c moments belongs to the same non-relativistic class.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-003
- **Summary:** The classification of this symmetry class as g-wave is in the cited work.


### E-08: Kondo-driven altermagnet

**Claim (verbatim).** "Consequently, this marks one of the few examples of a Kondo lattice-driven g-wave AM." (Sec. II, p. 6)

**Internal evidence.** The calculation is static DFT+U, which has no Kondo effect; the splitting arises from exchange with ordered local moments. Eu²⁺ has a half-filled, stable f shell.

**Literature.** Ref. [25] is a mean-field model of a Kondo lattice with d-wave order [C-004]; it says nothing about EuAgAs or g-wave order.

**Alternatives.** Ordinary f–d exchange.

**Strongest reading.** Local f moments split the d bands.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. II, Sec. V; C-004
- **Would settle it:** Evidence of Kondo physics (a calculation that includes it, or spectroscopy or thermodynamics showing it) in EuAgAs.
- **Summary:** Nothing in the paper shows Kondo physics in this half-filled Eu2+ compound.


## Group E summary

- Verdicts: 4 Supported, 0 Partially Supported, 2 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
