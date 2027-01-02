# 03 Scrutiny, group A

### A-01: quantum metric in centrosymmetric non-magnets "entirely elusive"

**Claim (verbatim).** "Consequently, the influence of the quantum metric on the largest class of materials – non-magnetic and centrosymmetric systems – has remained entirely elusive." (Abstract)

**Internal evidence.** Asserted. The paper's own p. 2 cites quantum-metric theory of third-order response [29, 30].

**Literature.** Liu et al. derive the τ-linear third-order conductivity of non-magnetic, inversion-symmetric materials from the Berry-connection polarizability (BCP) [C-002]. Zhao et al. measure third-order Hall voltages in centrosymmetric Cd3As2 and interpret them with the BCP, which their formula writes as the interband connection product divided by the band-energy difference, that is, the normalized quantum metric [C-003]. The paper's own ref [30] states the identification outright: its τ-linear conductivity is a "band-normalized quantum metric quadrupole-induced" term that can be finite in nonmagnetic, centrosymmetric systems, and had been obtained earlier [C-008].

**Alternatives.** Not applicable.

**Standard practice.** A novelty statement states what prior work did (P-7).

**Strongest reading.** Zero-field longitudinal third-order transport in polycrystalline centrosymmetric films had, as far as this review found, not been attributed to the quantum metric before.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** C-008; C-002; C-003; paper: Abstract
- **Would settle it:** A statement of what is new relative to the BCP literature.
- **Summary:** The paper's own ref [30], and earlier theory and experiment, already treat third-order transport in inversion-symmetric non-magnets through the band-normalized quantum metric.

### A-02: third-order transport governed by QMQs

**Claim (verbatim).** "we demonstrate that third-order transport in centrosymmetric materials hosting relativistic fermions is governed by quantum metric quadrupoles (QMQs)." (Abstract)

**Internal evidence.** p. 3 states two contributions, geometric (∝τ) and Drude (∝τ³), and that QMQ "largely dominates over the NLD contribution in the small Dirac gap regime" (Fig. 1a, schematic without scales). Derivation is in the missing supplement.

**Literature.** Liu et al. obtain the same split: a τ-linear term built from derivatives of the BCP and a τ³ Drude term [C-002]; Mandal et al. identify the τ-linear term as a band-normalized quantum-metric quadrupole [C-008]. Disorder-induced third-order terms are not discussed in the paper's semiclassical treatment.

**Alternatives.** Drude (τ³) and disorder (skew-scattering, side-jump) third-order currents; the paper's own p. 3 cites disorder mechanisms for the second order.

**Standard practice.** A "governed by" statement needs the regime (τ, gap, Fermi level) and the size of the competing terms (P-7).

**Strongest reading.** In the relaxation-time, disorder-free model, the τ-linear third-order current is set by a quantum-metric quadrupole and exceeds the Drude term for small gap and short τ.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** C-008; C-002; paper: p. 3
- **Would settle it:** The derivation with its parameter regime and an estimate of disorder terms.
- **Summary:** The τ-linear geometric term is a quantum-metric quadrupole; that it governs the total third-order response holds only where it beats the τ³ Drude term and extrinsic terms.

### A-03: τ scaling of the two terms

**Check.** Liu et al. write the third-order tensor as a BCP term linear in τ and a band-velocity term ∝τ³ [C-002].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-002; paper: p. 3
- **Summary:** The same τ and τ³ split follows in Liu et al.

### A-04: bulk non-Abelian and surface Abelian origins

**Claim (verbatim).** "We show that these QMQs can originate from both the non-Abelian quantum geometry of bulk three-dimensional Dirac fermions and the Abelian quantum geometry of spin-orbit-coupled surface states." (Abstract)

**Internal evidence.** p. 3 gives the bulk model, Tr g^μν = ∂μd̂·∂νd̂/2 and G = g/|d|; Fig. 1(b-f) shows the densities; the Fig. 3(g) caption gives the Rashba Hamiltonian. The integrals are in the Supplemental Material, not supplied.

**Literature.** The identification of the τ-linear term with a normalized quantum-metric quadrupole is in [C-008].

**Check (reviewer's calculation).** Fermi-surface flux of ∂x G. Massless Dirac, G_xx = (k²−kx²)/(2k⁵): the integral is −4π/(3k_F²), not zero, and stays non-zero with a gap. Rashba, G_xx ∝ ±ky²/k⁵: each Fermi circle gives ∓5π/(4k_F³) (overall constant omitted); the two circles have different radii and do not cancel.

**Standard practice.** P-1: the paper's integrals should be given.

**Strongest reading.** As written: both models give a finite longitudinal quadrupole.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 3, Fig. 1(b-f), Fig. 3(g) caption; C-008
- **Summary:** Integrating the metric densities of the two stated models gives non-zero quadrupoles; the paper's own derivation, in the missing supplement, was not seen.

### A-05: current survives polycrystalline averaging

**Claim (verbatim).** "the current driven by these QMQs persists as a robust, non-vanishing observable even in highly scalable polycrystalline thin films." (Abstract)

**Internal evidence.** p. 2 argues that the third-order tensor has an isotropic component surviving orientational averaging.

**Literature.** Standard tensor algebra: a fourth-rank polar tensor has rotational invariants built from products of Kronecker deltas, so its average over orientations is generically non-zero. This is a derivation, not a citation.

**Alternatives.** The same average survives for any third-order mechanism (Drude, disorder, heating), so survival does not single out the quantum metric.

**Standard practice.** Symmetry argument suffices (P-7).

**Strongest reading.** As written: the QMQ current does not average to zero in a polycrystal.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 2, p. 3, Fig. 1(h)
- **Summary:** A longitudinal rank-4 response has a non-zero orientational average, unlike an ideal second-order surface current.

### A-06: contrast with all zero-field nonlinear signatures

**Claim (verbatim).** "In stark contrast to all zero-field nonlinear transport signatures known to date" (Abstract)

**Internal evidence.** p. 3 itself states that a Drude third-order term exists; it is an isotropic-averaging fourth-rank tensor as well. p. 3 also cites [15] for a nonlinear Hall effect in Bi thin films.

**Literature.** Makushko et al. report that "our polycrystalline Bi thin films possess a surface-induced second-order transverse response" at zero field, and THz third-harmonic generation in the same kind of film [C-001].

**Alternatives.** The contrast could refer to ideal, infinitely averaged samples; p. 4 says a net second-order signal needs inequivalent surfaces. The text says "signatures known to date".

**Standard practice.** Comparison with prior work (P-9).

**Strongest reading.** In the ideal large-sample limit an in-plane second-order current averages out while the longitudinal third-order one does not.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-001; paper: p. 3
- **Would settle it:** Rewording to the ideal-averaging statement, with ref [15] addressed.
- **Summary:** The paper's own ref [15] reports second-order transverse voltages in polycrystalline Bi films, and third-order Drude terms survive averaging too.

### A-07: no third-order transverse response

**Check.** In an isotropic model, mirror symmetry y → −y forbids a y-current driven by E_x³; the octupolar profiles of Fig. 1(e,f) show it.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1(e,f)
- **Summary:** An isotropic model forbids a transverse response to a field along x.

## Group A summary

- Verdicts: 4 Supported, 1 Partially Supported, 0 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
