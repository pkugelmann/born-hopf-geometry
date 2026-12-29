# From the Hurwitz 24-cell to particle and hadron geometry

There is a useful way to read Born–Hopf's exceptional geometry: **one common finite core, two different extensions, and several differently typed physical questions**. The same Hurwitz structure participates in elementary-particle response and in the construction of hadronic sources. That does **not** mean every vertex is a particle, or that every geometric edge is a decay channel.

This guide links to the **v4.119 author edition**, especially Papers I-B, III-C, V-B, VII-A and VII-B. The cited mathematical constructions apply on the domains given in those papers. Physical occurrence still requires a source, dynamics and an observable readout.

## The essential picture: 2T, 2O and 2I

![Two exceptional completions of the Hurwitz core: the binary octahedral 2O and binary icosahedral 2I, drawn from the exact quaternionic coordinates in Paper I-B. The latter is the 600-cell's 120-vertex configuration; the former is a 48-point F4 configuration.](figures/exceptional-fork-2o-2i.svg)

*Figure: a two-dimensional projection of exact unit-quaternion vertices and nearest-neighbour incidence. Gold denotes the 24 Hurwitz units common to the displayed embeddings; green denotes the other 24 points of 2O; blue denotes the other 96 points of 2I. The 2I drawing uses the **720 nearest-neighbour edges of the 600-cell**. This is a geometry illustration, not a map of physical particle or decay edges.*

The binary tetrahedral group **2T** contains 24 unit quaternions—the Hurwitz units—and appears as the vertices of the regular **24-cell**. The other two exceptional binary groups enlarge this same *mathematical support* in distinct ways:

| Group | Number of elements | Geometric interpretation | Role discussed here |
| --- | ---: | --- | --- |
| **2T** | 24 | Hurwitz units; regular 24-cell | Shared core and color/particle split grammar |
| **2O** | 48 | Two 24-cell cosets; F₄ root configuration | Working **elementary-particle response carrier** |
| **2I** | 120 | Vertices of the regular 600-cell; H₄ root configuration | Icosahedral mobility, multi-core comparisons, possible hadronic source geometry |

The exact inclusions are **2T ⊂ 2O** and **2T ⊂ 2I**. Crucially, **2O is not a subgroup of 2I**. The connection is a *fork over the shared Hurwitz core*, not a nesting of all three groups into one another. The 2I index-five cosets of 2T, its five conjugate tetrahedral cores, and the five related normalizers are also distinct constructions; equal counts do not identify their roles.

**Primary geometry:** [Paper I-B: Exceptional Geometry](paper.html?paper=Paper1B) · [Paper III-C: Protected Hierarchy](paper.html?paper=Paper3C) · [S³ source diagrams](geometry.html).

## Why 2O is interesting for elementary particles

The current [Paper V-B](paper.html?paper=Paper5B) makes a particularly explicit **working assignment**: use the complete **2O** normalizer of the local 2T Hurwitz core as the elementary-particle *response* carrier. Its finite support has the split

**48 = (8 + 16) + (6 + 12 + 6).**

The first **24 = 8 + 16** is the original Hurwitz core, with the established E₃₂ anchor. The complementary **24 = 6 + 12 + 6** is an octahedral normalizer sector associated with the E₃₆ *response*. An attached sixfold axis **C₆** and its paired normalizer support feed the already constituted E₄₀ Clifford carrier. E₃₆ is a balanced **transition weight**, with **E₃₆² = E₃₂ E₄₀**. It is **not** a new active particle energy eigenvalue, nor does 48 mean 48 elementary particles.

This is a sharper statement than saying that the octahedron merely “resembles” a particle classification. It ties the response assignment to finite operators and to the retained heavy/light anchors. But the paper explicitly calls the identification of **physical elementary-particle response with all of 2O** a **working realization**: it still needs a licensed physical source-occurrence certificate under G0, not just the exact group normalizer.

{{visual:13-particle-carrier-01}}

**Paper anchors:** `p5b:def:v5200-full-octahedral-particle-role`, `p5b:rem:v5200-full-octahedral-physical-gate` in [V-B](paper.html?paper=Paper5B).

## Where the three Hurwitz split families fit

The heavy, middle and light particle formulas do not use interchangeable partitions. Each uses a **different typed operator**—a positive sum, inverse support magnitude, or completed projector—on a declared geometric support. The numbers are not a free list of fitted square roots.

Read each diagram from the geometric split to the operator it supplies. The tables give the **raw shell coordinate**, the **historical finite coordinate** with the overlap normalization used in [Paper V-D, Table 6](paper.html?paper=Paper5D), and the **PDG 2026 benchmark**. The finite charged-lepton entries are support diagnostics. Quark comparisons require matching the reporting scheme and scale. A physical pole or rest-mass calculation requires the corresponding occurring source and readout. The [comparison table (CSV)](figures/xposts/Particle-mass-comparison.csv) includes the reporting definitions.

### Heavy sector: E₃₂, the 8 + 16 split

The diagram uses the 24-cell’s rooted radial nearest-eight partition, **24 = 8 + 16**. The quaternion subgroup Q₈ supplies a separate group partition of the same sizes. The **7 + 9** refinement supplies the W and Z factors and their sum for top. The Higgs column uses the rank-one completion **16 + 1 = 17** within the carrier, and bottom’s inverse support word uses **8, 16 and the scalar unit 1**.

{{visual:13-particle-carrier-02}}

### Middle sector: alternative Hurwitz incidence

The complementary 24-point coset carries the E₃₆ transition weight. Tau uses its ordered dual-facet incidence **6 + 12 + 6**. Charm uses three tetrads of antipodal axes. Muon and strange use inverse magnitudes from their primitive rank-four and rank-six operators.

{{visual:13-particle-carrier-03}}

### Light sector: the sixfold attachment

The core’s C₆ and the paired six-point B₆ in the complementary zero layer form the sixfold attachment inside 2O. At the E₄₀ interface, **6 = 5 + 1** supplies the electron’s inverse sum of magnitudes, and **5 = 3 + 2** supplies down’s positive sum. Up uses its own primitive rank-two operator.

{{visual:13-particle-carrier-04}}

**Operator source:** [Paper V-B: Terminal Spectrum](paper.html?paper=Paper5B) · [Paper V-A: Finite Matter](paper.html?paper=Paper5A).

## Why 2I matters for hadrons

**2I** supplies the 120-element icosahedral structure of the **600-cell**, with a common 2T core and a larger five-core geometric organization. This supports exact icosahedral comparisons, Petersen-edge geometry, and additional sources built on the pre-existing Hurwitz data. It does **not** turn the 120 vertices into 120 physical hadrons.

The color carrier is already the **SU(3) triplet C**. Its color-singlet tensors supply the basic hadron types:

- **Mesons:** the singlet in **C ⊗ C\***, a quark–antiquark color pairing.
- **Baryons:** the antisymmetric singlet **∧³C**, a three-quark color contraction.
- **Glueballs, hybrids and multiquark states:** higher color-singlet tensor constructions on the same inherited carrier.

The useful role of 2I is **geometric organization and possible source/transition visibility**, not the invention of new color charges. In particular, the oriented 15-edge Petersen comparison space is not the original 24-cell link complex or the 15-dimensional momentum representation bank; they only happen to share an integer count.

![Original S³ structure-network diagram connecting icosahedral action, 600-cell geometry and associated finite comparison structures.](geometry/batch12_A5_600_E8_matrix_coefficient_bridge.svg)

*Figure from the S³ Structure Network, preserved in v1.53. The arrows record the geometric maps described in the network.*

For 2I's five three-dimensional core sectors, Paper VII-B derives a **15-dimensional mirror-contrast operator**. A single isolated core has zero internal contrast; a coherent two-core support can have nonzero contrast, with extreme magnitude **√15/10** in its declared normalization. That is a nontrivial geometric visibility result. It is **not** a meson mass, baryon mass, or branching fraction.

**Sources:** [Paper I-B](paper.html?paper=Paper1B) · [Paper VII-A](paper.html?paper=Paper7A) · [Paper VII-B](paper.html?paper=Paper7B).

## The new hadron construction: three faces around one Hurwitz edge

[Paper VII-A](paper.html?paper=Paper7A) contains a finite baryon-source result. The Hurwitz 24-cell has **96 edges** and **96 triangular faces**. Every edge belongs to a special three-face fan: exactly **three distinct triangular faces** provide the minimal compatible **ℤ₃ center-triality cancellation** around that edge. The uniqueness statement applies in the native cellular chain complex.

On a specified **homogeneous SU(3) product-heat reference measure**, the baryon edge determinant has the asymptotic expectation

**⟨Wₑ⟩ = e⁻²ᵗ + O(e⁻⁸ᵗ⁄³)** as **t → ∞**.

This is an exact leading reference-model result with coefficient one, not a freely assigned channel weight. The same source construction gives a locally Gauss-compatible, normalized finite baryon source. But the reference heat state is **not** thereby the interacting QCD vacuum, and the expectation is not a decay width.

An important downstream result is even more restrictive: after canonical source-Gram normalization, the primitive scalar overlap cancels from the **bare axial current**. Therefore the shared 2T/2I geometry alone cannot be used as a new multiplier that arbitrarily strengthens or weakens one physical decay channel. Any channel-dependent effect must come from the **same-action dressed current, source evolution, source-to-complement coupling, and physical pole residues**.

**Current source trail:** `p10:thm:v378-unique-baryon-triality-membrane`, `p10:thm:v378-full-heat-baryon-leading`, `p10:prop:v378-root-gram-current-cancellation` in [VII-A](paper.html?paper=Paper7A). Corresponding readouts and conditions are in [VII-B](paper.html?paper=Paper7B).

## How does a finite geometric channel become a measured decay?

The strong-sector papers give exact **two-energy Schur/resolvent expressions** and **finite mixed-current moments** that can determine matrix elements once their source and Hamiltonian are fixed. The finite symmetry analysis also identifies an octet–decuplet axial tensor structure, with a **relative primitive source-strength pattern 8:3:2:2** on its stated symmetric domain.

Turning source strengths into **physical decay widths** still requires the action-selected parent and daughter poles, the correctly normalized current, accessible final states and phase space, and an outgoing or absorptive dynamical limit.

The proposed connection is therefore testable and precise:

**common 2T geometry → typed 2O particle response and 2I hadron incidence → single source-dependent QCD action → hadron poles and dressed currents → observable transition rates.**

Only the earlier geometric and conditional finite-operator arrows are established in the cited papers; the complete physical chain is not yet closed.

**Continue:** [Paper VII-A, finite strong kernel](paper.html?paper=Paper7A) · [Paper VII-B, hadronic observables](paper.html?paper=Paper7B) · [Search current source labels](research.html?type=labels) · [Verification status](verification.html).
