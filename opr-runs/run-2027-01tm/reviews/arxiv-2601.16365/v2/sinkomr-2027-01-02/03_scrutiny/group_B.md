# Group B: Calculations

### B-01: U = 2.5 eV

**Check.** The core-level spectrum in Fig. 1d of Sprague et al. shows the Eu 4f peak near 2 eV binding energy [C-005], consistent with the 1.8 eV quoted. Sprague et al. themselves used a hybrid functional, not DFT+U.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The 4f position matches the cited photoemission.

### B-02: In-plane AFM is a topological crystalline insulator

**Claim (verbatim).** "we find that an in-plane and out-of-plane A-type antiferromagnetic (AFM) order generates a topological crystalline insulator" (Abstract; the in-plane case)

**Internal evidence.** Fig. 2e shows bands along Gamma-A only. No symmetry indicator, mirror Chern number or surface state is given, and no full-zone gap. In Fig. 2e bands cross E_F, so the calculated state is not insulating at E_F. Fig. 2e and 2g differ by a few tenths of an eV (at A the upper pair sits near +0.02 eV in 2e and at +0.10 and -0.22 eV in 2g; read at about +-0.02 eV), although only the moment direction differs. The same group of methods gave a C3-breaking gap of about 0.01 eV for in-plane AFM EuCd2Sb2, which has the heavier cation [C-007].

**Literature.** Li et al. find in-plane AFM EuZn2Sb2 to be a TCI by symmetry indicator at every U they tried [C-004]. Honma et al. [28], cited at this sentence, is about NdBi, an antiferromagnetic topological insulator, not this compound [C-012].

**Alternatives.** The large 2e/2g difference, and the absence in Fig. 2e of any gapped crossing near the energy of the Fig. 2g Dirac point (the caption describes 2e as gapped Dirac), could reflect band ordering, convergence, or a wrong structure or moment setting; the paper gives no test.

**Standard practice.** A topological class is assigned with an invariant or indicator and convergence data (P-15, P-16).

**Strongest reading.** As written. The paper's figure alone does not show the class, but Sec. IIIA cites Li et al. [15] as reaching a similar conclusion, and that work establishes it with symmetry indicators. "Insulator" refers to the band manifold, not to a gap at E_F.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2e, Sec. IIIA; C-004; C-007
- **Summary:** Established with the cited independent calculation; this paper's Fig. 2e alone does not show it.

### B-03: Out-of-plane AFM is a Dirac semimetal

**Claim (verbatim).** "and out-of-plane A-type antiferromagnetic (AFM) order generates a topological crystalline insulator and Dirac semimetal respectively" (Abstract; the out-of-plane case)

**Internal evidence.** Fig. 2g shows a crossing of doubly degenerate bands near -0.21 eV close to A. C3 symmetry allows it to stay ungapped.

**Literature.** Li et al. find the out-of-plane state to be a TCI at U = 1 and 2 eV and a Dirac semimetal from U = 3 eV [C-004]. The U = 2.5 eV used here lies between.

**Alternatives.** A small gap below the plot resolution; excluded by symmetry if the two bands carry different C3 eigenvalues, which is not shown.

**Standard practice.** Irreducible representations and a U scan (P-16).

**Strongest reading.** At the paper's settings there is a Gamma-A crossing, consistent with a Dirac semimetal.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2g; C-004
- **Summary:** Crossing is shown and symmetry allows it; the class depends on U.

### B-04: FM order gives a Weyl semimetal

**Claim (verbatim).** "whereas a ferromagnetic (FM) order stabilizes a Weyl semimetal." (Abstract)

**Internal evidence.** Fig. 2f and 2h show crossings of non-degenerate bands on Gamma-A. No Weyl node is located with coordinates, no chirality or Chern number is computed, and for in-plane moments C3 is broken, so a crossing on Gamma-A is protected only if a mirror or two-fold symmetry distinguishes the bands, which is not discussed.

**Literature.** Sprague et al. find a single Weyl pair, with chirality +-1, for out-of-plane FM, starting from an insulating non-magnetic state with a hybrid functional; the nodes lie just below the theoretical Fermi level and about 180 meV above the level aligned to their photoemission [C-005]. Nothing read covers in-plane FM.

