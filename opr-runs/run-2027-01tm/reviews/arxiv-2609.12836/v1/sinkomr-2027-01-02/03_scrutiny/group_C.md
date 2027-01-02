# Phase 3: Group C, Computed structure

### C-01: Zigzag bonds are what rupture

**Claim (verbatim).** "the Te atoms facing the gold chemisorb, rupturing the weak zigzag Te-Te bonds that cross-link the ZrTe3 chains" (Abstract)

**Internal evidence.** The SI counts Te–Te contacts below 3.0 Å without saying which sites they join. Using the deposited coordinates [C-002], site classes assigned on the starting structure (Te with one Zr = zigzag; dimer = two-Zr Te pair at 2.79 Å): of the 14 contacts that stretch from the freestanding to the gold structure, 9 are zigzag and 5 are dimer, and 5 new contacts form. Relative to the periodic starting structure (42 short contacts), 23 are longer than 3.0 Å on gold (18 zigzag, 5 dimer), and 9 of those 18 zigzag ones are already so in the relaxed freestanding layer (10 in all are). The interface Te that bond to gold are mostly dimer (14 atoms, 23 bonds) and apical (6, 7), with 3 zigzag atoms (3 bonds).

**Literature.** None.

**Alternatives.** Disruption of the Te(d) and Te(a) sites bonded to gold, not only of the zigzag links, may be what distorts the chains.

**Standard practice.** A site-resolved bond table.

**Strongest reading.** Gold adsorption disrupts the Te–Te network, zigzag links more often than dimers; dimer bonds break too.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: SI S1.2; C-002
- **Would settle it:** A site-resolved table of broken and formed Te–Te contacts against one stated reference.
- **Summary:** Dimer bonds also break (5 of 14); most gold-bonded Te are not zigzag atoms.

### C-02: Discrete spectrum becomes continuous

**Claim (verbatim).** "turning the discrete bond-length spectrum of the crystal into a continuous one" (Abstract)

**Internal evidence.** SI Fig. S2 and the coordinates [C-002] show two Te–Te windows empty in the freestanding layer and holding 81 pairs on gold, and the Zr–Te spread doubling (0.024 to 0.048 Å). But the relaxed freestanding layer is already not discrete: Zr–Te distances spread continuously over 2.93–3.03 Å and zigzag Te–Te over 2.8–3.5 Å. Only the starting structure has a truly discrete spectrum.

**Literature.** None.

**Alternatives.** Strain from the commensurate cell (a reduced by about 1.1 % against the deposited ZrTe5 cell) or incomplete relaxation may distort both layers.

**Standard practice.** One periodic, stable reference (P-18).

**Strongest reading.** Adsorption substantially broadens an already broadened bond-length distribution and fills windows that stay empty without gold.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: SI Fig. S2; C-002
- **Would settle it:** Freestanding reference shown to be a converged minimum, then the same comparison.
- **Summary:** Gold broadens the distribution; the gold-free reference is already continuous in part.

### C-03: Fig. 3b reference

**Claim (verbatim).** "In Fig. 3b, top panel, we show the RDF of the relaxed freestanding monolayer as a reference." (Sec. 2, p. 5; Fig. 3b)

**Internal evidence.** The top panel has three sharp Zr–Te lines at 2.955, 2.975, 3.005 Å. These are the values of the periodic starting structure (2.957, 2.979, 3.002 Å; 56, 28, 28 bonds) [C-002]. The relaxed freestanding supercell from which 2.975 ± 0.024 Å, the range 0.102 Å and the 32 contacts are computed has a continuous spread and departs from periodicity (rms 0.11 Å under translation by a). The text therefore attaches the numbers of one structure to the plot of another. The authors' own data file for the freestanding curve (rdf_monolayer_freestanding.txt in the same deposit) holds the same three Zr–Te and seven Te–Te lines as the starting structure. The plot may be a separately relaxed unit cell; the paper does not say.

**Literature.** None.

**Alternatives.** A relaxed unit cell is a legitimate reference, but then the supercell relaxation without gold contact distorts away from it, which needs explaining.

**Standard practice.** State the structure plotted; use one reference throughout.

**Strongest reading.** Fig. 3b top is a periodic freestanding structure, not the one behind the quoted statistics.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3b, SI S1.3; C-002
- **Would settle it:** Replot Fig. 3b from the S1 freestanding structure, or explain why it differs.
- **Summary:** Plot and quoted statistics come from different structures; the plot overstates the contrast.

### C-04: Zr–Te statistics

**Check.** Reproduced from the deposited structures [C-002]: 2.9754 ± 0.0240 and 2.9821 ± 0.0485 Å; ranges 2.931–3.033 and 2.907–3.136 Å.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-002
- **Summary:** Recomputed exactly.

### C-05: Zr coordination survives

**Check.** The coordinates give 112 Zr–Te distances below 3.5 Å in both structures with a gap of more than 1.1 Å to the next [C-002].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-002
- **Summary:** Recomputed.

### C-06: Short contacts stretched

**Check.** Reproduced [C-002]: 14 of 32; 81 of 337 pairs (24 %). The main text omits that 5 new short contacts form (net 32 to 23, which the SI states). "Crystalline layer" here is a layer that has already lost 10 of the 42 short contacts of the periodic structure (see C-03).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-002
- **Summary:** Counts reproduce for the stated reference.

### C-07: Interface Te chemisorbs

**Check.** Reproduced [C-002]: 23 Te with 33 Au neighbours within 3.2 Å, mean 2.89 Å.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-002
- **Summary:** Recomputed.

### C-08: Layer strongly disordered in cell

**Check.** An independent measure on the deposited coordinates supports it: the rms departure from periodicity along a rises from 0.11 Å (freestanding) to 0.46 Å (on gold), maximum 1.2 Å [C-002].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: SI S1; C-002
- **Summary:** Gold clearly breaks the periodicity of the layer.

### C-09: Bilayer confines distortion

**Check.** From the bilayer structure [C-002]: near layer Zr–Te spread 0.041 Å and 22 short contacts; far layer 0.023 Å and 30, close to the relaxed freestanding monolayer (0.024 Å, 32). Doping of the far layer is given as under 5 %.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3d; C-002
- **Summary:** Far layer matches the gold-free reference.

### C-10: Disorder is a lower bound

**Claim (verbatim).** "Since the relaxed geometry is a zero-temperature local minimum reached from a crystalline starting configuration, it sets a lower bound on the disorder the Au-Te interaction can produce." (Sec. 2, p. 8)

**Internal evidence.** One registry and starting height are reported.

**Literature.** None.

**Alternatives.** Another registry or a lower-energy reconstruction could be more ordered than this minimum; a local minimum bounds nothing about other minima.

**Standard practice.** Several registries or annealing by molecular dynamics.

**Strongest reading.** This is one example of the distortion that adsorption can produce.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. 2, Methods
- **Would settle it:** Relaxations from several registries, or finite-temperature dynamics, with energies compared.
- **Summary:** A single local minimum is not a lower bound.

## Group C summary

- Verdicts: 6 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-08
- Registry changes made in this phase: none
