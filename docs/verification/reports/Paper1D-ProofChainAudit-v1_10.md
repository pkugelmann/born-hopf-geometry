# Paper I-D — proof-chain source repair and scope reconciliation

**Report:** `Paper1D-ProofChainAudit-v1_10.md`  
**Current source:** `Paper1D-TechnicalMaterial-v1_97.tex`  
**SHA-256:** `da2fa2569870a1d11bb8d3551ff6dfd7c02fbfd1d51c8852c75bcf394ac5275b`  
**Parent source:** `Paper1D-TechnicalMaterial-v1_96.tex` from PapersMinimal v4.039  
**Release:** PapersMinimal v4.040 / DAG Atlas v2.035 / ProofChainAudits v1.104  
**Scope:** TARGETED MATHEMATICAL REPAIRS AND SOURCE-BOUND AUDIT REBASE, **not** a new all-claim independent verification.

## Mathematical repairs incorporated

1. **`BH-ID-V194-MATH-0001`:** A fixed stable class is rank-three representable (under the rank-four stable representative premise) precisely when $BC-AD+2nm-6s=0$. Existence after varying $s$ is separately equivalent to $6\mid (BC-AD+2nm)$. The old fixed-class counterexample with $s=1$ now fails the stated condition, as it must.
2. **`BH-ID-V194-MATH-0002`:** The descended $W$-bundle has $c_1=\tau$, global $c_2=(A\bmod2)\tau^2$; upstairs $p^*\tau=0$; on $R$ the sign determinant is nontrivial and $\tau^2|_R=0$. This resolves the former contradiction, but does **not** certify all equivariant lifts.
3. **`BH-ID-V194-MATH-0003`:** The $UT_3(\mathbb F_2)$ matrix is the finite parity quotient, with kernel containing $(2,0,0)$. The rational $GL_2$ representation $\rho(k,n,e)=2^k3^n(-1)^eZ^kX^n$ is multiplicative and faithful by unique factorization. These are **not** the same group as the distinct central-$C_{12}$ mapping-coherence extension.
4. **`p1d:prop:repair-mapping-associator`:** A new theorem is proved at its stated geometric-gauge and Samelson premises. Its ordinary degree-three obstruction vanishes via the coefficient long exact sequence, and its determinant paths retain integer winding and the $kab$ crossed-module correction. This is not a coherent Born lift or an eight-dimensional $BU(2)$ fibre classification.
5. **Nonfree exchange:** For the specified flip and matching Laplacian, $\operatorname{Tr}_\pm e^{-t\Delta_{\mathrm{prod}}}=\frac12(Z(t)^2\pm Z(2t))$. This is an exact all-time trace for that one nonfree action, not the complete stabilizer classification.
6. **Domain clarification:** $\operatorname{Tr}_E$ and $\epsilon_E$ both accept $\operatorname{End}(E)$; their normalization and roles differ.

## Reproducible evidence

- Exact source diff and SHA-256 receipt identify **11 controlled textual regions**. All original **1,461** source labels survive; one scoped proposition label is added.
- The exact repair verifier reproduces **2,500** full-group matrix products, **64** parity quotient products, **139,968** normalized cocycle checks, **32,400** crossed-action checks and **1,728** braided-hexagon triples, and the explicit old fixed-class counterexample.
- The report retains geometry/domain boundaries that finite scripts cannot discharge. The **54 ordinary / 72 coherent** arithmetic remains conditional on actual global quotient and lifting maps; it is not a physical particle census.
- The 347-page current PDF was generated from the v1.97 TeX by pdfLaTeX/BibTeX with no final undefined reference/citation diagnostics. Compilation is E0 source integrity, not mathematical verification.
- The supplied v4.039 bundled Paper I-D report was v1.8 (v1.73 source). A later v1.9 audit was described in the conversation but its complete ZIP was **not present** in the authoritative v4.039/v2.034/v1.103 inputs. Its 24 issue IDs are reconciled explicitly here without pretending its missing E3/E4 ledger was imported byte-for-byte. The historical v1.8 report and v2.034 I-D layer remain retained as provenance.

## Issue-by-issue continuation (24 inherited identifiers)