**Alternatives.** Avoided crossings with gaps too small to see; ordinary band folding.

**Standard practice.** Node search in the full zone and chirality (P-15).

**Strongest reading.** Out-of-plane FM hosts Weyl nodes (with Sprague et al.). In-plane FM is not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2f, h; C-005
- **Would settle it:** node positions and chiralities for both directions.
- **Summary:** Established for out-of-plane FM through outside work only.

### B-05: Degeneracy from non-symmorphic time reversal

**Claim (verbatim).** "non-symmorphic time reversal symmetry (TRS) is preserved, which results in doubly-degenerate bands [21]." (Sec. IIIA)

**Internal evidence.** Fig. 2e, g show single traces, consistent with pairs.

**Literature.** The cited paper attributes the two-fold degeneracy at every k to non-symmorphic time reversal together with inversion [C-007].

**Alternatives.** Not applicable.

**Standard practice.** State both symmetries.

**Strongest reading.** The degeneracy holds, from the combination with inversion.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-007
- **Would settle it:** adding inversion to the sentence.
- **Summary:** Inversion is also required and is omitted.

### B-06: Dirac point 0.2 eV below E_F

**Claim (verbatim).** "four-fold degenerate Dirac point (∼0.2 eV below EF) and can support massless quasiparticle excitations" (Sec. IIIA)

**Internal evidence.** The value matches Fig. 2g. The sentence places E_F above the crossing, that is, electron filling of the upper bands, while the films of this study are grown with hole densities of 1e19 to 1e20 cm^-3 (Sec. II).

**Literature.** Sprague et al. find that GGA predicts a highly metallic structure that fails to reproduce their photoemission and that a hybrid functional does better; matching their ARPES, which shows hole pockets, also needs the calculated Fermi level lowered by about 180 meV, after which the FM Weyl crossing lies that far above E_F [C-005]. The cited EuCd2Sb2 calculation put the corresponding crossing above E_F [C-007].

**Alternatives.** A Fermi level misplaced by smearing, by the 4f treatment or by the GGA band overlap.

**Standard practice.** Compare E_F with ARPES or the measured carrier density (P-16).

**Strongest reading.** The calculation contains such a crossing about 0.2 eV below its own Fermi level; where it lies relative to the film's Fermi level is not established. The sentence sits in Sec. IIIA as a calculated result, and neither the Abstract nor Sec. IV states this energy or draws a conclusion from massless carriers at it, so a caveat is what is needed.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. II, Fig. 2g; C-005
- **Would settle it:** a carrier count from the computed bands compared with the film's Hall density.
- **Summary:** The calculated energy is not tied to the film's Fermi level; hole doping and photoemission suggest it lies lower.

### B-07: TCI and Dirac phases lack topological protection

**Claim (verbatim).** "the charge carriers associated with AFM order EuZn2Sb2, be it arising from the Dirac semimetallic or TCI phases, do not enjoy the protection afforded by topology." (Sec. IIIA)

**Internal evidence.** Asserted. The paper itself names one of these phases a topological crystalline insulator and the abstract proposes it for the lower layers.

**Literature.** A TCI is a topological phase whose surface states are protected by crystal symmetry, and Li et al. count it as such [C-004]; Dirac semimetals are described as protected by topology and symmetry [C-013]. Weyl nodes differ in not needing a crystal symmetry.

**Alternatives.** The authors may mean "not protected without a crystal symmetry", which would be correct but is not what is written.

**Standard practice.** Distinguish symmetry-protected from symmetry-independent topology.

**Strongest reading.** Weyl nodes are more robust than Dirac or TCI features. The statement that the latter have no topological protection, and Sec. I's "topologically trivial charge carriers" for the lower layers, do not follow.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Abstract, Sec. I; C-004; C-013
- **Would settle it:** rewording in terms of symmetry protection.
- **Summary:** A TCI and a Dirac semimetal are symmetry-protected topological phases.

## Group B summary

- Verdicts: 3 Supported, 3 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-02, B-04
- Registry changes made in this phase: none