| Issue ID | Severity | Post-repair disposition | Remaining scope / change | Current source anchor |
|---|---|---|---|---|
| `BH-ID-V194-MATH-0001` | MAJOR | RESOLVED_CURRENT_SOURCE | Fixed stable class now retains the top K-coordinate s; existential divisibility separated. | `p1d:prop:ic19-stable-rank-three` (line 6497) |
| `BH-ID-V194-MATH-0002` | MAJOR | RESOLVED_CURRENT_SOURCE | Descended W bundle has c1=tau; c2 is global on W, whereas the boundary square vanishes. Mixed-lift exhaustiveness is a separate issue. | `p1d:prop:ic19-compatible-seeds` (line 6529) |
| `BH-ID-V194-MATH-0003` | MODERATE | RESOLVED_CURRENT_SOURCE | Binary matrices retyped as parity quotient; faithful 2x2 rational representation proves full integer-group faithfulness. | `p1b:app:rt49-joining` (line 26123) |
| `BH-IB-EV-0001` | MAJOR | OPEN | Complete fixed-stable BU(2) Postnikov-fibre calculation and actual gauge orbits on full M8, including H5/H6/H7/H8 stages; the mapping associator is only a scoped input. | `p1d:prop:repair-mapping-associator` (line 6203) |
| `BH-IB-EV-0002` | MAJOR | OPEN | Determinant action through all secondary and top unstable coordinates on actual M8; current integer-path crossed module is a proper scope. | `p1d:prop:repair-mapping-associator` (line 6203) |
| `BH-IB-EV-0003` | MAJOR | OPEN | Exhaustive G15/G20/G21 mixed equivariant rank-two lifts with actual isotropy, frames and full forgetful fibres. | `p1d:prop:ic19-compatible-seeds` (line 6529) |
| `BH-IB-EV-0004` | MAJOR | OPEN | Actual global boundary gauge restriction image, a geometric transitivity/generator proof and full quotient. | `p1d:prop:ic19-compatible-seeds` (line 6529) |
| `BH-IB-EV-0006` | MODERATE | OPEN | Unrestricted non-left-invariant complex/generalized Kahler moduli not exhausted by given homogeneous family. | `p1d:app:independent-comparisons` (line 6148) |
| `BH-IB-EV-0009` | MODERATE | OPEN | Independent full all-orbital constrained TT/RS spectrum and associated heat/zeta series. | `p1d:app:independent-comparisons` (line 6148) |
| `BH-IB-EV-0010` | MODERATE | OPEN | Other actual nonfree/correlated stabilizer strata and twisted orbifold kernels; only the exchange heat trace is closed. | `p1d:app:independent-comparisons` (line 6148) |
| `BH-IC-EV-0001` | MODERATE | OPEN | Whole-box fixed-radius NZ.4 Hessian interval bounds, not only their correct embedding implication. | `p1b:proposition:natural-inverse-source` (line 16771) |
| `BH-IC-EV-0002` | MAJOR | OPEN | Original or independently claim-matched replacements for all remaining Hurwitz chamber and E8 finite certificate clauses. | `p1d:app:independent-comparisons` (line 6148) |
| `BH-ID-EV-0001` | MODERATE | OPEN | Independent exact reconstruction of RT59 original cochain supports 18 and 214; normalized invariant already verified. | `p1b:app:rt49-joining` (line 26123) |
| `BH-ID-EV-0002` | MODERATE | OPEN | Whole based paired-bigon natural joining comparison including every actual frame/collar map; local invariant implication only. | `p1b:app:rt49-joining` (line 26123) |
| `BH-ID-V171-XREF-0001` | MODERATE | OPEN | Independent E3/E4 of historical M8 imported proofs and any typed consumer transfer; text and source mapping located. | `p1d:sec:v3093-flac-legacy` (line 27973) |
| `BH-ID-V194-EV-0001` | MODERATE | OPEN | Full current v1.97 independent E3/E4 and canonical condition-use normalization; previous source-wide census not a new audit. | `p1d:sec:v3093-flac-legacy` (line 27973) |
| `BH-IB-EV-0005` | MODERATE | RESOLVED_SCOPED_INHERITED | Marked 2I character/cubature finite moments only. | `p1d:app:independent-comparisons` (line 6148) |
| `BH-IB-EV-0007` | MODERATE | RESOLVED_SCOPED_INHERITED | Specified homogeneous pluriclosed and canonical calculation only. | `p1d:app:independent-comparisons` (line 6148) |
| `BH-IB-EV-0008` | MODERATE | RESOLVED_SCOPED_INHERITED | Positive finite sampling in stated homogeneous representation models only. | `p1d:app:independent-comparisons` (line 6148) |
| `BH-IB-EV-0011` | MODERATE | RESOLVED_SCOPED_INHERITED | Classical spatial midpoint Yang-Mills gauge Hessian only. | `p1d:app:independent-comparisons` (line 6148) |
| `BH-ID-DAG-0001` | METADATA | RESOLVED_SCOPED_INHERITED | Historical source identity and linkage preserved. | `p1d:sec:v3093-flac-legacy` (line 27973) |
| `BH-ID-DAG-0002` | METADATA | RESOLVED_SCOPED_INHERITED | Previous scoped DAG integration preserved. | `p1d:sec:v3093-flac-legacy` (line 27973) |
| `BH-ID-V173-MATH-0001` | MAJOR | RESOLVED_SCOPED_INHERITED | Current local NZ orientation calculation correct; full natural comparison remains separate. | `p1b:proposition:natural-inverse-source` (line 16771) |
| `BH-ID-V194-EV-0002` | MODERATE | RESOLVED_SCOPED_INHERITED | OU.3 chart estimates already independently verified; fixed NZ.4 Hessian separate. | `p1b:proposition:natural-inverse-source` (line 16771) |

**Counts:** 3 source-level mathematical defects repaired, 8 inherited closed only at original scopes, **13 open mathematical/evidence obligations** (5 major, 8 moderate). This is neither a universal proof of Paper I-D nor a new actual G0/GP3 physical occurrence claim. Other 30 active manuscript sources and PDFs are unchanged.

**Dependency policy:** The 24 issue IDs and their current anchors are registered in the new DAG repair layer. Source repairs are not retroactively used as premises of older physical claims. The historical canonical DAG is unchanged; source-bound routes and open conditions are separately queryable.
