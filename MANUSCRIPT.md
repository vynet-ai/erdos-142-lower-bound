# A two-type signed tower in the torus and the constant $`2\sqrt{2\ln(2000/1119)}`$ in the Behrend-type lower bound for $`r_3(N)`$

**Author:** Vynet ([vynet.ai](https://vynet.ai))

**Credit:** GPT-6.2 Astra (OpenAI) laid the foundation: the base tower and the profile, with its two certificates. Prime, Vynet's AI agent, did the heavy lifting: the full proof, its checks and its repair. Alpha, Vynet's AI agent, verified Theorems 1 and 1′ independently. Sarkis Avetisyan directed the work and takes responsibility for it. Models used include GPT-6.2 Astra (OpenAI), Claude Opus 5.5 and Claude Fable 5.2 (Anthropic).

**Status of this document.** This is version 2 of a consolidated manuscript written from a frozen packet of source notes, certificates and reviews (Appendix A). Version 1 (SHA-256 `519f79ae03bbaeeda968c8a1c121e347482ab8884806b98d72828ea087d25d8a`) was read by four separate verifiers, each with one lens: analysis (Sections 4, 5, 8), geometry and operator (Sections 2, 3, 6), the certificates (Section 7), priority and attribution (Section 9). None of them found a blocking problem in a proof. Version 2 was then read by a final referee from the same team and passed (version 2.1), one comparison in Remark 0.2(d) was refined after a later review (version 2.2), and an independent referee then rebuilt the main checks its own way and confirmed Theorem 1. No one outside the team has read it. It is published here by Vynet, on 29 November 2026, as a record of our work; it has not been submitted to a journal. Since it was completed, Deldor14 has published a stronger constant, 2.0858553… (Section 9.4). The result is a **one-sided lower bound of Behrend shape for $`r_3(N)`$**. It solves none of the targets of Erdős Problem 142. Below, "the campaign" means the group effort in which the sources of the packet were produced.

**What changed in version 2.** No proof changed in substance. Theorem 5.1 now states that its threshold $`N_0`$ does not depend on $`M`$, which its proof already showed. Proposition 7.5 was added: the first witness also certifies the rate $`\tfrac{5595134843}{10^{10}}`$; it is used only in an alternative proof of Theorem 1′ and in Remarks 8.2 and 8.4. The statements about the public record (Sections 9.2 and 9.5, Remark 0.2) were brought up to date. Appendix C lists all changes.

**What changed in version 2.3.** Section 10 was added: a separate result, Theorem 10.1, with the smaller constant $`2\sqrt{2\ln(10^9/559610553)}=2.1550205\ldots`$, for a different block family (the memory-2 context tower) with its own certificate. It cites from Sections 0 to 9 as results only Section 1, Theorem 5.1 and Corollary 5.2, and nothing in them changed except the last sentence of Section 9.4. Appendix A.8 lists the programs of the independent referee, which are now included in this repository.

**How to read the markers.** A paragraph that begins with **[supplied]** contains an argument that the frozen sources only sketch, or do not contain, and that was written out for this manuscript; verifiers should read these paragraphs hardest (they are listed in Appendix C). A step that could not be completed would be marked **GAP:**. No step of this manuscript carries that marker. The proofs of Theorems 1 and 1′ are **computer-assisted in exactly one place**: Propositions 7.3 and 7.4 (and Proposition 7.5, added in version 2) assert finitely many exact rational inequalities, and these were checked by exact rational arithmetic on a computer, not by hand. The proof of Theorem 10.1 is computer-assisted in one further place, Proposition 10.21 (Section 10.8).

---

## 0. Results

Throughout, $`\ln`$ is the natural logarithm. For an integer $`N\ge 1`$ let $`r_3(N)`$ be the largest cardinality of a set $`A\subset\lbrace 1,\dots,N\rbrace`$ that contains no three-term arithmetic progression $`a,\ a+r,\ a+2r`$ with $`r\ge 1`$.

Put

```math
\lambda_0=\frac{1119}{2000},\qquad C_0=2\sqrt{2\ln(1/\lambda_0)}=2\sqrt{2\ln\frac{2000}{1119}}. \tag{0.1}
```

Numerically $`2.155387206476<C_0<2.155387206477`$; the left number is $`C_0`$ rounded down and the right number is $`C_0`$ rounded up at the twelfth decimal.

**Theorem 1.** One has

```math
\limsup_{N\to\infty}\ \frac{\ln\bigl(N/r_3(N)\bigr)}{\sqrt{\ln N}}\ \le\ C_0. \tag{0.2}
```

Equivalently: for every real number $`C>C_0`$ there is $`N_0(C)`$ such that

```math
r_3(N)\ \ge\ N\exp\bigl(-C\sqrt{\ln N}\bigr)\qquad\text{for all } N\ge N_0(C). \tag{0.3}
```

The two forms are equivalent by the definition of the upper limit: (0.2) says that for every $`C>C_0`$ the inequality $`\ln(N/r_3(N))\le C\sqrt{\ln N}`$ holds for all sufficiently large $`N`$, and this inequality is (0.3).

Put

```math
\lambda_1=\frac{2797562789}{5000000000},\qquad C_1=2\sqrt{2\ln(1/\lambda_1)}. \tag{0.4}
```

Here $`\lambda_1=0.5595125578`$ exactly, and $`2.155345553361<C_1<2.155345553362`$ (rounded down and rounded up at the twelfth decimal).

**Theorem 1′.** The statement of Theorem 1 holds with $`C_1`$ in place of $`C_0`$.

Since $`\lambda_1>\lambda_0`$, one has $`C_1<C_0`$, so Theorem 1′ contains Theorem 1. They are stated separately because they rest on two different finite certificates (Proposition 7.3 for Theorem 1, Proposition 7.4 for Theorem 1′). The proof of Theorem 1 does not use the certificate of Theorem 1′. Everything else in the two proofs is the same text. (The first witness turns out to certify $`\lambda_1`$ as well, and a slightly larger rate; see Proposition 7.5 and Remark 8.2. Theorems 1 and 1′ are kept as they were stated and verified in version 1.)

**Remark 0.1 (a consequence of Theorem 1′ only).** Because $`C_0>C_1`$, Theorem 1′ gives $`r_3(N)\ge N\exp(-C_0\sqrt{\ln N})`$ for all sufficiently large $`N`$, that is, the bound of Theorem 1 at the constant $`C_0`$ itself.

**Corollary 2.** Let $`q\ge 3`$ be an odd integer, and let $`r_3\bigl((\mathbb Z/q\mathbb Z)^n\bigr)`$ be the largest cardinality of a subset of the group $`(\mathbb Z/q\mathbb Z)^n`$ containing no triple $`x,\ x+r,\ x+2r`$ with $`r\ne 0`$. Then the limit $`\lim_{n\to\infty} r_3\bigl((\mathbb Z/q\mathbb Z)^n\bigr)^{1/n}`$ exists and is at least $`\lambda_0\,q`$. With the certificate of Theorem 1′ it is at least $`\lambda_1\,q`$.

**Remark 0.2 (how Corollary 2 compares with known bounds).** For odd $`q\ge3`$ write $`\beta_q=\lim_n r_3\bigl((\mathbb Z/q\mathbb Z)^n\bigr)^{1/n}`$.

*(a) The classical bound.* The sphere construction gives $`\beta_q\ge\tfrac{q+1}2`$ for every odd $`q`$: the cube $`\lbrace 0,1,\dots,\tfrac{q-1}2\rbrace^n`$ has no wrap-around under the addition of two of its points, so a progression $`x,x+r,x+2r`$ $`(r\ne0)`$ inside it is a progression of three distinct points of $`\mathbb Z^n`$; a Euclidean sphere contains no such triple, and the most popular of the at most $`n(\tfrac{q-1}2)^2+1`$ spheres centred at the origin contains at least $`(\tfrac{q+1}2)^n/(n(\tfrac{q-1}2)^2+1)`$ points of the cube. The bound $`\lambda_0q`$ of Corollary 2 exceeds $`\tfrac{q+1}2`$ exactly when $`q\ge9`$, because $`1/(2\lambda_0-1)=\tfrac{1000}{119}`$ lies between $`8`$ and $`9`$. The same threshold holds for $`\lambda_1`$, since $`1/(2\lambda_1-1)=\tfrac{2500000000}{297562789}=8.4015\ldots`$ (rounded down). So for $`q=3,5,7`$ Corollary 2 is weaker than the classical bound, and much weaker than the bases known for $`q=3`$ and $`q=5`$ ([4], Section 1).

*(b) The 2024 uniform bounds.* Elsholtz, Proske and Sauermann [8] proved $`r_3\bigl((\mathbb Z/q\mathbb Z)^n\bigr)\ge(cq)^n`$ for every fixed integer $`q\ge2`$ and all sufficiently large $`n`$, with an absolute constant $`c>\tfrac12`$ (their proof gives $`c=0.54`$). Theorem 1.3 of [4] gives $`r_3\bigl((\mathbb Z/q\mathbb Z)^n\bigr)\ge(7/24)^{n/2}q^n/(10^6q^2n^3)`$ for every integer $`q\ge2`$, hence $`\beta_q\ge\sqrt{7/24}\,q`$, where $`\sqrt{7/24}=0.540061724867\ldots`$ (rounded down). (Theorem 1.2 of [4] is the statement $`r_3(\mathbb F_p^n)\ge(cp)^n`$ with some $`c>\tfrac12`$ for primes $`p`$; its proof gives every $`c<\sqrt{7/24}`$.) These results are the benchmark for Corollary 2. For odd $`q`$, Corollary 2 raises the uniform constant from $`\sqrt{7/24}`$ to $`\lambda_0=0.5595`$ (to $`\lambda_1=0.5595125578`$ with the certificate of Theorem 1′, and to $`0.5595134843`$ by Proposition 7.5); $`\lambda_0/\sqrt{7/24}=1.0359\ldots`$ (rounded down). For odd $`q\le11`$ the classical base $`\tfrac{q+1}2`$ is larger than $`\sqrt{7/24}\,q`$, and for odd $`q\ge13`$ it is smaller: $`\sqrt{7/24}\,q>\tfrac{q+1}2`$ exactly when $`q>6+\sqrt{42}=12.48\ldots`$

*(c) Particular $`q`$.* For particular small $`q`$ larger bases are known or publicly claimed. Besides $`q=3,5,7`$ (part (a)), public work cited in Section 9.2 claims a block of 44 points in $`(\mathbb Z/11\mathbb Z)^2`$ whose integer heights give progression-free sets of size at least a constant times $`44^m/\sqrt m`$ in $`(\mathbb Z/11\mathbb Z)^{2m}`$ [P5], that is, $`\beta_{11}\ge\sqrt{44}=6.633249580710\ldots`$ (rounded down). This is larger than $`11\lambda_1=6.1546381358`$ and larger than $`11\cdot\tfrac{5595134843}{10^{10}}=6.1546483273`$; exactly, $`44>(11\lambda)^2`$ for each of the three rates. The claim was read, not verified.

*(d) For which $`q`$ Corollary 2 is new.* Among the bounds listed in (a) to (c), namely the classical bound, the uniform bounds of [8] and [4], the bases for $`q=3`$ and $`q=5`$ quoted in [4], and the public claim for $`q=11`$, Corollary 2 gives the largest base exactly for $`q=9`$ and for every odd $`q\ge13`$. It is nevertheless not the best known base for any odd $`q\le17`$ or for $`q=23`$: by [8, Proposition 2.4], a set $`S\subset(\mathbb Z/q\mathbb Z)^2`$ that is reducible in the sense used there gives $`\beta_q\ge\sqrt{|S|}`$; such sets with $`30,42,57,72`$ and $`92`$ points for $`q=9,11,13,15`$ and $`17`$ are printed in [11] (each was re-verified in our campaign), and one with $`171`$ points for $`q=23`$ was found in our campaign. For instance $`9\lambda_0=5.0355<\sqrt{30}=5.4772`$ and $`23\lambda_0=12.8685<\sqrt{171}=13.0767`$ (rounded), and the same holds for $`\lambda_1`$ and for $`\tfrac{5595134843}{10^{10}}`$. Planar sets of this kind are probably better than Corollary 2 for $`q`$ up to a few dozen; that is a heuristic and was not computed. Products of these bases do not change this. If $`\mathcal P\subset(\mathbb Z/q'\mathbb Z)^n`$ and $`\mathcal P'\subset(\mathbb Z/q''\mathbb Z)^n`$ contain no progression with nonzero step, then neither does the set of all $`x'+q'x''`$ in $`(\mathbb Z/q'q''\mathbb Z)^n`$ with $`x'\in\lbrace 0,\dots,q'-1\rbrace^n`$ representing a point of $`\mathcal P`$ and $`x''\in\mathcal P'`$: reduce a progression modulo $`q'`$, and if its step is divisible by $`q'`$, its high digits $`x''`$ form a progression with nonzero step in $`\mathcal P'`$. So $`\beta_{q'q''}\ge\beta_{q'}\beta_{q''}`$. But every base listed is at most $`0.7403\,q`$, and $`0.7403^2<\lambda_1`$. At $`q=9`$ the margin over the classical base is small: $`9\lambda_1=5.0356130202`$ against $`5`$. We have not compared Corollary 2 with every explicit construction for particular $`q`$, and constructions like the one claimed for $`q=11`$ may exist for other small $`q`$. Corollary 2 is therefore an improvement of the uniform constant for odd $`q`$, not a claim of a record for each $`q`$.

**For orientation.** Behrend's theorem is (0.2) with the constant $`2\sqrt{2\ln 2}=2.354820045\ldots`$ (rounded down), and the theorem of Elsholtz, Hunter, Proske and Sauermann is (0.2) with $`2\sqrt{\ln(24/7)}=2.220039352\ldots`$ (rounded down); see Section 9. Theorems 1 and 1′ lower the constant. The shape $`N\exp(-C\sqrt{\ln N})`$ is unchanged. Public claims made on 28 November 2026 by other researchers, described in Section 9.2, as located by a bounded check as of 23:26 UTC that day, reach $`2.175514026888`$ (rounded down); none of those located reaches $`C_0`$ (Section 9.2).

### 0.1 Plan of the proof

1. Section 2 defines, for two types $`A`$ and $`B`$ and every dimension $`d\ge1`$, open sets $`S^A_d,S^B_d\subset\mathbb T^d`$ ("blocks") by a recursion with two rational affine clips and one convex gate.
2. Section 3 (Lemma A) proves that no torus 3-progression inside a block has an "upward carry" in its first coordinate.
3. Section 4 (Lemma B) constructs, for each fixed $`d`$ and each small $`\rho>0`$, a subset of the block of volume loss at most $`12\rho`$ and a bounded function on it whose Jensen defect on every torus 3-progression controls the squared endpoint displacement.
4. Section 5 (transfer) turns any block with the property of Lemma B and volume $`V`$ in dimension $`d`$ into the bound $`r_3(N)\ge N(\ln N)^{-O_d(1)}\exp\bigl(-2\sqrt{(2/d)\ln(1/V)\ln N}\bigr)`$.
5. Section 6 computes the volumes $`V_{i,d}=|S^i_d|`$ through a positive linear operator $`\mathcal T`$ and proves that a strictly positive vector $`\Psi`$ with $`\mathcal T\Psi\ge\lambda\Psi`$ forces $`V_{i,d}\ge c\,\lambda^d`$.
6. Section 7 gives two such vectors, for $`\lambda_0`$ and for $`\lambda_1`$, and explains exactly which finite list of exact rational inequalities proves $`\mathcal T\Psi\ge\lambda\Psi`$.
7. Section 8 assembles the theorems. The block dimension $`d`$ is fixed first, then $`N\to\infty`$, and only afterwards $`d\to\infty`$.

### 0.2 What is not claimed

* **No upper bound.** Nothing here bounds $`r_3(N)`$ from above, and nothing here determines the true order of $`r_3(N)`$.
* **No asymptotic formula and no $`\Theta`$-statement.** Erdős Problem 142 asks for an asymptotic formula for the corresponding quantity $`r_k(N)`$. A one-sided lower bound for $`k=3`$ does not address it.
* **No effective threshold.** The number $`N_0(C)`$ in (0.3) is not computed. The proof fixes a block dimension $`d`$, lets $`N\to\infty`$, and then lets $`d`$ grow; the constants of Lemma B and of the transfer deteriorate with $`d`$, and no estimate uniform in $`d`$ is proved. The threshold implicit in the proof is astronomically large already for $`d=3`$. With the constants of Proposition 8.1(b) ($`C_*=8^3`$) and type $`A`$, condition (i) in the proof of Theorem 5.1 alone needs $`\ln N\ge1.81\cdot10^8`$. The requirement that the final bracket of Step 8 of that proof be at least $`1`$ needs $`\ln N`$ of the rough order $`\exp(8C_*/V_{A,3})`$, where $`8C_*/V_{A,3}>30000`$; this is an order of magnitude, not a computed threshold. So (0.3) is not a statement about any range of $`N`$ in which one could compute.
* **No growing-dimension endpoint.** We prove nothing for a block dimension that grows with $`N`$. In particular we do not prove a bound with an explicit lower-order term at the true growth rate of the block volumes.
* **No algorithm.** No statement is made about constructing such sets deterministically or efficiently.
* **No optimality.** We do not claim that these parameters, or this family of blocks, are optimal. Remark 8.4 brackets the growth rate of this one profile and says nothing about other profiles.
* **No priority.** See Section 9.
* **No other variant.** Variants of the construction with a different geometry exist in the campaign's files (a third band of first coordinates; tails that are not doubled). They are not treated here and nothing here depends on them.

---

## 1. Notation and elementary facts

**The torus.** $`\mathbb T=\mathbb R/\mathbb Z`$. Every $`x\in\mathbb T`$ has a unique representative in $`[0,1)`$; we write it $`x`$ again, and an inequality such as $`0<x<\tfrac12`$ for a point $`x\in\mathbb T`$ refers to this representative. For $`n\ge 1`$ the torus $`\mathbb T^n`$ carries its Haar probability measure, written $`|\cdot|`$; under the identification of $`\mathbb T^n`$ with $`[0,1)^n`$ (or with $`[-\tfrac12,\tfrac12)^n`$) it is Lebesgue measure. All sets whose measure is taken are Borel sets.

For $`v\in\mathbb T`$ put $`\|v\|_{\mathbb T}=\min_{k\in\mathbb Z}|\tilde v-k|\in[0,\tfrac12]`$, where $`\tilde v`$ is any real representative of $`v`$. For $`V=(V_1,\dots,V_n)\in\mathbb T^n`$ put

```math
\|V\|=\Bigl(\sum_{j=1}^n\|V_j\|_{\mathbb T}^2\Bigr)^{1/2}.
```

This is the Euclidean norm of the representative of $`V`$ in $`[-\tfrac12,\tfrac12)^n`$. We use four facts.

* **(N1)** $`\|v\|_{\mathbb T}\le|\tilde v|`$ for every real representative $`\tilde v`$ of $`v\in\mathbb T`$.
* **(N2)** $`\|kV\|\le|k|\,\|V\|`$ for every integer $`k`$ and every $`V\in\mathbb T^n`$. (Coordinatewise: if $`\tilde v`$ is the representative of $`v`$ in $`[-\tfrac12,\tfrac12)`$, then $`k\tilde v`$ represents $`kv`$, so $`\|kv\|_{\mathbb T}\le|k||\tilde v|=|k|\|v\|_{\mathbb T}`$ by (N1).)
* **(N3)** $`\|V\|^2\le n/4`$ for $`V\in\mathbb T^n`$.
* **(N4)** For every nonzero integer $`k`$ the map $`V\mapsto kV`$ of $`\mathbb T^n`$ preserves Haar measure: $`|\lbrace V: kV\in E\rbrace|=|E|`$ for every Borel set $`E`$. *Proof.* The map is a continuous surjective homomorphism of the compact group $`\mathbb T^n`$. The measure $`\mu(E)=|\lbrace V:kV\in E\rbrace|`$ is a Borel probability measure. It is translation invariant: given $`W`$, choose $`W'`$ with $`kW'=W`$; then $`\lbrace V:kV\in E+W\rbrace=\lbrace V:kV\in E\rbrace+W'`$, which has the same Haar measure as $`\lbrace V:kV\in E\rbrace`$. By uniqueness of Haar measure, $`\mu=|\cdot|`$. $`\square`$

**Torus 3-progressions.** A *torus 3-progression* in a set $`S\subset\mathbb T^n`$ is an ordered triple $`(X_1,X_2,X_3)\in S^3`$ with

```math
X_1+X_3=2X_2\quad\text{in }\mathbb T^n.
```

The middle point is not determined by the endpoints: it may be changed by any point of order two. In particular the definition includes the trivial triples $`X_1=X_2=X_3`$ and the *degenerate* triples with $`X_1=X_3`$ and $`X_2\ne X_1`$ (then $`X_2-X_1`$ is a nonzero point of order two). Every statement below about "every torus 3-progression" includes these triples. They cause no difficulty: the quantity that the argument controls is the endpoint difference $`X_3-X_1`$, and we never divide by two in the torus.

**Ordinary real triples.** A triple $`(a_1,a_2,a_3)\in\mathbb R^3`$ is *ordinary* if $`a_1+a_3=2a_2`$ as real numbers (no reduction modulo one). For an ordinary triple,

```math
a_1^2+a_3^2-2a_2^2=\tfrac12(a_3-a_1)^2, \tag{1.1}
```

```math
|a_j-a_k|\le|a_3-a_1|\qquad(j,k\in\lbrace 1,2,3\rbrace). \tag{1.2}
```

Indeed $`a_2=(a_1+a_3)/2`$ gives $`a_1^2+a_3^2-\tfrac12(a_1+a_3)^2=\tfrac12(a_3-a_1)^2`$, and $`a_2-a_1=a_3-a_2=\tfrac12(a_3-a_1)`$.

**Jensen defect.** For a real function $`E`$ and a triple $`(X_1,X_2,X_3)`$ of points of its domain,

```math
\Delta E=\Delta E(X_1,X_2,X_3)=E(X_1)+E(X_3)-2E(X_2). \tag{1.3}
```

**Lemma 1.1 (rectification).** Let $`\alpha\in\mathbb R`$ and let $`a_1,a_2,a_3\in(\alpha,\alpha+\tfrac12)`$ satisfy $`a_1+a_3-2a_2\in\mathbb Z`$. Then $`(a_1,a_2,a_3)`$ is ordinary.

*Proof.* $`a_1+a_3-2a_2`$ lies in the open interval $`\bigl(2\alpha-2(\alpha+\tfrac12),\,2(\alpha+\tfrac12)-2\alpha\bigr)=(-1,1)`$, and the only integer there is $`0`$. $`\square`$

---

## 2. The blocks

### 2.1 Parameters

There are two *types*, $`A`$ and $`B`$. The index $`i`$ always denotes a type. The parameters are the rational numbers

```math
t_A=-\frac{187}{1000},\qquad a_A=\frac{299}{250},\qquad t_B=-\frac{2323}{10000},\qquad a_B=\frac{178}{125}, \tag{2.1}
```

and the functions

```math
f_i(x)=t_i+a_ix,\qquad h_i(u)=2f_i(u)=2t_i+2a_iu,\qquad g_A(x)=0,\qquad g_B(x)=\max\Bigl(0,\ \frac1{42}-\frac{9}{50}\,x\Bigr). \tag{2.2}
```

We call $`f_i`$ the *clip* of type $`i`$ (it is affine), $`g_i`$ the *gate* of type $`i`$ (type $`A`$ has no gate, $`g_A=0`$), and $`h_i`$ the *lift offset*.

### 2.2 The recursive definition

**Definition 2.1.** For each type $`i\in\lbrace A,B\rbrace`$ we define sets $`S^i_d\subset\mathbb T^d`$ for all integers $`d\ge 1`$ (the *blocks*) and sets $`G^i_d(u)\subset\mathbb T^{d-1}`$ for all integers $`d\ge2`$ and all real $`u`$ with $`0<u<\tfrac14`$ (the *angular sets*), by recursion on $`d`$.

*(a) Seeds.* For both types,

```math
S^i_1=(0,\tfrac12)\subset\mathbb T,\qquad S^i_2=(0,\tfrac12)^2\subset\mathbb T^2,\qquad G^i_2(u)=\varnothing .
```

*(b) Angular sets, $`d\ge3`$.* Write a point of $`\mathbb T^{d-1}`$ as $`(\bar s,z)`$ with $`\bar s\in\mathbb T`$ and $`z\in\mathbb T^{d-2}`$. The point $`(\bar s,z)`$ belongs to $`G^i_d(u)`$ if and only if $`\bar s`$ has a real representative $`s`$ with

```math
h_i(u)<s<h_i(u)+\tfrac12 \tag{2.3}
```

and one of the following two conditions holds:

* **(F) free branch:** $`s<2g_i(u)`$ and $`z\in S^A_{d-2}`$;
* **(C) continuation branch:** $`2g_i(u)<s<\tfrac12`$ and $`z\in G^B_{d-1}(s/2)`$.

The representative $`s`$ in (2.3) is unique when it exists, because the window in (2.3) has length $`\tfrac12<1`$. It is called the *signed lift* of $`\bar s`$ (at $`u`$, for type $`i`$). It may be negative. In branch (C) one has $`0\le 2g_i(u)<s<\tfrac12`$, so the parameter $`s/2`$ lies in $`(0,\tfrac14)`$ and $`G^B_{d-1}(s/2)`$ is defined.

*(c) Blocks, $`d\ge 3`$.* Write a point of $`\mathbb T^d`$ as $`(x,y)`$ with $`x\in\mathbb T`$ and $`y\in\mathbb T^{d-1}`$, and write $`y_1`$ for the first coordinate of $`y`$. The point $`(x,y)`$ belongs to $`S^i_d`$ if and only if one of the following two conditions holds:

* **(L) lower branch:** $`0<x<\tfrac12`$, $`y\in S^B_{d-1}`$, and $`g_i(x)<y_1<\tfrac12+f_i(x)`$;
* **(U) upper branch:** $`\tfrac12<x<\tfrac34`$ and $`2y\in G^i_d(x-\tfrac12)`$, where $`2y`$ is the double of $`y`$ in the group $`\mathbb T^{d-1}`$.

For all other $`x`$ the fibre over $`x`$ is empty.

The recursion is well founded: $`G^i_d`$ uses $`S^A_{d-2}`$ and $`G^B_{d-1}`$, and $`S^i_d`$ uses $`S^B_{d-1}`$ and $`G^i_d`$. In (L) the inequality on $`y_1`$ is an inequality between real numbers: by induction on $`d`$, the first coordinate of every point of every block $`S^i_d`$ has its representative in $`(0,\tfrac34)`$ (in $`(0,\tfrac12)`$ for the seeds), and $`y_1`$ denotes that representative. For every $`d\ge1`$ we call a point of $`S^i_d`$ a *lower point* if its first coordinate is smaller than $`\tfrac12`$ and an *upper point* if it is larger than $`\tfrac12`$; all points of the seeds are lower points, and for an upper point $`(x,y)`$ we write $`x=\tfrac12+u`$ with $`0<u<\tfrac14`$.

**Which type each child has.**

| node | child used | type of the child |
|---|---|---|
| block $`S^i_d`$, lower branch (L) | block $`S^B_{d-1}`$ | always $`B`$ |
| block $`S^i_d`$, upper branch (U) | angular set $`G^i_d(u)`$, through doubling | the same type $`i`$ |
| angular set $`G^i_d(u)`$, free branch (F) | block $`S^A_{d-2}`$ | always $`A`$ |
| angular set $`G^i_d(u)`$, continuation branch (C) | angular set $`G^B_{d-1}(s/2)`$ | always $`B`$ |

The two types use the same seeds and the same bands $`(0,\tfrac12)`$ and $`(\tfrac12,\tfrac34)`$ of the first coordinate. They differ only in their clip $`f_i`$ and gate $`g_i`$.

### 2.3 The properties of the parameters that the proofs use

We list every property of the numbers (2.1), (2.2) that is used later, with its verification.

* **(P1)** $`f_i`$ is affine with slope $`a_i>0`$. Hence $`h_i`$ is affine, and for real $`x_1,x_3`$ with $`x_1+x_3=2u`$ one has $`f_i(x_1)+f_i(x_3)=2f_i(u)=h_i(u)`$. *(By inspection of (2.2).)*
* **(P2)** $`g_i`$ is convex, nonnegative, nonincreasing, and Lipschitz with constant $`\gamma_i`$, where $`\gamma_A=0`$ and $`\gamma_B=\tfrac{9}{50}`$. Moreover $`0\le g_B\le\tfrac1{42}`$, and $`g_B(x)=0`$ exactly when $`x\ge\tfrac{25}{189}`$. *(The function $`g_B`$ is the maximum of the two affine functions $`0`$ and $`\tfrac1{42}-\tfrac9{50}x`$, and $`\tfrac1{42}\big/\tfrac{9}{50}=\tfrac{50}{378}=\tfrac{25}{189}`$.)*
* **(P3)** For $`0\le u\le\tfrac14`$: $`h_A(u)=-\tfrac{187}{500}+\tfrac{299}{125}u`$ increases from $`-\tfrac{187}{500}`$ to $`\tfrac{28}{125}`$, and $`h_B(u)=-\tfrac{2323}{5000}+\tfrac{356}{125}u`$ increases from $`-\tfrac{2323}{5000}`$ to $`\tfrac{1237}{5000}`$. In particular $`-\tfrac12<h_i(u)<\tfrac14`$ on $`[0,\tfrac14]`$. *($`-\tfrac{187}{500}+\tfrac{299}{500}=\tfrac{112}{500}=\tfrac{28}{125}`$; $`-\tfrac{2323}{5000}+\tfrac{3560}{5000}=\tfrac{1237}{5000}`$; $`\tfrac{1237}{5000}<\tfrac{1250}{5000}`$; $`-\tfrac{2323}{5000}>-\tfrac{2500}{5000}`$.)*
* **(P4)** For $`0\le x\le\tfrac12`$: $`\tfrac12+f_A(x)=\tfrac{313}{1000}+\tfrac{299}{250}x`$ increases from $`\tfrac{313}{1000}`$ to $`\tfrac{911}{1000}`$, and $`\tfrac12+f_B(x)=\tfrac{2677}{10000}+\tfrac{178}{125}x`$ increases from $`\tfrac{2677}{10000}`$ to $`\tfrac{9797}{10000}`$. Consequently, for both types and all $`0\le x\le\tfrac12`$,
```math
g_i(x)\ \le\ \frac1{42}\ <\ \frac{2677}{10000}\ \le\ \frac12+f_i(x). \tag{2.4}
```
*($`\tfrac{313}{1000}+\tfrac{598}{1000}=\tfrac{911}{1000}`$; $`\tfrac{2677}{10000}+\tfrac{7120}{10000}=\tfrac{9797}{10000}`$; $`42\cdot2677=112434>10000`$; $`\tfrac{313}{1000}=\tfrac{3130}{10000}\ge\tfrac{2677}{10000}`$.)*
* **(P5)** $`4a_i^2+1\le 10`$ for both types. *($`4a_A^2+1=\tfrac{105026}{15625}<7`$ and $`4a_B^2+1=\tfrac{142361}{15625}<10`$.)*
* **(P6)** $`(2a_i+2\gamma_i)^2+1\le 12`$ for both types. *($`2a_A+2\gamma_A=\tfrac{299}{125}`$ and $`(\tfrac{299}{125})^2+1=\tfrac{105026}{15625}<7`$; $`2a_B+2\gamma_B=\tfrac{356}{125}+\tfrac{45}{125}=\tfrac{401}{125}`$ and $`(\tfrac{401}{125})^2+1=\tfrac{176426}{15625}<12`$.)*

Lemma A (Section 3) uses (P1) and (P2) only. Lemma B (Section 4) uses (P1), (P2), (P5), (P6) and Lemma A. The transfer (Section 5) uses Lemma B only. So the geometric part of the argument uses no relation between the two types and no special feature of the numbers (2.1) beyond (P5) and (P6), which only influence the size of constants. The specific numbers matter for the growth rate of the volumes (Sections 6 and 7), where (P2), (P3), (P4) and further explicit inequalities are used; these are stated and verified where they occur (Table 6.1, Lemma 6.4, Table 7.1).

### 2.4 The blocks are open sets

For $`d\ge 2`$ put

```math
\Gamma^i_d=\bigl\lbrace (u,Y):\ 0<u<\tfrac14,\ Y\in G^i_d(u)\bigr\rbrace\ \subset\ (0,\tfrac14)\times\mathbb T^{d-1}. \tag{2.5}
```

**Lemma 2.2.** For both types, $`S^i_d`$ is an open subset of $`\mathbb T^d`$ for every $`d\ge1`$, and $`\Gamma^i_d`$ is an open subset of $`(0,\tfrac14)\times\mathbb T^{d-1}`$ for every $`d\ge2`$. In particular all these sets, and all sets $`G^i_d(u)`$, are Borel sets.

*Proof.* **[supplied]** Let $`\tau:\mathbb T\setminus\lbrace 0\rbrace\to(0,1)`$ be the representative map; it is a homeomorphism. The seeds are open and $`\Gamma^i_2=\varnothing`$. Let $`d\ge 3`$ and assume the claim for smaller dimensions. The set $`W_i`$ of all $`(u,\bar s)\in(0,\tfrac14)\times\mathbb T`$ such that $`\bar s-h_i(u)\ne0`$ in $`\mathbb T`$ and $`\tau(\bar s-h_i(u))<\tfrac12`$ is open, and on it the signed lift $`s=h_i(u)+\tau(\bar s-h_i(u))`$ is a continuous function of $`(u,\bar s)`$. The set $`\Gamma^i_d`$ is the union of the set of $`(u,\bar s,z)`$ with $`(u,\bar s)\in W_i`$, $`s<2g_i(u)`$, $`z\in S^A_{d-2}`$ and the set of $`(u,\bar s,z)`$ with $`(u,\bar s)\in W_i`$, $`2g_i(u)<s<\tfrac12`$, $`(s/2,z)\in\Gamma^B_{d-1}`$. Each is defined by strict inequalities between continuous functions and by membership of a continuous image point in an open set; so each is open. For the block: the first coordinate of a point of $`S^B_{d-1}`$ avoids $`0\in\mathbb T`$, so $`y\mapsto y_1=\tau(\text{first coordinate of }y)`$ is continuous on the open set $`S^B_{d-1}`$; hence the lower part $`\lbrace (x,y):0<x<\tfrac12,\ y\in S^B_{d-1},\ g_i(x)<y_1<\tfrac12+f_i(x)\rbrace`$ is open. The upper part $`\lbrace (x,y):\tfrac12<x<\tfrac34,\ (x-\tfrac12,2y)\in\Gamma^i_d\rbrace`$ is the preimage of the open set $`\Gamma^i_d`$ under a continuous map, hence open. $`\square`$

---

## 3. Lemma A: no upward carry

**Lemma 3.1 (Lemma A, angular exclusion).** Let $`i\in\lbrace A,B\rbrace`$, let $`d\ge 2`$ and let $`0<u<\tfrac14`$. Let $`(x_1,y)`$ and $`(x_3,y')`$ be two lower points of $`S^i_d`$ (so $`0<x_1,x_3<\tfrac12`$) with $`x_1+x_3=2u`$. Then

```math
y+y'\notin G^i_d(u).
```

*Proof.* **[supplied]** (The source notes prove the case of one type without gate and describe the changes for a gate and for two types separately; the note for this profile gives the combined argument in three sentences. The induction is written out here.) We argue by induction on $`d`$, for both types at once. For $`d=2`$ the set $`G^i_2(u)`$ is empty. Let $`d\ge 3`$ and assume the statement for type $`B`$ in dimension $`d-1`$.

By (L), the points $`y,y'`$ lie in $`S^B_{d-1}`$, and their first coordinates $`b_1,b_3`$ (representatives in $`(0,\tfrac34)`$) satisfy

```math
g_i(x_1)<b_1<\tfrac12+f_i(x_1),\qquad g_i(x_3)<b_3<\tfrac12+f_i(x_3).
```

Add the two lines. By (P1), $`f_i(x_1)+f_i(x_3)=h_i(u)`$. By (P2), $`g_i`$ is convex, so $`g_i(x_1)+g_i(x_3)\ge 2g_i\bigl(\tfrac{x_1+x_3}2\bigr)=2g_i(u)`$. Hence

```math
2g_i(u)\ <\ b_1+b_3\ <\ 1+h_i(u). \tag{3.1}
```

Suppose, for contradiction, that $`y+y'\in G^i_d(u)`$. Write $`y+y'=(\bar s,z)`$ and let $`s`$ be the signed lift of $`\bar s`$, so $`h_i(u)<s<h_i(u)+\tfrac12`$. The first coordinate of $`y+y'`$ is the class of $`b_1+b_3`$ modulo one, so

```math
k:=b_1+b_3-s\ \in\ \mathbb Z .
```

From (3.1) and $`s>h_i(u)`$ we get $`b_1+b_3<1+h_i(u)<1+s`$, that is, $`k<1`$.

*Free branch.* If (F) holds, then $`s<2g_i(u)<b_1+b_3`$ by (3.1), so $`k>0`$. No integer satisfies $`0<k<1`$. Contradiction. (The tail $`z`$ plays no role here; this is why the free branch may use a block of any type.)

*Continuation branch.* If (C) holds, then $`s<\tfrac12`$ and, by (3.1) and $`g_i\ge0`$, $`b_1+b_3>0`$; so $`k>-\tfrac12`$. Together with $`k<1`$ this gives $`k=0`$, that is,

```math
b_1+b_3=s\in(0,\tfrac12).
```

Since $`b_1,b_3>0`$, both are smaller than $`\tfrac12`$. Hence $`y=(b_1,\eta)`$ and $`y'=(b_3,\eta')`$ are lower points of $`S^B_{d-1}`$ whose first coordinates sum to $`2\cdot\tfrac s2`$, with $`0<\tfrac s2<\tfrac14`$. The tail of $`y+y'`$ is $`z=\eta+\eta'`$, and (C) requires $`z\in G^B_{d-1}(s/2)`$. By the induction hypothesis (type $`B`$, dimension $`d-1`$, parameter $`s/2`$), $`\eta+\eta'\notin G^B_{d-1}(s/2)`$. Contradiction. $`\square`$

**Corollary 3.2 (no upward carry).** Let $`d\ge1`$, let $`i\in\lbrace A,B\rbrace`$, and let $`(X_1,X_2,X_3)`$ be a torus 3-progression in $`S^i_d`$ with first coordinates $`x_1,x_2,x_3`$ (representatives in $`(0,\tfrac34)`$). Then the integer $`k=x_1+x_3-2x_2`$ equals $`0`$ or $`1`$.

*Proof.* The number $`k`$ is an integer because $`X_1+X_3=2X_2`$ in $`\mathbb T^d`$, and $`-\tfrac32<k<\tfrac32`$ because the three representatives lie in $`(0,\tfrac34)`$. So $`k\in\lbrace -1,0,1\rbrace`$. For $`d\le 2`$ the representatives lie in $`(0,\tfrac12)`$, hence $`-1<k<1`$ and $`k=0`$. Let $`d\ge3`$ and suppose $`k=-1`$. Then $`2x_2=x_1+x_3+1>1`$, so $`x_2>\tfrac12`$: the point $`X_2=(x_2,y_2)`$ is an upper point, $`x_2=\tfrac12+u`$ with $`0<u<\tfrac14`$, and $`x_1+x_3=2x_2-1=2u<\tfrac12`$. As $`x_1,x_3>0`$, both are smaller than $`\tfrac12`$, so $`X_1=(x_1,y)`$ and $`X_3=(x_3,y')`$ are lower points. The last $`d-1`$ coordinates of the relation $`X_1+X_3=2X_2`$ read $`y+y'=2y_2`$ in $`\mathbb T^{d-1}`$, and $`2y_2\in G^i_d(u)`$ by (U). So $`y+y'\in G^i_d(u)`$, which contradicts Lemma 3.1. $`\square`$

The case $`k=-1`$ is the *upward carry* ($`x_1+x_3=2x_2-1`$); it never occurs. The case $`k=+1`$ is the *downward carry* ($`x_1+x_3=2x_2+1`$); it does occur, and Section 4 deals with it.

---

## 4. Lemma B: a coercive energy on a trimmed block

This section is at fixed dimension. For each $`d`$, each type and each small $`\rho>0`$ we remove from the block a set of volume at most $`12\rho`$ and construct on the remainder a bounded function (an "energy") whose Jensen defect (1.3) on every torus 3-progression is bounded below by a fixed positive multiple of the squared norm of the endpoint displacement, after multiplication by a fixed power of two. The constants depend on $`d`$; the multiple and the power of two do not depend on $`\rho`$.

**[supplied]** The source notes contain this argument for one type without gate as two dense paragraphs, a one-paragraph change for the gate, and a few sentences for two types; two reviews in the packet expand the single-type case and the gated single-type case. The whole of Section 4 (the explicit constants, the simultaneous induction for both types with the gate, and the volume bound) was written out for this manuscript.

### 4.1 Statement

**Definition 4.1.** Let $`d\ge 2`$, $`i\in\lbrace A,B\rbrace`$, and let $`\Gamma'\subset\Gamma^i_d`$ (see (2.5)). An *admissible triple* in $`\Gamma'`$ is a triple of points $`(u_1,Y_1),(u_2,Y_2),(u_3,Y_3)`$ of $`\Gamma'`$ such that $`(u_1,u_2,u_3)`$ is an ordinary real triple and $`(Y_1,Y_2,Y_3)`$ satisfies $`Y_1+Y_3=2Y_2`$ in $`\mathbb T^{d-1}`$.

Define integers $`M_d`$ $`(d\ge1)`$ and $`M^G_d`$ $`(d\ge2)`$ by

```math
M_1=M_2=1,\quad M^G_2=1;\qquad M^G_d=\max(M_{d-2},M^G_{d-1}),\quad M_d=\max(M_{d-1},\,2M^G_d)\quad(d\ge3). \tag{4.1}
```

All of them are powers of two. Hence in each maximum the smaller number divides the larger, and $`M_{d-2}\mid M^G_d`$, $`M^G_{d-1}\mid M^G_d`$, $`M_{d-1}\mid M_d`$, $`2M^G_d\mid M_d`$. Define positive rationals $`c_d`$ $`(d\ge 1)`$ and $`c^G_d`$ $`(d\ge2)`$ by $`c_1=c_2=\tfrac12`$, $`c^G_2=1`$ and, for $`d\ge3`$,

```math
c^G_d=\min\Bigl\lbrace \frac4d,\ \frac1{1+10(M^G_d)^2},\ c_{d-2}\Bigl(\frac{M_{d-2}}{M^G_d}\Bigr)^2,\ c^G_{d-1}\Bigl(\frac{M^G_{d-1}}{M^G_d}\Bigr)^2\Bigr\rbrace, \tag{4.2}
```

```math
c_d=\min\Bigl\lbrace \frac4d,\ \frac1{M_d^2},\ c_{d-1}\Bigl(\frac{M_{d-1}}{M_d}\Bigr)^2,\ c^G_d\Bigl(\frac{2M^G_d}{M_d}\Bigr)^2\Bigr\rbrace. \tag{4.3}
```

(For example $`M_3=M_4=2`$, $`M_5=4`$, $`c_3=c_4=\tfrac1{11}`$, $`c_5=\tfrac1{44}`$.) Finally, for $`0<\rho\le\tfrac12`$ define numbers $`R_d=R_d(\rho)`$ $`(d\ge1)`$, $`R^G_d=R^G_d(\rho)`$ $`(d\ge 2)`$ and, for $`d\ge 3`$, weights $`L_d=L_d(\rho)`$, $`L'_d=L'_d(\rho)`$ by $`R_1=\tfrac14`$, $`R_2=\tfrac12`$, $`R^G_2=0`$ and

```math
r^G_d=\max(R_{d-2},R^G_{d-1}),\qquad L_d=\frac{6(1+2r^G_d)}{\rho^2},\qquad R^G_d=\frac5{16}L_d+r^G_d, \tag{4.4}
```

```math
r_d=\max(R_{d-1},R^G_d),\qquad L'_d=\frac{1+2r_d}{2\rho^2},\qquad R_d=\frac9{16}L'_d+r_d. \tag{4.5}
```

Since $`\rho\le\tfrac12`$, we have $`L_d\ge 24`$ and $`L'_d\ge 2`$.

**Lemma 4.2 (Lemma B).** Let $`0<\rho\le\tfrac12`$. For every $`d\ge1`$ and every type $`i`$ there are an open set $`S^{i,\rho}_d\subset S^i_d`$ and a continuous function $`\mathcal E^{i,\rho}_d:S^{i,\rho}_d\to[0,R_d(\rho)]`$, and for every $`d\ge 2`$ and every type $`i`$ there are an open set $`\Gamma^{i,\rho}_d\subset\Gamma^i_d`$ and a continuous function $`\mathcal F^{i,\rho}_d:\Gamma^{i,\rho}_d\to[0,R^G_d(\rho)]`$, with the following properties.

* **(B1) volume.** $`|S^i_d\setminus S^{i,\rho}_d|\le 12\rho`$.
* **(B2) range.** $`R_d(\rho)\le 8^d\rho^{-2(d-1)}`$.
* **(B3) coercivity.** For every torus 3-progression $`(X_1,X_2,X_3)`$ in $`S^{i,\rho}_d`$,
```math
\Delta\mathcal E^{i,\rho}_d\ \ge\ c_d\,\bigl\|M_d(X_3-X_1)\bigr\|^2 .
```
* **(G1) volume.** With $`G^{i,\rho}_d(u)=\lbrace Y:(u,Y)\in\Gamma^{i,\rho}_d\rbrace`$, one has $`\int_0^{1/4}\bigl|G^i_d(u)\setminus G^{i,\rho}_d(u)\bigr|\,du\le 4\rho`$.
* **(G2) range.** $`R^G_d(\rho)\le 8^d\rho^{-2(d-2)}`$.
* **(G3) coercivity.** For every admissible triple $`(u_j,Y_j)_{j=1,2,3}`$ in $`\Gamma^{i,\rho}_d`$,
```math
\Delta\mathcal F^{i,\rho}_d\ \ge\ c^G_d\Bigl(|u_3-u_1|^2+\bigl\|M^G_d(Y_3-Y_1)\bigr\|^2\Bigr).
```

The integers $`M_d,M^G_d`$ and the numbers $`c_d,c^G_d>0`$ are those of (4.1) to (4.3). They do not depend on $`\rho`$ or on the type.

In (B3) and (G3) the triples are arbitrary torus 3-progressions, respectively arbitrary admissible triples, including trivial and degenerate ones.

The term $`|u_3-u_1|^2`$ on the right of (G3) is proved but not used later. The two places where (G3) is applied, Step 4 of Section 4.4 and the case "all three points upper" of Section 4.5, keep only the second term. We keep the first term because the proof gives it at no extra cost.

### 4.2 The trimmed sets and the energies

**[supplied]** Fix $`0<\rho\le\tfrac12`$. We suppress $`\rho`$ from the notation of the energies.

*Seeds.* For $`d\in\lbrace 1,2\rbrace`$ put $`S^{i,\rho}_d=S^i_d=(0,\tfrac12)^d`$ and $`\mathcal E^i_d(X)=\sum_{j=1}^dx_j^2`$, where $`x_j\in(0,\tfrac12)`$ are the representatives of the coordinates of $`X`$. Put $`\Gamma^{i,\rho}_2=\varnothing`$.

*Angular sets, $`d\ge3`$.* For $`(u,Y)\in\Gamma^i_d`$ write $`Y=(\bar s,z)`$, let $`s`$ be the signed lift of $`\bar s`$, and put

```math
p=s-h_i(u)\in(0,\tfrac12),\qquad \sigma=s-2g_i(u). \tag{4.6}
```

The point lies in the free branch exactly when $`\sigma<0`$ and in the continuation branch exactly when $`\sigma>0`$ (and $`s<\tfrac12`$). The trimmed set $`\Gamma^{i,\rho}_d`$ consists of the points $`(u,Y)\in\Gamma^i_d`$ that satisfy one of

* **(F$`_\rho`$)** $`\sigma<-\rho`$ and $`z\in S^{A,\rho}_{d-2}`$; then $`\ \mathcal F^i_d(u,Y)=L_d\,(u^2+p^2)+\mathcal E^A_{d-2}(z)`$;
* **(C$`_\rho`$)** $`\sigma>\rho`$ and $`(s/2,z)\in\Gamma^{B,\rho}_{d-1}`$; then $`\ \mathcal F^i_d(u,Y)=L_d\,(u^2+p^2)+\mathcal F^B_{d-1}(s/2,z)`$.

*Blocks, $`d\ge 3`$.* The trimmed set $`S^{i,\rho}_d`$ consists of the points $`(x,y)\in S^i_d`$ that satisfy one of

* **(L$`_\rho`$)** $`x<\tfrac12-\rho`$ and $`y\in S^{B,\rho}_{d-1}`$; then $`\ \mathcal E^i_d(x,y)=L'_d\,x^2+\mathcal E^B_{d-1}(y)`$;
* **(U$`_\rho`$)** $`x>\tfrac12+\rho`$ and $`(x-\tfrac12,2y)\in\Gamma^{i,\rho}_d`$; then $`\ \mathcal E^i_d(x,y)=L'_d\,x^2+\mathcal F^i_d(x-\tfrac12,2y)`$.

Here $`x\in(0,\tfrac34)`$ is the representative of the first coordinate.

*Openness, continuity, ranges.* The sets $`\Gamma^{i,\rho}_d`$ and $`S^{i,\rho}_d`$ are open by the proof of Lemma 2.2, with the same continuous maps and the additional strict inequalities. Each is the disjoint union of two open pieces (the two branches), and on each piece the energy is a sum of a polynomial in continuous functions and of a continuous function of a continuous map; so the energies are continuous, by induction. Since $`0<u<\tfrac14`$ and $`0<p<\tfrac12`$ we have $`0\le u^2+p^2<\tfrac1{16}+\tfrac14=\tfrac5{16}`$, and since $`0<x<\tfrac34`$ we have $`0\le x^2<\tfrac9{16}`$. The energies of the seeds are at most $`\tfrac d4`$. By induction and (4.4), (4.5),

```math
0\le\mathcal F^i_d\le\tfrac5{16}L_d+r^G_d=R^G_d,\qquad 0\le\mathcal E^i_d\le\tfrac9{16}L'_d+r_d=R_d .
```

It remains to prove (B1) to (B3) and (G1) to (G3). We prove the coercivity statements by induction on $`d`$ in the order

```math
\text{(B3) for } d=1,2;\qquad\text{then, for } d=3,4,\dots:\ \text{(G3) for } d \text{ (both types), then (B3) for } d \text{ (both types).}
```

Statement (G3) for $`d=2`$ is empty because $`\Gamma^{i,\rho}_2=\varnothing`$.

### 4.3 Coercivity for the seeds

Let $`d\in\lbrace 1,2\rbrace`$ and let $`(X_1,X_2,X_3)`$ be a torus 3-progression in $`(0,\tfrac12)^d`$. For each coordinate $`j`$ the representatives $`x_{1j},x_{2j},x_{3j}\in(0,\tfrac12)`$ satisfy $`x_{1j}+x_{3j}-2x_{2j}\in\mathbb Z`$, so they form an ordinary triple by Lemma 1.1. By (1.1) and (N1),

```math
\Delta\mathcal E^i_d=\tfrac12\sum_j(x_{3j}-x_{1j})^2\ \ge\ \tfrac12\|X_3-X_1\|^2=c_d\,\|M_d(X_3-X_1)\|^2 .
```

### 4.4 Coercivity for the angular sets: proof of (G3) for $`d\ge3`$

**[supplied]** Assume (B3) for type $`A`$ in dimension $`d-2`$ and (G3) for type $`B`$ in dimension $`d-1`$. Let $`(u_j,Y_j)_{j=1,2,3}`$ be an admissible triple in $`\Gamma^{i,\rho}_d`$. Write $`Y_j=(\bar s_j,z_j)`$, let $`s_j`$ be the signed lifts, and define $`p_j,\sigma_j`$ by (4.6). Write $`M=M^G_d`$.

**Step 1: rectification.** From $`Y_1+Y_3=2Y_2`$ we get $`\bar s_1+\bar s_3=2\bar s_2`$ in $`\mathbb T`$, hence $`s_1+s_3-2s_2\in\mathbb Z`$, and $`z_1+z_3=2z_2`$ in $`\mathbb T^{d-2}`$. Since $`h_i`$ is affine (P1) and $`(u_1,u_2,u_3)`$ is ordinary, $`h_i(u_1)+h_i(u_3)-2h_i(u_2)=0`$. Therefore $`p_1+p_3-2p_2\in\mathbb Z`$. As $`p_j\in(0,\tfrac12)`$, Lemma 1.1 shows that $`(p_1,p_2,p_3)`$ is ordinary. Consequently $`(s_1,s_2,s_3)=(h_i(u_j)+p_j)_j`$ is ordinary too. By (1.1),

```math
\Delta\bigl(u^2+p^2\bigr)=\tfrac12\,Q,\qquad Q:=(u_3-u_1)^2+(p_3-p_1)^2 . \tag{4.7}
```

**Step 2: the right side of (G3).** By (P1), $`s_3-s_1=2a_i(u_3-u_1)+(p_3-p_1)`$, so by the Cauchy-Schwarz inequality and (P5), $`|s_3-s_1|^2\le(4a_i^2+1)\,Q\le 10\,Q`$. The real number $`M(s_3-s_1)`$ represents $`M(\bar s_3-\bar s_1)`$, so by (N1), $`\|M(\bar s_3-\bar s_1)\|_{\mathbb T}^2\le 10M^2Q`$. Hence

```math
|u_3-u_1|^2+\|M(Y_3-Y_1)\|^2\ \le\ (1+10M^2)\,Q+\|M(z_3-z_1)\|^2 . \tag{4.8}
```

**Step 3: all three points in the free branch (F$`_\rho`$).** Then $`(z_1,z_2,z_3)`$ is a torus 3-progression in $`S^{A,\rho}_{d-2}`$. By (B3) for type $`A`$ in dimension $`d-2`$, by (N2) with the integer $`M/M_{d-2}`$, and by (4.2),

```math
\Delta\mathcal E^A_{d-2}(z_1,z_2,z_3)\ \ge\ c_{d-2}\|M_{d-2}(z_3-z_1)\|^2\ \ge\ c_{d-2}\Bigl(\frac{M_{d-2}}{M}\Bigr)^2\|M(z_3-z_1)\|^2\ \ge\ c^G_d\,\|M(z_3-z_1)\|^2 .
```

By (4.7), $`L_d\ge2`$ and $`c^G_d(1+10M^2)\le1`$,

```math
\Delta\mathcal F^i_d=\tfrac12L_dQ+\Delta\mathcal E^A_{d-2}\ \ge\ c^G_d(1+10M^2)Q+c^G_d\|M(z_3-z_1)\|^2 ,
```

and (G3) follows from (4.8).

**Step 4: all three points in the continuation branch (C$`_\rho`$).** Then the three points $`(s_j/2,z_j)`$ lie in $`\Gamma^{B,\rho}_{d-1}`$; the triple $`(s_1/2,s_2/2,s_3/2)`$ is ordinary by Step 1, and $`z_1+z_3=2z_2`$. So this is an admissible triple in $`\Gamma^{B,\rho}_{d-1}`$, and (G3) for type $`B`$ in dimension $`d-1`$, (N2) and (4.2) give

```math
\Delta\mathcal F^B_{d-1}\ \ge\ c^G_{d-1}\|M^G_{d-1}(z_3-z_1)\|^2\ \ge\ c^G_{d-1}\Bigl(\frac{M^G_{d-1}}{M}\Bigr)^2\|M(z_3-z_1)\|^2\ \ge\ c^G_d\,\|M(z_3-z_1)\|^2 .
```

The conclusion is as in Step 3. (For $`d=3`$ this case does not occur, because $`\Gamma^{B,\rho}_2=\varnothing`$.)

**Step 5: the gate seam, that is, both branches occur among the three points.** Points of (F$`_\rho`$) have $`\sigma<-\rho`$ and points of (C$`_\rho`$) have $`\sigma>\rho`$. So there are indices $`j,k`$ with $`\sigma_j<-\rho`$ and $`\sigma_k>\rho`$, and $`|\sigma_k-\sigma_j|>2\rho`$. (The two indices need not be the endpoints: the labels may be free, continuation, free.) By (4.6), $`\sigma=h_i(u)+p-2g_i(u)`$. By (P1) and (P2) this is a Lipschitz function of $`(u,p)`$, with constant $`2a_i+2\gamma_i`$ in $`u`$ and constant $`1`$ in $`p`$. Using (1.2) for the ordinary triples $`(u_j)`$ and $`(p_j)`$, then the Cauchy-Schwarz inequality and (P6),

```math
2\rho<|\sigma_k-\sigma_j|\le(2a_i+2\gamma_i)|u_3-u_1|+|p_3-p_1|\le\sqrt{12\,Q},\qquad\text{so}\qquad Q>\frac{\rho^2}3 .
```

The inner energies (those of $`S^{A}_{d-2}`$ and of $`\Gamma^{B}_{d-1}`$) take values in $`[0,r^G_d]`$, so their contribution to the Jensen defect is at least $`-2r^G_d`$, whatever the branches are. By (4.7) and (4.4),

```math
\Delta\mathcal F^i_d\ \ge\ \tfrac12L_dQ-2r^G_d\ >\ \frac{L_d\rho^2}{6}-2r^G_d=1 .
```

On the other hand $`|u_3-u_1|^2\le\tfrac1{16}`$ and, by (N3), $`\|M(Y_3-Y_1)\|^2\le\tfrac{d-1}4`$; so the bracket on the right of (G3) is at most $`\tfrac d4`$, and $`c^G_d\cdot\tfrac d4\le1`$ by (4.2). This proves (G3) in this case. The kink of the gate $`g_B`$ at $`u=\tfrac{25}{189}`$ needs no attention: the argument used only that $`g_i`$ is Lipschitz, and the rectification in Step 1 does not involve $`g_i`$.

Steps 3, 4 and 5 cover all cases. This proves (G3) for $`d`$ and both types.

### 4.5 Coercivity for the blocks: proof of (B3) for $`d\ge3`$

**[supplied]** Assume (B3) for type $`B`$ in dimension $`d-1`$ and (G3) for type $`i`$ in dimension $`d`$. Let $`(X_1,X_2,X_3)`$ be a torus 3-progression in $`S^{i,\rho}_d`$, $`X_j=(x_j,y_j)`$ with representatives $`x_j\in(0,\tfrac34)`$, and put $`k=x_1+x_3-2x_2`$. From $`X_1+X_3=2X_2`$ we get $`y_1+y_3=2y_2`$ in $`\mathbb T^{d-1}`$. Write $`M=M_d`$. By (N3) and (4.3), the right side of (B3) is at most $`c_d\cdot\tfrac d4\le 1`$. So in the two cases below in which we prove $`\Delta\mathcal E^i_d\ge1`$ (downward carry; mixed branches), (B3) follows. The inner energies (those of $`S^B_{d-1}`$ and of $`\Gamma^i_d`$) take values in $`[0,r_d]`$, so their contribution to the Jensen defect is always at least $`-2r_d`$.

**Case $`k=-1`$ (upward carry).** Impossible by Corollary 3.2, since $`S^{i,\rho}_d\subset S^i_d`$.

**Case $`k=+1`$ (downward carry).** Then $`x_1+x_3=2x_2+1`$, and

```math
\Delta(x^2)=\frac{(x_1+x_3)^2+(x_3-x_1)^2}{2}-2x_2^2=\frac{(2x_2+1)^2-4x_2^2}{2}+\frac{(x_3-x_1)^2}2=2x_2+\frac12+\frac{(x_3-x_1)^2}2\ \ge\ \frac12 .
```

Hence, by (4.5) and $`\rho\le\tfrac12`$,

```math
\Delta\mathcal E^i_d\ \ge\ \frac{L'_d}{2}-2r_d=\frac{1+2r_d}{4\rho^2}-2r_d\ \ge\ 1+2r_d-2r_d=1 .
```

**Case $`k=0`$, mixed branches.** Now $`(x_1,x_2,x_3)`$ is ordinary, so $`\Delta(x^2)=\tfrac12(x_3-x_1)^2`$ by (1.1). Suppose the three points are not all lower and not all upper. Since $`x_2`$ is the midpoint of $`x_1`$ and $`x_3`$, the two endpoints lie on different sides of $`\tfrac12`$; one is smaller than $`\tfrac12-\rho`$ and the other larger than $`\tfrac12+\rho`$. So $`|x_3-x_1|>2\rho`$ and

```math
\Delta\mathcal E^i_d\ >\ L'_d\cdot2\rho^2-2r_d=1 .
```

**Case $`k=0`$, all three points lower (L$`_\rho`$).** Then $`(y_1,y_2,y_3)`$ is a torus 3-progression in $`S^{B,\rho}_{d-1}`$. By (B3) for type $`B`$ in dimension $`d-1`$, (N2) and (4.3),

```math
\Delta\mathcal E^B_{d-1}\ \ge\ c_{d-1}\|M_{d-1}(y_3-y_1)\|^2\ \ge\ c_{d-1}\Bigl(\frac{M_{d-1}}{M}\Bigr)^2\|M(y_3-y_1)\|^2\ \ge\ c_d\,\|M(y_3-y_1)\|^2 .
```

For the first coordinate, $`L'_d\ge 2`$, $`c_dM^2\le 1`$ and (N1) give $`\tfrac12L'_d(x_3-x_1)^2\ge c_dM^2(x_3-x_1)^2\ge c_d\|M(x_3-x_1)\|_{\mathbb T}^2`$. Adding,

```math
\Delta\mathcal E^i_d=\tfrac12L'_d(x_3-x_1)^2+\Delta\mathcal E^B_{d-1}\ \ge\ c_d\,\|M(X_3-X_1)\|^2 .
```

**Case $`k=0`$, all three points upper (U$`_\rho`$).** Put $`u_j=x_j-\tfrac12`$. The triple $`(u_1,u_2,u_3)`$ is ordinary, the points $`(u_j,2y_j)`$ lie in $`\Gamma^{i,\rho}_d`$, and $`2y_1+2y_3=2\cdot(2y_2)`$ in $`\mathbb T^{d-1}`$. So $`(u_j,2y_j)_j`$ is an admissible triple in $`\Gamma^{i,\rho}_d`$, and (G3), (N2) and (4.3) give

```math
\Delta\mathcal F^i_d\ \ge\ c^G_d\,\|M^G_d(2y_3-2y_1)\|^2=c^G_d\,\|2M^G_d(y_3-y_1)\|^2\ \ge\ c^G_d\Bigl(\frac{2M^G_d}{M}\Bigr)^2\|M(y_3-y_1)\|^2\ \ge\ c_d\,\|M(y_3-y_1)\|^2 .
```

The first coordinate is treated as in the previous case. This is where the doubling $`y\mapsto 2y`$ of the upper branch enters the multiplier: $`M_d`$ must be a multiple of $`2M^G_d`$.

All cases are covered. This proves (B3) for $`d`$ and both types, and completes the induction.

### 4.6 The ranges: proof of (B2) and (G2)

**[supplied]** Put $`A_1=A_2=1`$ and $`A_d=8^{d-2}`$ for $`d\ge2`$. We claim that for all $`0<\rho\le\tfrac12`$

```math
R_d(\rho)\le A_d\,\rho^{-2(d-1)}\quad(d\ge1),\qquad R^G_d(\rho)\le A_d\,\rho^{-2(d-2)}\quad(d\ge2). \tag{4.9}
```

For $`d=1,2`$ this holds because $`R_1=\tfrac14`$, $`R_2=\tfrac12\le\rho^{-2}`$ and $`R^G_2=0`$. Let $`d\ge3`$ and assume (4.9) for smaller indices. Since $`\rho\le 1`$ and $`A_{d-2}\le A_{d-1}`$, (4.4) gives $`r^G_d\le A_{d-1}\rho^{-2(d-3)}`$. Since $`1\le A_{d-1}\rho^{-2(d-3)}`$, we get $`L_d\le 18A_{d-1}\rho^{-2(d-2)}`$ and, using $`\rho^2\le\tfrac14`$,

```math
R^G_d\le\Bigl(\frac{5\cdot18}{16}+\frac14\Bigr)A_{d-1}\rho^{-2(d-2)}\le 7A_{d-1}\rho^{-2(d-2)} .
```

Then $`r_d\le 7A_{d-1}\rho^{-2(d-2)}`$, so $`L'_d\le\tfrac{21}2A_{d-1}\rho^{-2(d-1)}`$ and

```math
R_d\le\Bigl(\frac9{16}\cdot\frac{21}2+\frac74\Bigr)A_{d-1}\rho^{-2(d-1)}\le 8A_{d-1}\rho^{-2(d-1)}=A_d\,\rho^{-2(d-1)} .
```

This proves (4.9), and (B2), (G2) follow because $`A_d\le 8^d`$.

### 4.7 The volume of the trim: proof of (B1) and (G1)

**[supplied]** (The sources contain the two recursions for one type without gate, in a review; the form with the gate seam, two types and the uniform bounds is written here.) Write $`\ell_{i,d}=|S^i_d\setminus S^{i,\rho}_d|`$ and $`\ell^G_{i,d}=\int_0^{1/4}|G^i_d(u)\setminus G^{i,\rho}_d(u)|\,du`$. For the seeds $`\ell_{i,1}=\ell_{i,2}=0`$ and $`\ell^G_{i,2}=0`$. We prove by induction that $`\ell_{i,d}\le12\rho`$ and $`\ell^G_{i,d}\le 4\rho`$. All measures are computed with Fubini's theorem for the open sets of Lemma 2.2.

*Angular sets.* Fix $`d\ge 3`$ and $`u\in(0,\tfrac14)`$. On the arc of $`\bar s`$ that has a signed lift, the map $`\bar s\mapsto s`$ carries Haar measure to Lebesgue measure on the window (2.3). A point $`(\bar s,z)\in G^i_d(u)`$ fails to be in $`G^{i,\rho}_d(u)`$ only if (i) $`|s-2g_i(u)|\le\rho`$, or (ii) it is in the free branch and $`z\in S^A_{d-2}\setminus S^{A,\rho}_{d-2}`$, or (iii) it is in the continuation branch and $`z\in G^B_{d-1}(s/2)\setminus G^{B,\rho}_{d-1}(s/2)`$. The set (i) has measure at most $`2\rho`$. The set (ii) has measure at most $`\tfrac12\,\ell_{A,d-2}`$, because the window has length $`\tfrac12`$. The set (iii) has measure at most

```math
\int_0^{1/2}\bigl|G^B_{d-1}(s/2)\setminus G^{B,\rho}_{d-1}(s/2)\bigr|\,ds=2\int_0^{1/4}\bigl|G^B_{d-1}(v)\setminus G^{B,\rho}_{d-1}(v)\bigr|\,dv=2\,\ell^G_{B,d-1}.
```

Integrating over $`0<u<\tfrac14`$,

```math
\ell^G_{i,d}\ \le\ \frac\rho2+\frac{\ell_{A,d-2}}8+\frac{\ell^G_{B,d-1}}2\ \le\ \frac\rho2+\frac{12\rho}8+\frac{4\rho}2=4\rho . \tag{4.10}
```

*Blocks.* A point $`(x,y)\in S^i_d`$ fails to be in $`S^{i,\rho}_d`$ only if (i) $`|x-\tfrac12|\le\rho`$, or (ii) $`x<\tfrac12`$ and $`y\in S^B_{d-1}\setminus S^{B,\rho}_{d-1}`$, or (iii) $`x=\tfrac12+u`$ and $`2y\in G^i_d(u)\setminus G^{i,\rho}_d(u)`$. The set (i) has measure at most $`2\rho`$, the set (ii) at most $`\tfrac12\ell_{B,d-1}`$, and the set (iii) has measure exactly $`\int_0^{1/4}|G^i_d(u)\setminus G^{i,\rho}_d(u)|\,du=\ell^G_{i,d}`$, because the doubling map of $`\mathbb T^{d-1}`$ preserves Haar measure (N4). Hence

```math
\ell_{i,d}\ \le\ 2\rho+\frac{\ell_{B,d-1}}2+\ell^G_{i,d}\ \le\ 2\rho+6\rho+4\rho=12\rho . \tag{4.11}
```

This proves (B1) and (G1), and completes the proof of Lemma 4.2. $`\square`$

**Remark 4.3.** The bound $`12\rho`$ in (B1) does not depend on $`d`$, but the volume $`|S^i_d|`$ decays exponentially in $`d`$ (Section 6), so the trim is a small part of the block only when $`\rho`$ is small compared with $`|S^i_d|`$. The range bound (B2) and the constants $`c_d`$, $`M_d`$ deteriorate with $`d`$. Nothing in this section is uniform in $`d`$, and nothing later needs uniformity in $`d`$.

**Remark 4.4 (degenerate triples; a consistency check, not used later).** **[supplied]** Let $`X_1\ne X_2`$ be points of $`S^{i,\rho}_d`$ with $`2X_1=2X_2`$. Then $`(X_1,X_2,X_1)`$ and $`(X_2,X_1,X_2)`$ are both torus 3-progressions, and (B3) for the two of them gives $`\mathcal E(X_1)\ge\mathcal E(X_2)`$ and $`\mathcal E(X_2)\ge\mathcal E(X_1)`$. So (B3) forces $`\mathcal E(X_1)=\mathcal E(X_2)`$ for such pairs. The construction is consistent with this. By Corollary 3.2 for both triples, $`2x_1-2x_2`$ and $`2x_2-2x_1`$ both lie in $`\lbrace 0,1\rbrace`$, so the two points have the same first coordinate and lie in the same branch. In the upper branch the energy depends on the tail $`y`$ only through $`2y`$, and $`2y_1=2y_2`$. In the lower branch the tails are such a pair in $`S^{B,\rho}_{d-1}`$, and one concludes by induction; the seeds contain no such pair, because two numbers in $`(0,\tfrac12)`$ cannot differ by $`\tfrac12`$.

---

## 5. The transfer theorem at fixed dimension

The method of this section (a product of many copies of a fixed torus block, a thin shell of the total energy, a random line) is that of Elsholtz, Hunter, Proske and Sauermann and of Hunter; see Section 9. The statement below is the form needed here: a block with a trim, an energy of polynomial range, and an integer multiplier.

**[supplied]** The source notes give the proof as one paragraph, which a review in the packet expands. The explicit constants and the steps below were written out for this manuscript.

**Theorem 5.1 (transfer).** Let $`d\ge1`$ and let $`S\subset\mathbb T^d`$ be a Borel set with $`V:=|S|\in(0,1)`$. Assume that there are real constants $`c>0`$, $`K\ge0`$, $`C_*\ge1`$ and an integer $`M\ge 1`$ such that for every $`\rho\in(0,\tfrac12]`$ there are a Borel set $`S^\rho\subset S`$ and a Borel function $`E_\rho:S^\rho\to[0,\,C_*\rho^{-K}]`$ with

* **(T1)** $`|S\setminus S^\rho|\le C_*\rho`$;
* **(T2)** $`\Delta E_\rho\ge c\,\|M(X_3-X_1)\|^2`$ for every torus 3-progression $`(X_1,X_2,X_3)`$ in $`S^\rho`$.

Then there is $`N_0`$, depending only on $`d,V,c,K,C_*`$ (not on $`M`$), such that for all $`N\ge N_0`$

```math
r_3(N)\ \ge\ N\,(\ln N)^{-K/2}\,\exp\Bigl(-2\sqrt{\tfrac2d\,\ln(1/V)\,\ln N}\Bigr). \tag{5.1}
```

**Order of quantifiers.** The dimension $`d`$, the set $`S`$ and the constants $`c,M,K,C_*`$ are fixed first. Then $`N\to\infty`$. The threshold $`N_0`$ depends on $`d`$, $`V`$, $`c`$, $`K`$ and $`C_*`$. The multiplier $`M`$ enters no constant of the proof: it is used only in Step 5, where the map $`\theta\mapsto Mj\theta`$ preserves Haar measure for every nonzero integer $`Mj`$ by (N4). Neither $`c`$ nor $`M`$ appears in (5.1). This is why the growth of $`M_d`$ with $`d`$ (Section 4) costs nothing.

*Proof.* **[supplied]** Put $`L=\ln(1/V)>0`$. For an integer $`N\ge3`$ put

```math
m_*=\sqrt{\frac{2\ln N}{dL}},\qquad m=\text{the integer with } m_*-\tfrac12<m\le m_*+\tfrac12,\qquad \rho=\frac1m,\qquad D=dm,
```

```math
c'=\frac{c\,d}{8\pi e},\qquad w=c'\,m\,N^{-2/D}. \tag{5.2}
```

We assume that $`N`$ is so large that (i) $`m_*\ge\max(3,\ 2C_*/V+1)`$ and (ii) $`w\le1`$. Condition (i) gives $`m\ge3`$, $`m\ge 2C_*/V`$ and $`\tfrac12m_*\le m\le2m_*`$. Condition (ii) holds for all large $`N`$: since $`2\ln N/d=Lm_*^2`$, we have $`N^{-2/D}=\exp(-Lm_*^2/m)\le\exp(-Lm_*/2)`$, so $`w\le 2c'm_*\exp(-Lm_*/2)\to0`$.

**Step 1: the product.** Let $`\Omega=(S^\rho)^m\subset(\mathbb T^d)^m=\mathbb T^D`$. By (T1), $`|S^\rho|\ge V-C_*/m`$, and $`x:=C_*/(Vm)\le\tfrac12`$. We use $`1-x\ge e^{-2x}`$ for $`0\le x\le\tfrac12`$ (the convex function $`e^{-2x}`$ lies below its chord through $`(0,1)`$ and $`(\tfrac12,e^{-1})`$, and that chord lies below the line $`1-x`$ because $`e^{-1}<\tfrac12`$):

```math
|\Omega|=|S^\rho|^m\ \ge\ V^m\Bigl(1-\frac{C_*}{Vm}\Bigr)^m\ \ge\ e^{-2C_*/V}\,V^m. \tag{5.3}
```

**Step 2: the energy shell, by Chebyshev's inequality.** For $`X=(X^{(1)},\dots,X^{(m)})\in\Omega`$ put $`\mathbf E(X)=\sum_{j=1}^mE_\rho(X^{(j)})`$. Let $`P`$ be Haar measure restricted to $`\Omega`$ and normalized; it is the product of $`m`$ copies of the normalized Haar measure of $`S^\rho`$. Under $`P`$ the $`m`$ variables $`E_\rho(X^{(j)})`$ are independent and identically distributed with values in $`[0,R]`$, where $`R:=C_*\rho^{-K}=C_*m^K\ge1`$. Each has variance at most $`R^2`$, so $`\mathbf E`$ has variance at most $`mR^2`$. Let $`\mu`$ be the mean of $`\mathbf E`$. By Chebyshev's inequality,

```math
P\bigl(|\mathbf E-\mu|\ge 2\sqrt m\,R\bigr)\le\frac{mR^2}{4mR^2}=\frac14 .
```

The interval $`(\mu-2\sqrt mR,\ \mu+2\sqrt mR)`$ has length $`4\sqrt mR`$. It is covered by at most $`4\sqrt mR/w+1\le5\sqrt mR/w`$ half-open intervals of length $`w`$ (here $`w\le1\le\sqrt mR`$). So there is a real number $`e_0`$ such that the *shell*

```math
H=\lbrace X\in\Omega:\ e_0\le\mathbf E(X)<e_0+w\rbrace
```

has $`P(H)\ge\tfrac34\cdot\tfrac{w}{5\sqrt mR}`$, that is,

```math
|H|\ \ge\ \frac{3\,w}{20\,C_*\,m^{K+1/2}}\,|\Omega| . \tag{5.4}
```

(A pigeonhole over the whole range $`[0,mR]`$, without Chebyshev, would lose a further factor of order $`\sqrt m`$ in (5.4). The factor $`(m_*/2)^{1/2}`$ would then disappear from the final bracket of Step 8, which would become a constant independent of $`N`$ that need not be at least $`1`$; so (5.1) would follow only up to a bounded factor. Corollary 5.2 and everything after it would be unaffected. The proof uses Chebyshev's inequality and does not need this variant.)

**Step 3: progressions in the shell have a short endpoint displacement.** Let $`(X_1,X_2,X_3)`$ be a torus 3-progression in $`H`$. For every block index $`j`$ the triple $`(X_1^{(j)},X_2^{(j)},X_3^{(j)})`$ is a torus 3-progression in $`S^\rho`$. Summing (T2) over $`j`$, and using that the squared norm on $`\mathbb T^D=(\mathbb T^d)^m`$ is the sum of the squared norms of the blocks,

```math
\Delta\mathbf E\ \ge\ c\sum_{j=1}^m\bigl\|M(X_3^{(j)}-X_1^{(j)})\bigr\|^2=c\,\|M(X_3-X_1)\|^2 .
```

On the other hand the three values of $`\mathbf E`$ lie in $`[e_0,e_0+w)`$, so $`\Delta\mathbf E=(\mathbf E(X_1)-\mathbf E(X_2))+(\mathbf E(X_3)-\mathbf E(X_2))<2w`$. Hence

```math
M(X_3-X_1)\in\mathfrak B,\qquad \mathfrak B:=\Bigl\lbrace Z\in\mathbb T^D:\ \|Z\|^2<\frac{2w}{c}\Bigr\rbrace. \tag{5.5}
```

**Step 4: the ball volume.** Under the identification of $`\mathbb T^D`$ with $`[-\tfrac12,\tfrac12)^D`$, the set $`\mathfrak B`$ is the intersection of the cube with the open Euclidean ball of radius $`a=(2w/c)^{1/2}`$. The volume of that ball is $`\pi^{D/2}a^D/\Gamma(\tfrac D2+1)`$. For every real $`x>0`$,

```math
\Gamma(x+1)=\int_0^\infty t^xe^{-t}\,dt\ \ge\ \int_x^\infty t^xe^{-t}\,dt\ \ge\ x^x\int_x^\infty e^{-t}\,dt=\Bigl(\frac xe\Bigr)^x .
```

With $`x=D/2`$ this gives, by (5.2),

```math
|\mathfrak B|\ \le\ \Bigl(\frac{2\pi e\,a^2}{D}\Bigr)^{D/2}=\Bigl(\frac{4\pi e\,w}{c\,d\,m}\Bigr)^{D/2}=\Bigl(\frac{N^{-2/D}}{2}\Bigr)^{D/2}=2^{-D/2}N^{-1}\ <\ \frac1N . \tag{5.6}
```

**Step 5: the direction $`\theta`$, by a union bound over the step sizes.** For $`j=1,\dots,N-1`$ let $`\Theta_j=\lbrace \theta\in\mathbb T^D:\ Mj\theta\in\mathfrak B\rbrace`$. By (N4), applied with the nonzero integer $`Mj`$, $`|\Theta_j|=|\mathfrak B|<1/N`$. Therefore $`\bigl|\bigcup_{j=1}^{N-1}\Theta_j\bigr|<(N-1)/N<1`$, and there is a point $`\theta\in\mathbb T^D`$ with

```math
Mj\theta\notin\mathfrak B\qquad\text{for every }j=1,\dots,N-1. \tag{5.7}
```

No independence between different $`j`$ is used. Fix such a $`\theta`$.

**Step 6: the intercept.** For $`\alpha\in\mathbb T^D`$ put $`A_\alpha=\lbrace n\in\lbrace 1,\dots,N\rbrace:\ \alpha+n\theta\in H\rbrace`$. By translation invariance of Haar measure,

```math
\int_{\mathbb T^D}|A_\alpha|\,d\alpha=\sum_{n=1}^N\bigl|\lbrace \alpha:\ \alpha+n\theta\in H\rbrace\bigr|=N\,|H| .
```

So there is $`\alpha`$ with $`|A_\alpha|\ge N|H|`$. Fix it and put $`A=A_\alpha`$.

**Step 7: $`A`$ contains no 3-term progression.** Suppose $`n_1<n_2<n_3`$ are elements of $`A`$ with $`n_1+n_3=2n_2`$. The points $`X_k=\alpha+n_k\theta`$ lie in $`H`$ and satisfy $`X_1+X_3=2\alpha+(n_1+n_3)\theta=2X_2`$, so they form a torus 3-progression in $`H`$. By (5.5), $`M(X_3-X_1)=M(n_3-n_1)\theta\in\mathfrak B`$, with $`1\le n_3-n_1\le N-1`$. This contradicts (5.7). Hence $`r_3(N)\ge|A|\ge N|H|`$. (The possible ambiguity of a "half step" in the torus plays no role: only the endpoint difference of index $`n_3-n_1\ne0`$ is used.)

**Step 8: the optimisation in $`m`$.** By (5.3), (5.4) and (5.2),

```math
r_3(N)\ \ge\ N\,\kappa_*\,m^{\frac12-K}\,V^mN^{-2/D},\qquad \kappa_*:=\frac{3\,c'\,e^{-2C_*/V}}{20\,C_*}. \tag{5.8}
```

Now $`V^mN^{-2/D}=\exp(-\omega(m))`$ with $`\omega(m)=Lm+\tfrac{2\ln N}{dm}=L\bigl(m+m_*^2/m\bigr)`$, and

```math
\omega(m)=2Lm_*+\frac{L(m-m_*)^2}{m}\ \le\ 2Lm_*+\frac L4,\qquad 2Lm_*=2\sqrt{\tfrac2d\,L\,\ln N},
```

because $`|m-m_*|\le\tfrac12`$ and $`m\ge1`$. Further $`m\le 2m_*`$ gives $`m^{-K}\ge(2m_*)^{-K}=\bigl(\tfrac{8}{dL}\bigr)^{-K/2}(\ln N)^{-K/2}`$, and $`m\ge\tfrac12m_*`$ gives $`m^{1/2}\ge(m_*/2)^{1/2}`$. Altogether

```math
r_3(N)\ \ge\ N\,(\ln N)^{-K/2}\exp\Bigl(-2\sqrt{\tfrac2d\,L\,\ln N}\Bigr)\cdot\Bigl[\kappa_*\,e^{-L/4}\Bigl(\frac{8}{dL}\Bigr)^{-K/2}\Bigl(\frac{m_*}2\Bigr)^{1/2}\Bigr].
```

The bracket tends to infinity with $`N`$, because $`m_*\to\infty`$ and the other factors do not depend on $`N`$. For all large $`N`$ it is at least $`1`$. This proves (5.1). $`\square`$

**Corollary 5.2.** Under the hypotheses of Theorem 5.1,

```math
\limsup_{N\to\infty}\frac{\ln(N/r_3(N))}{\sqrt{\ln N}}\ \le\ 2\sqrt{\frac2d\,\ln\frac1V}. \tag{5.9}
```

*Proof.* By (5.1), $`\ln(N/r_3(N))\le\tfrac K2\ln\ln N+2\sqrt{(2/d)\ln(1/V)\ln N}`$ for $`N\ge N_0`$, and $`\ln\ln N/\sqrt{\ln N}\to0`$. $`\square`$

**Remark 5.3 (a check: Behrend's constant).** Take $`d=1`$, $`S=S^\rho=(0,\tfrac12)\subset\mathbb T`$ and $`E_\rho(x)=x^2`$. By Lemma 1.1 and (1.1), (T2) holds with $`c=\tfrac12`$, $`M=1`$; (T1) is trivial; $`K=0`$, $`C_*=1`$, $`V=\tfrac12`$. Corollary 5.2 gives the constant $`2\sqrt{2\ln2}`$.

---

## 6. The volume operator

### 6.1 Fibre functions

For $`d\ge1`$ put $`V_{i,d}=|S^i_d|`$. For $`d\ge2`$ and $`x\in(0,\tfrac12)\cup(\tfrac12,\tfrac34)`$ put

```math
b_{i,d}(x)=\bigl|\lbrace y\in\mathbb T^{d-1}:\ (x,y)\in S^i_d\rbrace\bigr| . \tag{6.1}
```

The fibres are open sets (Lemma 2.2), $`b_{i,d}`$ is a Borel function with values in $`[0,1]`$, and by Fubini's theorem $`V_{i,d}=\int_0^{3/4}b_{i,d}(x)\,dx`$ for $`d\ge2`$ (the fibres over $`x\notin(0,\tfrac12)\cup(\tfrac12,\tfrac34)`$ are empty). For the seeds, $`V_{i,1}=\tfrac12`$, $`V_{i,2}=\tfrac14`$, and $`b_{i,2}=\tfrac12`$ on $`(0,\tfrac12)`$, $`b_{i,2}=0`$ on $`(\tfrac12,\tfrac34)`$.

### 6.2 The operator

A *state* is a quadruple $`\Phi=(b_A,c_A,b_B,c_B)`$ in which $`b_A,b_B`$ are bounded nonnegative Borel functions on $`(0,\tfrac12)\cup(\tfrac12,\tfrac34)`$ and $`c_A,c_B`$ are nonnegative real numbers. We call $`(0,\tfrac12)`$ the *lower band* and $`(\tfrac12,\tfrac34)`$ the *upper band*. States are ordered entrywise: $`\Phi\le\Phi'`$ means $`b_i\le b'_i`$ at every point of both bands and $`c_i\le c'_i`$, for both types. We write $`\mathbb 1`$ for the state with all four entries equal to $`1`$.

Define an operator $`\mathcal T`$ on states, $`\mathcal T\Phi=(b'_A,c'_A,b'_B,c'_B)`$, by: for both types $`i`$,

```math
c'_i=\int_0^{3/4}b_i(v)\,dv, \tag{6.2}
```

```math
b'_i(x)=\int_{g_i(x)}^{\min(\frac34,\ \frac12+f_i(x))}b_B(v)\,dv\qquad(0<x<\tfrac12), \tag{6.3}
```

```math
b'_i(\tfrac12+u)=\ell_i(u)\,c_A+2\int_{\frac12+\frac12e_i(u)}^{\frac12+\frac12\phi_i(u)}b_B(v)\,dv\qquad(0<u<\tfrac14), \tag{6.4}
```

where

```math
\ell_i(u)=\max\bigl(0,\ \min(h_i(u)+\tfrac12,\ 2g_i(u))-h_i(u)\bigr),\quad e_i(u)=\max\bigl(h_i(u),\,2g_i(u)\bigr),\quad \phi_i(u)=\max\bigl(e_i(u),\ \min(\tfrac12,\ h_i(u)+\tfrac12)\bigr). \tag{6.5}
```

By (2.4) the interval of integration in (6.3) is nonempty and contained in $`[0,\tfrac34]`$. By (P2) and (P3), $`0\le e_i(u)\le\phi_i(u)\le\tfrac12`$, so the interval in (6.4) is contained in $`[\tfrac12,\tfrac34]`$. The value of $`b_B`$ at the single point $`\tfrac12`$ is irrelevant. Note the pattern of types: every function row integrates the type-$`B`$ function and uses the type-$`A`$ scalar; the type-$`A`$ function enters only its own scalar row; the type-$`B`$ scalar enters nothing.

**Lemma 6.1 (the volume recursion).** For $`d\ge 2`$ put $`\Phi_d=(b_{A,d},\,V_{A,d-1},\,b_{B,d},\,V_{B,d-1})`$. Then

```math
\Phi_2=\bigl(\tfrac12\mathbf 1_{(0,1/2)},\ \tfrac12,\ \tfrac12\mathbf 1_{(0,1/2)},\ \tfrac12\bigr),\qquad \Phi_d=\mathcal T\Phi_{d-1}\quad\text{for all }d\ge3,
```

with equality at every point of both bands.

*Proof.* **[supplied]** (The source notes state the operator for one type, for the gate and for two types in three separate notes, and the note for this profile describes the combined operator in two sentences; the derivation is written here.) The value of $`\Phi_2`$ was computed in Section 6.1. Let $`d\ge3`$.

*Scalar rows.* $`V_{i,d-1}=\int_0^{3/4}b_{i,d-1}`$ by Fubini, which is (6.2).

*Lower rows.* For $`0<x<\tfrac12`$ the fibre of $`S^i_d`$ over $`x`$ is, by (L), $`\lbrace y\in S^B_{d-1}:\ g_i(x)<y_1<\tfrac12+f_i(x)\rbrace`$. Integrating over the first coordinate $`v=y_1`$ of $`y`$, whose fibre in $`S^B_{d-1}`$ has measure $`b_{B,d-1}(v)`$ and is empty unless $`v\in(0,\tfrac12)\cup(\tfrac12,\tfrac34)`$, gives (6.3).

*Upper rows.* For $`0<u<\tfrac14`$ the fibre of $`S^i_d`$ over $`\tfrac12+u`$ is $`\lbrace y:\ 2y\in G^i_d(u)\rbrace`$, of measure $`|G^i_d(u)|`$ by (N4). In $`G^i_d(u)`$ the coordinate $`\bar s`$ ranges over the arc of points having a signed lift, and $`\bar s\mapsto s`$ carries Haar measure on that arc to Lebesgue measure on the window $`(h_i(u),h_i(u)+\tfrac12)`$. By Fubini,

```math
|G^i_d(u)|=\int_{h_i(u)}^{h_i(u)+1/2}\mu(s)\,ds,\qquad \mu(s)=\begin{cases}V_{A,d-2},& s<2g_i(u),\\ |G^B_{d-1}(s/2)|,& 2g_i(u)<s<\tfrac12,\\ 0,&\text{otherwise.}\end{cases}
```

The part of the window with $`s<2g_i(u)`$ is an interval of length $`\ell_i(u)`$. The part with $`2g_i(u)<s<\tfrac12`$ is the interval $`(e_i(u),\phi_i(u))`$ (empty when $`e_i(u)=\phi_i(u)`$). Finally $`|G^B_{d-1}(s/2)|=b_{B,d-1}(\tfrac12+\tfrac s2)`$: for $`d-1\ge3`$ this is the identity "upper fibre measure equals the measure of the angular set" just used, applied to $`S^B_{d-1}`$; for $`d-1=2`$ both sides vanish. The substitution $`v=\tfrac12+\tfrac s2`$ gives (6.4), the factor $`2`$ being $`ds/dv`$. $`\square`$

### 6.3 The operator in closed form

**Table 6.1.** Each row gives, on the stated region, the free length $`\ell_i`$ and the two limits of the integral of $`b_B`$ in (6.3) or (6.4).

| type, band | region | free length $`\ell_i`$ | lower limit | upper limit |
|---|---|---|---|---|
| $`A`$, lower | $`0<x\le\frac{19}{52}`$ | (none) | $`0`$ | $`\frac{313}{1000}+\frac{299}{250}x`$ |
| $`A`$, lower | $`\frac{19}{52}\le x<\frac12`$ | (none) | $`0`$ | $`\frac34`$ |
| $`B`$, lower | $`0<x\le\frac{25}{189}`$ | (none) | $`\frac1{42}-\frac9{50}x`$ | $`\frac{2677}{10000}+\frac{178}{125}x`$ |
| $`B`$, lower | $`\frac{25}{189}\le x\le\frac{4823}{14240}`$ | (none) | $`0`$ | $`\frac{2677}{10000}+\frac{178}{125}x`$ |
| $`B`$, lower | $`\frac{4823}{14240}\le x<\frac12`$ | (none) | $`0`$ | $`\frac34`$ |
| $`A`$, upper | $`0<u\le\frac{187}{1196}`$ | $`\frac{187}{500}-\frac{299}{125}u`$ | $`\frac12`$ | $`\frac{563}{1000}+\frac{299}{250}u`$ |
| $`A`$, upper | $`\frac{187}{1196}\le u<\frac14`$ | $`0`$ | $`\frac{313}{1000}+\frac{299}{250}u`$ | $`\frac34`$ |
| $`B`$, upper | $`0<u\le\frac{1283}{336840}`$ | $`\frac12`$ | (no integral) | (no integral) |
| $`B`$, upper | $`\frac{1283}{336840}\le u\le\frac{25}{189}`$ | $`\frac{53783}{105000}-\frac{401}{125}u`$ | $`\frac{11}{21}-\frac9{50}u`$ | $`\frac{5177}{10000}+\frac{178}{125}u`$ |
| $`B`$, upper | $`\frac{25}{189}\le u\le\frac{2323}{14240}`$ | $`\frac{2323}{5000}-\frac{356}{125}u`$ | $`\frac12`$ | $`\frac{5177}{10000}+\frac{178}{125}u`$ |
| $`B`$, upper | $`\frac{2323}{14240}\le u<\frac14`$ | $`0`$ | $`\frac{2677}{10000}+\frac{178}{125}u`$ | $`\frac34`$ |

*Verification of Table 6.1.* **[supplied]** *Lower rows.* The lower limit is $`g_i(x)`$; it is $`0`$ for type $`A`$, and for type $`B`$ it is $`\tfrac1{42}-\tfrac9{50}x`$ for $`x\le\tfrac{25}{189}`$ and $`0`$ afterwards (P2). The upper limit is $`\min(\tfrac34,\tfrac12+f_i(x))`$ with $`\tfrac12+f_i`$ as in (P4); $`\tfrac{313}{1000}+\tfrac{299}{250}x=\tfrac34`$ at $`x=\tfrac{437}{1000}\cdot\tfrac{250}{299}=\tfrac{437}{1196}=\tfrac{19}{52}`$, and $`\tfrac{2677}{10000}+\tfrac{178}{125}x=\tfrac34`$ at $`x=\tfrac{4823}{10000}\cdot\tfrac{125}{178}=\tfrac{4823}{14240}`$.

*Upper rows, type $`A`$.* Here $`g_A=0`$ and $`h_A(u)+\tfrac12>0`$ by (P3), so by (6.5) $`\ell_A=\max(0,-h_A)`$, $`e_A=\max(h_A,0)`$ and $`\phi_A=\max(e_A,\min(\tfrac12,h_A+\tfrac12))`$. The function $`h_A(u)=-\tfrac{187}{500}+\tfrac{299}{125}u`$ vanishes at $`u=\tfrac{187}{1196}`$. For $`u\le\tfrac{187}{1196}`$: $`\ell_A=-h_A(u)`$, $`e_A=0`$, $`\phi_A=h_A(u)+\tfrac12`$, and the limits are $`\tfrac12`$ and $`\tfrac12+\tfrac12(h_A(u)+\tfrac12)=\tfrac{563}{1000}+\tfrac{299}{250}u`$. For $`u\ge\tfrac{187}{1196}`$: $`\ell_A=0`$, $`e_A=h_A(u)`$, $`\phi_A=\tfrac12`$, and the limits are $`\tfrac12+\tfrac12h_A(u)=\tfrac{313}{1000}+\tfrac{299}{250}u`$ and $`\tfrac34`$.

*Upper rows, type $`B`$.* Here $`h_B(u)=-\tfrac{2323}{5000}+\tfrac{356}{125}u`$, $`h_B(u)+\tfrac12=\tfrac{177}{5000}+\tfrac{356}{125}u`$ and $`2g_B(u)=\max(0,\tfrac1{21}-\tfrac9{25}u)`$. Three thresholds occur. First, $`h_B(u)+\tfrac12=\tfrac1{21}-\tfrac9{25}u`$ exactly when $`\tfrac{401}{125}u=\tfrac1{21}-\tfrac{177}{5000}=\tfrac{1283}{105000}`$, that is, at $`u_1=\tfrac{1283}{336840}`$. Second, $`g_B(u)=0`$ exactly for $`u\ge u_2=\tfrac{25}{189}`$. Third, $`h_B(u)=0`$ at $`u_3=\tfrac{2323}{14240}`$. One has $`u_1<u_2<u_3<\tfrac14`$ (decimally $`u_1=0.0038\ldots`$, $`u_2=0.1322\ldots`$, $`u_3=0.1631\ldots`$, each rounded down). For $`u\le u_1`$: $`h_B+\tfrac12\le2g_B`$, so $`\ell_B=\tfrac12`$, the whole window is free, and $`e_B=2g_B\ge\min(\tfrac12,h_B+\tfrac12)`$, so $`\phi_B=e_B`$ and there is no integral. For $`u_1\le u\le u_2`$: $`h_B<0\le2g_B\le h_B+\tfrac12\le\tfrac12`$, so $`\ell_B=2g_B-h_B=\tfrac1{21}+\tfrac{2323}{5000}-(\tfrac9{25}+\tfrac{356}{125})u=\tfrac{53783}{105000}-\tfrac{401}{125}u`$, $`e_B=2g_B`$, $`\phi_B=h_B+\tfrac12`$, and the limits are $`\tfrac12+g_B(u)=\tfrac{11}{21}-\tfrac9{50}u`$ and $`\tfrac12+\tfrac12(h_B(u)+\tfrac12)=\tfrac{5177}{10000}+\tfrac{178}{125}u`$. For $`u_2\le u\le u_3`$: $`g_B=0\ge h_B`$, so $`\ell_B=-h_B`$, $`e_B=0`$, $`\phi_B=h_B+\tfrac12`$. For $`u\ge u_3`$: $`h_B\ge0=g_B`$, so $`\ell_B=0`$, $`e_B=h_B`$, $`\phi_B=\tfrac12`$, and the limits are $`\tfrac12+\tfrac12h_B(u)=\tfrac{2677}{10000}+\tfrac{178}{125}u`$ and $`\tfrac34`$. $`\square`$

### 6.4 Positivity and sub-eigenvectors

**Lemma 6.2 (positivity).** The operator $`\mathcal T`$ is additive, positively homogeneous and monotone: $`\mathcal T(\Phi+\Phi')=\mathcal T\Phi+\mathcal T\Phi'`$, $`\mathcal T(\kappa\Phi)=\kappa\,\mathcal T\Phi`$ for real $`\kappa\ge0`$, and $`\Phi\le\Phi'`$ implies $`\mathcal T\Phi\le\mathcal T\Phi'`$.

*Proof.* By (6.2) to (6.5), every entry of $`\mathcal T\Phi`$ is an integral of $`b_A`$ or of $`b_B`$ over a fixed interval, with weight $`1`$ or $`2`$, plus the nonnegative multiple $`\ell_i(u)\,c_A`$ of the scalar $`c_A`$. $`\square`$

**Lemma 6.3 (a sub-eigenvector dominated by a true state).** Let $`\Psi`$ be a state, let $`\lambda>0`$, $`\kappa>0`$ and let $`d_0\ge2`$ be an integer. Assume

```math
\mathcal T\Psi\ \ge\ \lambda\,\Psi\qquad\text{and}\qquad\Phi_{d_0}\ \ge\ \kappa\,\Psi .
```

Then $`\Phi_{d_0+n}\ge\kappa\,\lambda^n\,\Psi`$ for every integer $`n\ge0`$. In particular, if $`c_i(\Psi)`$ denotes the scalar entry of type $`i`$ of $`\Psi`$, then

```math
V_{i,d}\ \ge\ \kappa\,c_i(\Psi)\,\lambda^{\,d-d_0+1}\qquad\text{for all }d\ge d_0-1 .
```

*Proof.* Induction on $`n`$. The case $`n=0`$ is the hypothesis. If $`\Phi_{d_0+n}\ge\kappa\lambda^n\Psi`$, then by Lemma 6.1 and Lemma 6.2, $`\Phi_{d_0+n+1}=\mathcal T\Phi_{d_0+n}\ge\mathcal T(\kappa\lambda^n\Psi)=\kappa\lambda^n\,\mathcal T\Psi\ge\kappa\lambda^{n+1}\Psi`$. The scalar entry of type $`i`$ of $`\Phi_{d_0+n}`$ is $`V_{i,d_0+n-1}`$. $`\square`$

### 6.5 The initial domination, with explicit constants

**Lemma 6.4.** $`\Phi_4\ge\tfrac{3}{10000}\,\mathbb 1`$. That is: $`b_{i,4}(x)\ge\tfrac3{10000}`$ at every point $`x`$ of both bands, and $`V_{i,3}\ge\tfrac3{10000}`$, for both types.

*Proof.* **[supplied]** (The sources prove positivity of the depth-four state by a compactness argument without explicit numbers for this profile.)

*The state $`\Phi_3`$.* By Lemma 6.1, $`\Phi_3=\mathcal T\Phi_2`$ with $`b_B=\tfrac12\mathbf 1_{(0,1/2)}`$ and $`c_A=\tfrac12`$. The scalars of $`\Phi_3`$ are $`V_{i,2}=\tfrac14`$. By (6.3), (2.4) and $`g_i\le\tfrac1{42}<\tfrac12`$,

```math
b_{i,3}(x)=\tfrac12\Bigl(\min\bigl(\tfrac12,\ \tfrac12+f_i(x)\bigr)-g_i(x)\Bigr)\qquad(0<x<\tfrac12).
```

By (6.4), and because $`b_{B,2}=0`$ on the upper band,

```math
b_{i,3}(\tfrac12+u)=\tfrac12\,\ell_i(u)\qquad(0<u<\tfrac14).
```

We record four consequences.

* **(a)** For $`0<x<\tfrac12`$: $`b_{B,3}(x)\ge\tfrac12\bigl(\tfrac{2677}{10000}-\tfrac1{42}\bigr)=\tfrac{51217}{420000}`$, by (P4) and (P2). Also $`b_{A,3}(x)\ge\tfrac12\cdot\tfrac{313}{1000}=\tfrac{313}{2000}>\tfrac{51217}{420000}`$.
* **(b)** For both types and $`0<u<\tfrac14`$: $`\ell_i(u)\ge-h_i(u)`$. Indeed $`\min(h_i+\tfrac12,2g_i)\ge0`$ by (P3) and (P2), so (6.5) gives $`\ell_i\ge\max(0,-h_i)`$.
* **(c)** For $`0<u\le\tfrac4{25}`$: $`b_{B,3}(\tfrac12+u)\ge\tfrac12(-h_B(u))\ge\tfrac12\bigl(\tfrac{2323}{5000}-\tfrac{356}{125}\cdot\tfrac4{25}\bigr)=\tfrac12\cdot\tfrac{223}{25000}=\tfrac{223}{50000}`$, by (b).
* **(d)** For $`0<u\le\tfrac18`$: $`\ell_A(u)\ge-h_A(u)\ge\tfrac{187}{500}-\tfrac{299}{1000}=\tfrac3{40}`$ and $`\ell_B(u)\ge-h_B(u)\ge\tfrac{2323}{5000}-\tfrac{356}{1000}=\tfrac{543}{5000}>\tfrac3{40}`$, by (b).

*The scalars of $`\Phi_4`$.* By (a), $`V_{i,3}\ge\int_0^{1/2}b_{i,3}\ge\tfrac12\cdot\tfrac{51217}{420000}=\tfrac{51217}{840000}>\tfrac3{50}`$.

*The lower band of $`\Phi_4`$.* Let $`0<x<\tfrac12`$. By (2.4) the interval of integration in (6.3) contains $`(\tfrac1{42},\tfrac{2677}{10000})`$, which lies in the lower band. By (a),

```math
b_{i,4}(x)\ \ge\ \Bigl(\frac{2677}{10000}-\frac1{42}\Bigr)\cdot\frac{51217}{420000}=2\Bigl(\frac{51217}{420000}\Bigr)^2=\frac{2623181089}{88200000000}\ >\ \frac1{40}.
```

*The upper band of $`\Phi_4`$, for $`0<u\le\tfrac18`$.* By (6.4), (d) and $`V_{A,2}=\tfrac14`$: $`b_{i,4}(\tfrac12+u)\ge\ell_i(u)\,V_{A,2}\ge\tfrac3{40}\cdot\tfrac14=\tfrac3{160}`$.

*The upper band of $`\Phi_4`$, for $`\tfrac18\le u<\tfrac14`$.* We claim $`e_i(u)\le\tfrac14`$ and $`\phi_i(u)\ge\tfrac8{25}`$. First, $`h_i(u)<\tfrac14`$ by (P3), and $`2g_i(u)\le2g_B(\tfrac18)=2\bigl(\tfrac1{42}-\tfrac9{400}\bigr)=\tfrac{11}{4200}<\tfrac14`$ because $`g_B`$ is nonincreasing; so $`e_i(u)\le\tfrac14`$. Second, $`h_i(u)+\tfrac12\ge h_i(\tfrac18)+\tfrac12`$, which equals $`\tfrac{17}{40}`$ for type $`A`$ and $`\tfrac{1957}{5000}`$ for type $`B`$; both exceed $`\tfrac8{25}=\tfrac{1600}{5000}`$, so $`\phi_i(u)\ge\min(\tfrac12,h_i(u)+\tfrac12)\ge\tfrac8{25}`$. Hence the integral in (6.4), written in the variable $`s`$ with $`v=\tfrac12+\tfrac s2`$, extends over an interval containing $`(\tfrac14,\tfrac8{25})`$, and for $`s`$ in that interval $`\tfrac s2\in(\tfrac18,\tfrac4{25})`$. By (c),

```math
b_{i,4}(\tfrac12+u)\ \ge\ \int_{1/4}^{8/25}b_{B,3}\bigl(\tfrac12+\tfrac s2\bigr)\,ds\ \ge\ \Bigl(\frac8{25}-\frac14\Bigr)\cdot\frac{223}{50000}=\frac{1561}{5000000}\ >\ \frac3{10000}.
```

The smallest of the bounds $`\tfrac3{50},\tfrac1{40},\tfrac3{160},\tfrac{1561}{5000000}`$ is the last one, and it exceeds $`\tfrac3{10000}`$. $`\square`$

**Corollary 6.5.** Let $`\Psi`$ be a state all of whose function values and both of whose scalars lie in $`(0,10^{14}]`$, and let $`\lambda>0`$ with $`\mathcal T\Psi\ge\lambda\Psi`$. Then for both types and every $`d\ge3`$,

```math
V_{i,d}\ \ge\ 3\cdot10^{-18}\,c_i(\Psi)\,\lambda^{\,d-3}. \tag{6.6}
```

*Proof.* By Lemma 6.4, $`\Phi_4\ge\tfrac3{10000}\mathbb 1\ge\tfrac3{10000}\cdot10^{-14}\,\Psi`$. Apply Lemma 6.3 with $`d_0=4`$ and $`\kappa=3\cdot10^{-18}`$. $`\square`$

---

## 7. The certificates

This section proves, for two explicit states $`\Psi`$, the inequality $`\mathcal T\Psi\ge\lambda\Psi`$ needed in Corollary 6.5. Each proof reduces the inequality, which concerns all points of two intervals, to a finite list of inequalities between explicit rational numbers. The reduction is proved here (Lemmas 7.1 and 7.2). The finite list is then checked by exact rational arithmetic on a computer. That is the only computer-assisted step of the manuscript.

### 7.1 Spline states

**Definition 7.1.** A *knot set* consists of a finite set $`\mathcal K^{\rm low}\subset[0,\tfrac12]`$ containing $`0`$ and $`\tfrac12`$ and a finite set $`\mathcal K^{\rm up}\subset[\tfrac12,\tfrac34]`$ containing $`\tfrac12`$ and $`\tfrac34`$; put $`\mathcal K=\mathcal K^{\rm low}\cup\mathcal K^{\rm up}`$. A *spline state* with this knot set is a state $`\Psi=(v_A,c_A,v_B,c_B)`$ with $`c_A,c_B>0`$ such that, for each type $`i`$, the restriction of $`v_i`$ to the lower band extends to a continuous function $`v_i^{\rm low}`$ on $`[0,\tfrac12]`$ that is affine between consecutive points of $`\mathcal K^{\rm low}`$ and positive at the points of $`\mathcal K^{\rm low}`$, and the restriction of $`v_i`$ to the upper band extends to a continuous function $`v_i^{\rm up}`$ on $`[\tfrac12,\tfrac34]`$ that is affine between consecutive points of $`\mathcal K^{\rm up}`$ and positive at the points of $`\mathcal K^{\rm up}`$. The two extensions may have different values at $`\tfrac12`$.

A spline state is determined by its *nodal values* (the values of $`v_i^{\rm low}`$ on $`\mathcal K^{\rm low}`$ and of $`v_i^{\rm up}`$ on $`\mathcal K^{\rm up}`$) and its two scalars. Its functions are positive on the closed bands, and their largest and smallest values are attained at knots.

For a spline state the right sides of (6.3) and (6.4) are defined on the *closed* bands: for $`x\in[0,\tfrac12]`$ let $`(\mathcal T\Psi)^{\rm low}_i(x)`$ be the right side of (6.3), and for $`u\in[0,\tfrac14]`$ let $`(\mathcal T\Psi)^{\rm up}_i(u)`$ be the right side of (6.4). Let

```math
P(y)=\int_0^yv_B(v)\,dv\qquad(0\le y\le\tfrac34)
```

be the primitive of the type-$`B`$ function. $`P`$ is continuous, and on each closed interval between two consecutive points of $`\mathcal K`$ it coincides with a polynomial of degree at most two, because $`v_B`$ is affine there. In terms of $`P`$,

```math
(\mathcal T\Psi)^{\rm low}_i(x)=P(\beta)-P(\alpha),\qquad(\mathcal T\Psi)^{\rm up}_i(u)=\ell_i(u)\,c_A+2\bigl(P(\beta)-P(\alpha)\bigr), \tag{7.1}
```

where $`\alpha\le\beta`$ are the lower and upper limits of Table 6.1 at $`x`$, respectively at $`u`$ (with $`\alpha=\beta`$ on the region without integral). The limits and $`\ell_i`$ are continuous on the closed bands, so the functions (7.1) are continuous. For a real number $`\lambda`$ define the *residuals*

```math
R^{\rm low}_i(x)=(\mathcal T\Psi)^{\rm low}_i(x)-\lambda\,v^{\rm low}_i(x)\quad(0\le x\le\tfrac12),\qquad R^{\rm up}_i(u)=(\mathcal T\Psi)^{\rm up}_i(u)-\lambda\,v^{\rm up}_i(\tfrac12+u)\quad(0\le u\le\tfrac14). \tag{7.2}
```

By the definition of $`\mathcal T`$ and of the order of states,

```math
\mathcal T\Psi\ge\lambda\Psi\quad\Longleftarrow\quad R^{\rm low}_i\ge0\text{ on }[0,\tfrac12],\quad R^{\rm up}_i\ge0\text{ on }[0,\tfrac14],\quad\int_0^{3/4}v_i\ge\lambda\,c_i\qquad(i=A,B). \tag{7.3}
```

### 7.2 Breakpoints, the partition, and the two lemmas

**Table 7.1 (breakpoints).** These are the interior region boundaries of Table 6.1.

| type, band | variable | breakpoints |
|---|---|---|
| $`A`$, lower | $`x`$ | $`\frac{19}{52}`$ |
| $`B`$, lower | $`x`$ | $`\frac{25}{189},\ \frac{4823}{14240}`$ |
| $`A`$, upper | $`u`$ | $`\frac{187}{1196}`$ |
| $`B`$, upper | $`u`$ | $`\frac{1283}{336840},\ \frac{25}{189},\ \frac{2323}{14240}`$ |

By Table 6.1, between two consecutive breakpoints (or band ends) the free length $`\ell_i`$ and both limits are affine functions of the variable.

**Definition 7.2 (the partition $`\Pi`$).** Fix a knot set, a type $`i`$ and a band. Let $`\Pi`$ be the finite set of points of the closed band (in the variable $`x\in[0,\tfrac12]`$ for the lower band, $`u\in[0,\tfrac14]`$ for the upper band) consisting of:

* (a) the two ends of the band;
* (b) the breakpoints of Table 7.1 for this type and band;
* (c) the *output knots*: the points of $`\mathcal K^{\rm low}`$ for the lower band, the points $`u`$ with $`\tfrac12+u\in\mathcal K^{\rm up}`$ for the upper band;
* (d) the *preimages of the input knots*: for each region of Table 6.1 for this type and band, and for each of its two limits that is not constant on that region, the points of the region at which that limit takes a value in $`\mathcal K`$. (The region without integral contributes nothing.)

A *piece* of $`\Pi`$ is a closed interval between two consecutive points of $`\Pi`$.

**Lemma 7.1 (the residual is piecewise quadratic).** Let $`\Psi`$ be a spline state and $`\lambda`$ a real number. On every piece of $`\Pi`$, each of the functions (7.1) and each residual (7.2) coincides with a polynomial of degree at most two. The same holds for the pieces of any finite set of points of the band that contains $`\Pi`$.

*Proof.* **[supplied]** (The sources state this in one sentence.) A refinement of a partition only cuts pieces into smaller pieces, so it suffices to treat $`\Pi`$. Let $`I`$ be the interior of a piece; it lies in one region of Table 6.1, and on it $`\ell_i`$ and the two limits $`\alpha,\beta`$ are affine. Consider one limit, say $`\beta`$. If $`\beta`$ is constant on the region, then $`P\circ\beta`$ is constant on $`I`$. Otherwise, by (d), $`\beta`$ takes no value of $`\mathcal K`$ on $`I`$; since $`\beta`$ is continuous on the interval $`I`$, the intermediate value theorem shows that $`\beta(I)`$ lies between two consecutive points of $`\mathcal K`$, where $`P`$ is a polynomial of degree at most two; hence $`P\circ\beta`$ is a polynomial of degree at most two on $`I`$. The same holds for $`\alpha`$. By (c), $`I`$ contains no output knot, so $`v_i^{\rm low}`$, respectively $`u\mapsto v_i^{\rm up}(\tfrac12+u)`$, is affine on $`I`$. Hence each function in (7.1) and (7.2) is a polynomial of degree at most two on $`I`$, and by continuity on the closed piece. $`\square`$

**Lemma 7.2 (the Bernstein test).** Let $`q`$ be a real polynomial of degree at most two, let $`l<r`$, and put

```math
q_0=q(l),\qquad q_2=q(r),\qquad q_1=2\,q\bigl(\tfrac{l+r}2\bigr)-\tfrac12(q_0+q_2). \tag{7.4}
```

Then $`q\bigl(l+z(r-l)\bigr)=q_0(1-z)^2+2q_1z(1-z)+q_2z^2`$ for all real $`z`$. Consequently:

* (i) if $`q_0\ge0`$, $`q_2\ge0`$ and ($`q_1\ge0`$ or $`q_1^2\le q_0q_2`$), then $`q\ge0`$ on $`[l,r]`$;
* (ii) if $`p`$ is an affine function with $`p(l)=p_0>0`$ and $`p(r)=p_2>0`$, and $`\Lambda^-,\Lambda^+`$ are real numbers with
```math
\Lambda^-\ \le\ \frac{q_0}{p_0},\ \ \frac{2q_1}{p_0+p_2},\ \ \frac{q_2}{p_2}\ \le\ \Lambda^+, \tag{7.5}
```
then $`\Lambda^-p\le q\le\Lambda^+p`$ on $`[l,r]`$.

*Proof.* Both sides of the identity are polynomials of degree at most two in $`z`$ that agree at $`z=0,\tfrac12,1`$ (at $`z=\tfrac12`$ the right side is $`\tfrac14q_0+\tfrac12q_1+\tfrac14q_2=q(\tfrac{l+r}2)`$). (i) For $`0\le z\le1`$ the three functions $`(1-z)^2`$, $`2z(1-z)`$, $`z^2`$ are nonnegative, which settles the case $`q_1\ge0`$. If $`q_1<0`$ and $`q_1^2\le q_0q_2`$, then $`q_1+\sqrt{q_0q_2}\ge0`$ and $`q=\bigl(\sqrt{q_0}(1-z)-\sqrt{q_2}\,z\bigr)^2+2\bigl(q_1+\sqrt{q_0q_2}\bigr)z(1-z)\ge0`$. (ii) The affine function has the representation $`p(l+z(r-l))=p_0(1-z)^2+(p_0+p_2)z(1-z)+p_2z^2`$. By (7.5) the three coefficients of $`q-\Lambda^-p`$ in the basis $`(1-z)^2,\,2z(1-z),\,z^2`$, namely $`q_0-\Lambda^-p_0`$, $`q_1-\Lambda^-\tfrac{p_0+p_2}2`$, $`q_2-\Lambda^-p_2`$, are nonnegative, and so are those of $`\Lambda^+p-q`$. $`\square`$

### 7.3 The certificate at $`\lambda_0=\frac{1119}{2000}`$

**The witness.** The file `tower-absorbing-spline.json` (108,301 bytes; SHA-256 `bfbee8f23e0bc1da472b130df9db330c8e75ea2e71b03cb532ee18e5220f7ac6`) records a spline state $`\Psi^{(0)}`$ with the uniform knot set

```math
\mathcal K^{\rm low}=\bigl\lbrace \tfrac j{4800}:\ 0\le j\le2400\bigr\rbrace,\qquad\mathcal K^{\rm up}=\bigl\lbrace \tfrac j{4800}:\ 2400\le j\le3600\bigr\rbrace.
```

It is a JSON object with the fields `mesh` (the integer 4800), `lower_rate` (the string `1119/2000`) and `types`, a list of two records, type $`A`$ first. Each record has `parameters` (the four strings $`t_i`$, $`a_i`$, the gate intercept and the gate slope: `-187/1000, 299/250, 0, 0` for type $`A`$ and `-2323/10000, 178/125, 1/42, -9/50` for type $`B`$), `lower` (2,401 integers: the nodal values of $`v_i^{\rm low}`$ at $`x=j/4800`$, $`0\le j\le2400`$), `upper` (1,201 integers: the nodal values of $`v_i^{\rm up}`$ at $`x=j/4800`$, $`2400\le j\le3600`$; the first is the upper-band value at $`\tfrac12`$) and `scalar` (the integer $`c_i`$). In all it holds 7,206 positive integers. The scalars are $`c_A=10^{14}`$ and $`c_B=99776289296365`$; the largest nodal value is $`99776289296365`$ and the smallest is $`21261157470972`$.

**Proposition 7.3.** All nodal values and both scalars of $`\Psi^{(0)}`$ lie in $`(0,10^{14}]`$, and

```math
\mathcal T\Psi^{(0)}\ \ge\ \lambda_0\,\Psi^{(0)},\qquad\lambda_0=\frac{1119}{2000}.
```

*Proof (computer-assisted).* The first assertion is read off from the file. For the second, by (7.3), Lemma 7.1 and Lemma 7.2(i) it suffices to verify the following finite list $`\mathfrak L_0`$ of inequalities, in which all numbers are rational numbers computed exactly from the 7,206 integers by the formulas (7.1), (7.2), (7.4) and Table 6.1, with $`\lambda=\lambda_0`$:

* **(S)** for $`i=A,B`$: $`\int_0^{3/4}v_i\ge\lambda_0c_i`$ (the integral is the sum of the trapezoid areas between consecutive knots);
* **(E)** for each type, each band and each point $`\pi`$ of a partition: $`R(\pi)\ge0`$;
* **(M)** for each type, each band and each piece $`[\pi,\pi']`$ of that partition: the number $`q_1=2R\bigl(\tfrac{\pi+\pi'}2\bigr)-\tfrac12\bigl(R(\pi)+R(\pi')\bigr)`$ satisfies $`q_1\ge0`$ or $`q_1^2\le R(\pi)R(\pi')`$.

Here the partition is $`\Pi`$ of Definition 7.2 or any finite set containing it. Indeed, if (E) and (M) hold then by Lemma 7.1 the residual is on each piece a polynomial of degree at most two, to which Lemma 7.2(i) applies; so all four residuals are nonnegative on their closed bands, and (S) supplies the scalar rows of (7.3).

The list was evaluated in exact rational arithmetic by the programs 1 and 3 below, on two different partitions; either evaluation alone proves the proposition. Program 2 reaches the same conclusion by a different finite method. (Appendix A gives names, hashes, commands and outputs.)

1. *The stored verifier* `tower_absorbing_spline.py`. It uses the partition $`\Pi^{\rm ver}`$ described below, with $`4491+2630`$ pieces for type $`A`$ (lower, upper band) and $`4818+3017`$ pieces for type $`B`$, in all $`14{,}956`$ pieces. It tests every inequality of (S), (E), (M) by an assertion, so that it stops with an error if one of them fails; it ran to its end, and it reports that the smallest of all the numbers $`R(\pi)`$ and $`q_1`$ is $`\tfrac{316368572392211}{1068000}>0`$. In particular the alternative $`q_1^2\le R(\pi)R(\pi')`$ in (M) is never needed.
2. *A second program by the same author*, `check_absorbing_interval.py`, which does not use Lemmas 7.1 and 7.2. It bisects the cells of the mesh into $`343{,}678`$ subintervals and on each subinterval bounds the row from below by integrating only over the interval common to all points of the subinterval (with the free length treated in the same way), and compares this lower bound with $`\lambda_0`$ times the maximum of $`v_i`$ on the subinterval. It reports that all comparisons and both scalar rows hold. Because it is by the same author as the witness and the first program, it is a self-check and not an independent review.
3. *A checker written separately for this manuscript*, `check_certificates.py`, coded from (6.2) to (6.5), Table 7.1 and Definition 7.2. It uses the partition $`\Pi`$ itself: $`4491+2630+4818+2986=14{,}925`$ pieces. It confirms (S), (E) and (M) with $`q_1\ge0`$ on every piece. It also confirms on every piece, by the exact identity $`q\bigl(l+\tfrac{r-l}4\bigr)=\tfrac18\bigl(3q(l)+6q(\tfrac{l+r}2)-q(r)\bigr)`$ valid for polynomials of degree at most two, that the row is one quadratic there; this is a consistency test of Lemma 7.1, not a replacement for its proof.

For (S) the exact values are $`\int_0^{3/4}v_A=\tfrac{537133718726587153}{9600}`$, which exceeds $`\lambda_0c_A`$ by $`\tfrac{13718726587153}{9600}`$, and $`\int_0^{3/4}v_B=\tfrac{178644031034987571}{3200}`$, which exceeds $`\lambda_0c_B`$ by $`\tfrac{182507151027}{128}`$. $`\square`$

**The partition $`\Pi^{\rm ver}`$ of the stored verifier.** **[supplied]** (This paragraph records what the source code of the stored verifier does; it was established by reading the code and by comparing the two partitions point by point.) For the lower band of type $`i`$ the program forms the four affine functions $`0`$, $`\tfrac34`$, $`\tfrac1{42}-\tfrac9{50}x`$ (the function $`0`$ for type $`A`$) and $`\tfrac12+f_i(x)`$; for the upper band the five affine functions $`0`$, $`\tfrac12`$, $`h_i(u)`$, $`h_i(u)+\tfrac12`$ and $`\tfrac1{21}-\tfrac9{25}u`$ (the function $`0`$ for type $`A`$). Its partition consists of the band ends, the output knots, every point of the band at which two of these functions with different slopes are equal, and every point of the band at which one of the non-constant functions takes a knot value (a value in $`\mathcal K`$ for the lower band; a value $`2(z-\tfrac12)`$ with $`z\in\mathcal K^{\rm up}`$ for the upper band, which is the same as $`\tfrac12+\tfrac s2\in\mathcal K^{\rm up}`$ for the value $`s`$). By Table 6.1 every limit is, on each region, one of these functions composed with $`s\mapsto\tfrac12+\tfrac s2`$ where applicable, and every breakpoint of Table 7.1 is a point where two of them are equal. Hence $`\Pi\subset\Pi^{\rm ver}`$, and Lemma 7.1 applies to $`\Pi^{\rm ver}`$. A direct comparison shows that $`\Pi^{\rm ver}=\Pi`$ for both bands of type $`A`$ and for the lower band of type $`B`$, and that for the upper band of type $`B`$ the set $`\Pi^{\rm ver}\setminus\Pi`$ has exactly 31 points: 30 points with $`u<\tfrac{1283}{336840}`$ (the region without integral), and the point $`u=\tfrac{53783}{336840}`$ at which $`h_B(u)=\tfrac1{21}-\tfrac9{25}u`$ (there $`g_B(u)=0`$, so nothing changes at that point). This accounts for $`3017-2986=31`$.

### 7.4 The certificate at $`\lambda_1=\frac{2797562789}{5000000000}`$

**The witness.** The file `absorbing-profile-bracket-vector.json` (54,432 bytes; SHA-256 `e049b9261d4fae7d7a625b631e4def0c5a5d583036b010fb034330ab62bb4879`) records a spline state $`\Psi^{(1)}`$ whose knot set is the uniform mesh of step $`\tfrac1{2400}`$ together with ten additional knots:

```math
\mathcal K^{\rm low}=\bigl\lbrace \tfrac j{2400}:0\le j\le1200\bigr\rbrace\cup\bigl\lbrace \tfrac{187}{1196},\tfrac{19}{52},\tfrac{25}{189},\tfrac{2323}{14240},\tfrac{4823}{14240}\bigr\rbrace,\qquad\mathcal K^{\rm up}=\bigl\lbrace \tfrac j{2400}:1200\le j\le1800\bigr\rbrace\cup\bigl\lbrace \tfrac12+u:\ u\in\lbrace \tfrac{187}{1196},\tfrac{25}{189},\tfrac{2323}{14240},\tfrac{1283}{336840},\tfrac{53783}{336840}\rbrace\bigr\rbrace. \tag{7.6}
```

So $`\mathcal K^{\rm low}`$ has 1,206 points and $`\mathcal K^{\rm up}`$ has 606 points. (The additional lower knots are the points where $`\tfrac12+f_A`$ or $`\tfrac12+f_B`$ equals $`\tfrac12`$ or $`\tfrac34`$ and the point where $`g_B`$ becomes $`0`$; the additional upper knots are the upper breakpoints of Table 7.1 and the point $`\tfrac12+\tfrac{53783}{336840}`$.) The file is a JSON object with the fields `mesh` (the integer 2400), `values` (two lists, type $`A`$ first, each of 1,812 positive integers: the nodal values at the points of $`\mathcal K^{\rm low}`$ in increasing order followed by the nodal values at the points of $`\mathcal K^{\rm up}`$ in increasing order) and `scalars` (the two integers $`c_A=10^{14}`$, $`c_B=99776288798287`$). The largest nodal value is $`99776288798287`$ and the smallest is $`21261154537909`$. The file does not record its knots or the parameters: it is to be read with the knot set (7.6) and the order of values just stated, and (7.6) is part of the certificate (it is normative). Built from (7.6) and the file alone, the knot set equals the one the stored program computes and reproduces the numbers $`\Lambda^-`$ and $`\Lambda^+`$ below exactly; this was checked by a separate verifier of version 1.

**Proposition 7.4.** All nodal values and both scalars of $`\Psi^{(1)}`$ lie in $`[21261154537909,\ 10^{14}]`$, and

```math
\lambda_1\,\Psi^{(1)}\ \le\ \mathcal T\Psi^{(1)}\ \le\ \lambda_1^+\,\Psi^{(1)},\qquad\lambda_1=\frac{2797562789}{5000000000},\quad\lambda_1^+=\frac{2797575403}{5000000000}.
```

*Proof (computer-assisted).* The first assertion is read off from the file. For the second, apply Lemma 7.1 with $`\lambda=0`$: on each piece $`[\pi,\pi']`$ of a partition containing $`\Pi`$, the row $`q=(\mathcal T\Psi^{(1)})_i`$ is a polynomial of degree at most two and $`p=v_i`$ is affine and positive. Form the three *comparison numbers* of (7.5): $`q(\pi)/p(\pi)`$, $`q(\pi')/p(\pi')`$ and $`\bigl(4q(\tfrac{\pi+\pi'}2)-q(\pi)-q(\pi')\bigr)/\bigl(p(\pi)+p(\pi')\bigr)`$. Let $`\Lambda^-`$ and $`\Lambda^+`$ be the smallest and the largest of all comparison numbers of all pieces of both bands of both types and of the two scalar ratios $`\int_0^{3/4}v_i\,/\,c_i`$. (These two numbers depend on the partition that is used.) By Lemma 7.2(ii), $`\Lambda^-\Psi^{(1)}\le\mathcal T\Psi^{(1)}\le\Lambda^+\Psi^{(1)}`$. So it suffices that, for one partition containing $`\Pi`$, $`\Lambda^-\ge\lambda_1`$ and $`\Lambda^+\le\lambda_1^+`$; this is a finite list of inequalities between exactly computed rational numbers.

The stored verifier `bound_absorbing_profile.py` evaluates the comparison numbers on its partition $`\Pi^{\rm ver}`$ (built as in Section 7.3 from the knot set (7.6); $`2255+1323+2419+1517=7{,}514`$ pieces) and prints, for its extremes, $`\lfloor10^{10}\Lambda^-\rfloor/10^{10}=\lambda_1`$ and $`\lceil10^{10}\Lambda^+\rceil/10^{10}=\lambda_1^+`$, which gives both inequalities. The checker written for this manuscript evaluates the comparison numbers on $`\Pi`$ itself ($`2255+1323+2419+1502=7{,}499`$ pieces; here $`\Pi^{\rm ver}\setminus\Pi`$ consists of 15 points of the region without integral) and finds for the extremes on $`\Pi`$

```math
\Lambda^-=\frac{1523870781112673989911487}{2723568505795285817873400}\ \ge\ \lambda_1,\qquad\Lambda^+=\frac{106128680059507812107623}{189679749026687994431700}\ \le\ \lambda_1^+ ,
```

with the same floor and ceiling at the tenth decimal. (Decimally $`\Lambda^-=0.55951255783\ldots`$ and $`\Lambda^+=0.55951508057\ldots`$, both rounded down.) $`\square`$

### 7.5 The first witness at a larger rate

**Proposition 7.5.** Let $`\lambda_0^*=\dfrac{459057877794459901227749}{820459007064394740000000}`$ ($`=0.5595134843323\ldots`$, rounded down). Then

```math
\mathcal T\Psi^{(0)}\ \ge\ \lambda_0^*\,\Psi^{(0)}.
```

In particular $`\mathcal T\Psi^{(0)}\ge\lambda_2\,\Psi^{(0)}`$ with $`\lambda_2=\dfrac{5595134843}{10^{10}}`$, and $`\mathcal T\Psi^{(0)}\ge\lambda_1\Psi^{(0)}`$, because $`\lambda_1<\lambda_2\le\lambda_0^*`$.

*Proof (computer-assisted).* The method is that of the proof of Proposition 7.4, applied to $`\Psi^{(0)}`$. By Lemma 7.1 with $`\lambda=0`$, on each piece $`[\pi,\pi']`$ of the partition $`\Pi`$ built from the knot set of Section 7.3, the row $`q=(\mathcal T\Psi^{(0)})_i`$ is a polynomial of degree at most two, and $`p=v_i`$ is affine and positive. By Lemma 7.2(ii) it suffices that all comparison numbers of all pieces of both bands of both types, and the two scalar ratios $`\int_0^{3/4}v_i\,/\,c_i`$, are at least $`\lambda_0^*`$; this is a finite list of inequalities between exactly computed rational numbers. The checker `check_certificates.py` (program 3 of Section 7.3; Appendix A.4) evaluates exactly these numbers on $`\Pi`$ ($`14{,}925`$ pieces) and reports their smallest value as $`\lambda_0^*`$. The two scalar ratios are $`\tfrac{537133718726587153}{960000000000000000}`$ and $`\tfrac{178644031034987571}{319284125748368000}`$, both larger. The comparisons $`\lambda_1<\lambda_2\le\lambda_0^*<\tfrac{5595134844}{10^{10}}`$ are exact. $`\square`$

Two programs of a separate verifier of version 1, which are not part of the packet, confirm this. An exact test (necessary and sufficient on each piece) shows that $`\lambda_0^*`$ is the largest $`\Lambda`$ with $`\mathcal T\Psi^{(0)}\ge\Lambda\Psi^{(0)}`$; the ratio of the row to $`v_B`$ equals $`\lambda_0^*`$ at the point $`u=\tfrac{25}{189}`$ of the upper band of type $`B`$. An interval-enclosure program that uses no polynomial structure proves $`\mathcal T\Psi^{(0)}\ge\lambda_1\Psi^{(0)}`$ on $`2{,}820{,}790`$ subintervals. The stored verifier of the certificate's author tests only the rate $`\lambda_0`$ and does not print $`\lambda_0^*`$.

Proposition 7.5 is used only in the alternative proof of Theorem 1′ (Section 8.2), in Remark 8.2 and in Remark 8.4. Theorems 1 and 1′, as proved in Section 8.2, do not depend on it.

### 7.6 What these computations establish and what they do not

* They establish the finitely many exact rational inequalities listed in the proofs of Propositions 7.3, 7.4 and 7.5. With Lemmas 7.1 and 7.2, which are proved above, these imply the inequalities $`\mathcal T\Psi\ge\lambda\Psi`$ (and, for Proposition 7.4, $`\mathcal T\Psi\le\lambda_1^+\Psi`$) at every point of both bands. No sampling is involved, and no finite check is used in place of a proof of a statement about infinitely many points.
* They do not establish, and are not used for, Lemma A, Lemma B, the transfer theorem, the volume recursion or the initial domination. Those are proved in the text.
* No floating-point number enters any checked inequality. (The stored programs also print a decimal value of the constant computed in floating point; that printed value is not used here. The decimals of Section 0 were computed separately with 60-digit decimal arithmetic and are stated with their rounding direction; those added in version 2 were computed with 80-digit decimal arithmetic, Appendix A.6.)
* The witness vectors were found by a floating-point iteration and rounded to integers. This does not affect validity: any positive spline state that passes the exact test is a certificate.
* The computations are not checked by a proof assistant. Their trustworthiness rests on exact rational arithmetic of the standard library of the programming language, on the agreement of the programs listed above, and on the reader's inspection of the short programs.

### 7.7 Files, replay commands and replay results (summary; full details in Appendix A)

| object | file | SHA-256 |
|---|---|---|
| witness $`\Psi^{(0)}`$ | `tower-absorbing-spline.json` | `bfbee8f23e0bc1da472b130df9db330c8e75ea2e71b03cb532ee18e5220f7ac6` |
| stored verifier for $`\lambda_0`$ | `tower_absorbing_spline.py` | `759ccef4918a3eaa711a9fd9e7df2a9557cb68eb0184441c8d3e5487aa1d0507` |
| helper module of both stored verifiers | `tower_linear_profile.py` | `dc2c159ea1109ff8359556b00a850b66c09938de8386c495e3d5cdbaff0ccf1d` |
| witness $`\Psi^{(1)}`$ | `absorbing-profile-bracket-vector.json` | `e049b9261d4fae7d7a625b631e4def0c5a5d583036b010fb034330ab62bb4879` |
| stored verifier for $`\lambda_1`$ | `bound_absorbing_profile.py` | `d88c1d791c38e03d4e4b5e7471bd868ddc6ace39bed24635a206d13086f987ba` |
| checker written for this manuscript | `check_certificates.py` | `68f8c6dc794ca05083fecf2c39724c15f9e523691ea2b56d67b4610114ace04e` |

The replay commands are (the first two from the directory that holds the stored verifiers and the witnesses, with the helper module in the sibling directory `constructions`; the third from the directory `manuscript-checks`):

```sh
python3 -I -B tower_absorbing_spline.py --file tower-absorbing-spline.json
python3 -B -E -s bound_absorbing_profile.py --file absorbing-profile-bracket-vector.json
python3 -I -B check_certificates.py <path of tower-absorbing-spline.json> <path of absorbing-profile-bracket-vector.json>
```

Results of the replays made for this manuscript on 28 November 2026 with CPython 3.14.10 (standard library only, no file written):

* The first command ended without an assertion failure and printed `lambda_lower` $`=`$ `1119/2000`, the piece counts $`4491,2630,4818,3017`$ and the smallest Bernstein coefficient $`\tfrac{316368572392211}{1068000}`$. The SHA-256 of its output, `167b3b8d86e6cf138e46c45595ee5e4f48f30a6f19c61a5a4e07c0e6b24555f0`, equals that of the output stored with the certificate.
* The second command printed `lambda_lower` $`=`$ `2797562789/5000000000`, `lambda_upper` $`=`$ `2797575403/5000000000` and the piece counts $`2255,1323,2419,1517`$. The SHA-256 of its output, `526d92013137315daef44fac0eb8de7fc11f11228ea49aa91fd6d96cc5a6b400`, equals that of the stored output.
* The third command ended without an assertion failure and reported a pass for both certificates on the partition $`\Pi`$ ($`14{,}925`$ and $`7{,}499`$ pieces).

For version 2 the three commands, the interval program of Appendix A.3 and `check_numbers.py` were run again on 28 November 2026 at about 5:21 PM Pacific (01:21 UTC on 29 November) with the same interpreter. All ended without an assertion failure, and the SHA-256 of each standard output equals the stored value (Appendix A.6).

All these programs enforce their inequalities with `assert` statements. They must never be run with the interpreter option `-O` (or with the environment variable `PYTHONOPTIMIZE` set): the assertions would then be skipped, and a normal-looking result would be printed without any check. The commands above do not pass `-O`, and the options `-I` and `-E` make the interpreter ignore the environment.

---

## 8. Assembly

### 8.1 From a certificate to the theorem

**Proposition 8.1.** Let $`\Psi`$ be a state all of whose function values and both of whose scalars lie in $`(0,10^{14}]`$, and let $`0<\lambda<1`$ with $`\mathcal T\Psi\ge\lambda\Psi`$. Then:

* (a) $`V_{i,d}\ge3\cdot10^{-18}\,c_i(\Psi)\,\lambda^{d-3}`$ for both types and every $`d\ge3`$;
* (b) for every fixed $`d\ge3`$ and each type $`i`$ there is $`N_0(d)`$ such that for all $`N\ge N_0(d)`$
```math
r_3(N)\ \ge\ N\,(\ln N)^{-(d-1)}\exp\Bigl(-2\sqrt{\tfrac2d\,\ln(1/V_{i,d})\,\ln N}\Bigr);
```
* (c) $`\displaystyle\limsup_{N\to\infty}\frac{\ln(N/r_3(N))}{\sqrt{\ln N}}\le2\sqrt{2\ln(1/\lambda)}`$.

*Proof.* (a) is Corollary 6.5.

(b) Fix $`d\ge3`$ and a type $`i`$, and put $`S=S^i_d`$, $`V=V_{i,d}`$. By (a), $`V>0`$; and $`V\le\tfrac34<1`$ because the first coordinate of every point of $`S`$ lies in $`(0,\tfrac34)`$. By Lemma 4.2 the hypotheses of Theorem 5.1 hold with $`S^\rho=S^{i,\rho}_d`$, $`E_\rho=\mathcal E^{i,\rho}_d`$, $`c=c_d`$, $`M=M_d`$, $`K=2(d-1)`$ and $`C_*=8^d`$: indeed (B1) gives $`|S\setminus S^\rho|\le12\rho\le C_*\rho`$, (B2) gives $`0\le E_\rho\le8^d\rho^{-2(d-1)}=C_*\rho^{-K}`$, and (B3) is (T2). Theorem 5.1 gives the assertion, with $`K/2=d-1`$.

(c) Use type $`A`$. By (b) and Corollary 5.2, for every fixed $`d\ge3`$,

```math
\limsup_{N\to\infty}\frac{\ln(N/r_3(N))}{\sqrt{\ln N}}\ \le\ 2\sqrt{\frac2d\,\ln\frac1{V_{A,d}}} . \tag{8.1}
```

By (a), $`V_{A,d}\ge c_0\lambda^d`$ with $`c_0=3\cdot10^{-18}c_A(\Psi)\lambda^{-3}>0`$, so $`\tfrac2d\ln(1/V_{A,d})\le2\ln(1/\lambda)+\tfrac2d\ln(1/c_0)`$. The left side of (8.1) does not depend on $`d`$. Letting $`d\to\infty`$ on the right gives (c). $`\square`$

**The order of limits.** In (8.1) the dimension $`d`$ is fixed while $`N\to\infty`$; the threshold $`N_0(d)`$ of (b) and the power of $`\ln N`$ depend on $`d`$. Only after the upper limit in $`N`$ has been taken is $`d`$ sent to infinity. No statement uniform in $`d`$ is made or needed.

### 8.2 Proofs of Theorem 1 and Theorem 1′

*Proof of Theorem 1.* By Proposition 7.3 the state $`\Psi^{(0)}`$ has all its function values (they lie between the smallest and the largest nodal value) and both scalars in $`(0,10^{14}]`$ and satisfies $`\mathcal T\Psi^{(0)}\ge\lambda_0\Psi^{(0)}`$. Proposition 8.1(c) with $`\lambda=\lambda_0`$ gives (0.2). The equivalence with (0.3) was explained in Section 0. $`\square`$

*Proof of Theorem 1′.* By Proposition 7.4 the state $`\Psi^{(1)}`$ has all its function values and both scalars in $`(0,10^{14}]`$ and satisfies $`\mathcal T\Psi^{(1)}\ge\lambda_1\Psi^{(1)}`$. Proposition 8.1(c) with $`\lambda=\lambda_1`$ gives the statement. $`\square`$

(Alternatively, by Proposition 7.5 the state $`\Psi^{(0)}`$ satisfies $`\mathcal T\Psi^{(0)}\ge\lambda_1\Psi^{(0)}`$, and Proposition 8.1(c) with $`\Psi^{(0)}`$ and $`\lambda=\lambda_1`$ gives the statement again. So Theorem 1′ also follows from the first witness alone.)

**Remark 8.2 (a smaller constant from the first witness).** By Proposition 7.5 and Proposition 8.1(c) with $`\Psi=\Psi^{(0)}`$ and $`\lambda=\lambda_2=\tfrac{5595134843}{10^{10}}`$, the statement of Theorem 1 holds with the constant $`C_2=2\sqrt{2\ln(1/\lambda_2)}`$, where $`2.155342480247<C_2<2.155342480248`$ (rounded down and rounded up at the twelfth decimal). It is smaller than $`C_1`$ by $`0.000003073113\ldots`$ (rounded down). We record it as a remark: the statements of Theorems 1 and 1′ are kept as they were verified in version 1, and $`C_2`$ is recorded here as a remark. Only the constant of a one-sided lower bound is affected.

The chain of dependencies of Theorem 1 is: Definition 2.1; Lemma 3.1 and Corollary 3.2; Lemma 4.2; Theorem 5.1 and Corollary 5.2; Lemmas 6.1 to 6.4 and Corollary 6.5; Lemmas 7.1, 7.2 and Proposition 7.3; Proposition 8.1. The proof of Theorem 1′ replaces Proposition 7.3 by the lower half of Proposition 7.4 (or by Proposition 7.5) and changes nothing else. For a concrete instance of (a): since $`c_A(\Psi^{(0)})=10^{14}`$, one has $`V_{A,d}\ge3\cdot10^{-4}\,\lambda_0^{\,d-3}`$ for every $`d\ge3`$.

### 8.3 Proof of Corollary 2

**[supplied]** (The sources give this argument in one paragraph for the single-type tower.) Let $`q\ge3`$ be odd and write $`a_n=r_3\bigl((\mathbb Z/q\mathbb Z)^n\bigr)\ge1`$. (In version 1 this sequence was called $`\rho_n`$; it is renamed to avoid a clash with the trim parameter $`\rho`$, and the progression-free sets below are called $`\mathcal P`$ to avoid a clash with the type $`A`$.)

*Step 1: the limit exists.* If $`\mathcal P\subset(\mathbb Z/q\mathbb Z)^n`$ and $`\mathcal P'\subset(\mathbb Z/q\mathbb Z)^{n'}`$ contain no triple $`x,x+r,x+2r`$ with $`r\ne0`$, then neither does $`\mathcal P\times\mathcal P'`$: such a triple in $`\mathcal P\times\mathcal P'`$ with $`r=(r_1,r_2)\ne0`$ projects to triples $`x,x+r,x+2r`$ in $`\mathcal P`$ and in $`\mathcal P'`$, and $`r_1\ne0`$ or $`r_2\ne0`$. Hence $`a_{n+n'}\ge a_na_{n'}`$, and by Fekete's lemma $`\lim_na_n^{1/n}`$ exists and equals $`\sup_na_n^{1/n}`$.

*Step 2: a lower bound for $`a_{dm}`$.* Let $`\Psi`$, $`\lambda`$ be as in Proposition 8.1. Fix $`d\ge3`$, put $`S=S^A_d`$, and fix $`\rho\in(0,\tfrac12]`$ so small that $`|S^{A,\rho}_d|>0`$ (possible by (B1) and Proposition 8.1(a)). Write $`S^\rho=S^{A,\rho}_d`$, $`E=\mathcal E^{A,\rho}_d`$, $`c=c_d`$, $`M=M_d`$, and let $`R=R_d(\rho)`$ be the bound for $`E`$. Let $`m\ge1`$, $`D=dm`$, $`\Omega=(S^\rho)^m\subset\mathbb T^D`$, and $`\mathbf E(X)=\sum_{j=1}^mE(X^{(j)})\in[0,mR]`$ for $`X\in\Omega`$. Let $`\Lambda_q=\bigl(\tfrac1q\mathbb Z/\mathbb Z\bigr)^D\subset\mathbb T^D`$; it is a subgroup isomorphic to $`(\mathbb Z/q\mathbb Z)^D`$. For $`\alpha\in\mathbb T^D`$ the number of $`\xi\in\Lambda_q`$ with $`\alpha+\xi\in\Omega`$ has integral $`q^D|\Omega|`$ over $`\alpha`$, so for some $`\alpha`$ the set $`\Xi=\lbrace \xi\in\Lambda_q:\alpha+\xi\in\Omega\rbrace`$ has at least $`q^D|S^\rho|^m`$ elements. Cut $`[0,mR]`$ into at most $`mR/w+1`$ half-open intervals of length $`w=\tfrac{c}{4q^2}`$. For one of them, say $`J`$, the set $`\mathcal P=\lbrace \xi\in\Xi:\ \mathbf E(\alpha+\xi)\in J\rbrace`$ satisfies

```math
|\mathcal P|\ \ge\ \frac{q^D\,|S^\rho|^m}{4q^2mR/c+1} .
```

*Step 3: $`\mathcal P`$ contains no nontrivial progression.* Suppose $`\xi,\xi+r,\xi+2r\in\mathcal P`$ with $`r\in\Lambda_q\setminus\lbrace 0\rbrace`$. The points $`X_k=\alpha+\xi+(k-1)r`$ $`(k=1,2,3)`$ form a torus 3-progression in $`\Omega`$, so by (B3), blockwise, $`\Delta\mathbf E\ge c\|M(X_3-X_1)\|^2=c\|2Mr\|^2`$. Some coordinate of $`r`$ is the class of $`\tfrac bq`$ with an integer $`b\not\equiv0\pmod q`$. Since $`M`$ is a power of two and $`q`$ is odd, $`2Mb\not\equiv0\pmod q`$, so $`\|2M\tfrac bq\|_{\mathbb T}\ge\tfrac1q`$ and $`\Delta\mathbf E\ge c/q^2`$. But the three values of $`\mathbf E`$ lie in $`J`$, so $`\Delta\mathbf E<2w=\tfrac c{2q^2}`$. Contradiction.

*Step 4: limits.* By Steps 1 to 3, for every $`m\ge1`$,

```math
\lim_{n\to\infty}a_n^{1/n}\ \ge\ a_{dm}^{1/(dm)}\ \ge\ q\,|S^\rho|^{1/d}\Bigl(\frac{4q^2mR}c+1\Bigr)^{-1/(dm)} .
```

Let $`m\to\infty`$ (with $`d,\rho`$ fixed): the limit is at least $`q|S^\rho|^{1/d}\ge q\,(V_{A,d}-12\rho)^{1/d}`$, for every sufficiently small $`\rho`$. Let $`\rho\to0`$: it is at least $`q\,V_{A,d}^{1/d}\ge q\,c_0^{1/d}\lambda`$ with $`c_0`$ as in the proof of Proposition 8.1(c). Let $`d\to\infty`$: it is at least $`q\lambda`$. With $`\Psi^{(0)},\lambda_0`$ (Proposition 7.3) this is Corollary 2; with $`\Psi^{(1)},\lambda_1`$ (Proposition 7.4) it is the second statement of Corollary 2. $`\square`$

With $`\Psi^{(0)}`$ and $`\lambda_2=\tfrac{5595134843}{10^{10}}`$ (Proposition 7.5) the same argument gives $`\lim_na_n^{1/n}\ge\lambda_2 q`$. Remark 0.2 compares these bases with known and claimed ones.

### 8.4 The growth rate of this profile is bracketed

**Remark 8.4.** **[supplied]** The upper half of Proposition 7.4 is not used in any theorem above. It shows how much could be gained by refining the certificate for this same profile. Let $`\nu=21261154537909`$ be the smallest entry of $`\Psi^{(1)}`$. Since every entry of $`\Phi_2`$ is at most $`\tfrac12`$, we have $`\Phi_2\le\tfrac1{2\nu}\Psi^{(1)}`$, and by Lemma 6.1, Lemma 6.2 and $`\mathcal T\Psi^{(1)}\le\lambda_1^+\Psi^{(1)}`$, induction gives $`\Phi_{2+n}\le\tfrac1{2\nu}(\lambda_1^+)^n\Psi^{(1)}`$ for all $`n\ge0`$. Reading off the scalar entries, and using $`c_i\le10^{14}<6\nu`$,

```math
V_{i,d}\ \le\ 3\,(\lambda_1^+)^{\,d-1}\qquad(d\ge1,\ i=A,B).
```

Together with Proposition 8.1(a) for $`\Psi^{(0)}`$ and the rate $`\lambda_2=\tfrac{5595134843}{10^{10}}`$ of Proposition 7.5 (version 1 used $`\Psi^{(1)}`$ and $`\lambda_1`$ here, which gives the weaker lower end $`\lambda_1`$),

```math
\lambda_2\ \le\ \liminf_{d\to\infty}V_{i,d}^{1/d}\ \le\ \limsup_{d\to\infty}V_{i,d}^{1/d}\ \le\ \lambda_1^+ ,\qquad 0.5595134843\le\ \cdot\ \le0.5595150806 .
```

Consequently the constants $`2\sqrt{(2/d)\ln(1/V_{i,d})}`$ that Corollary 5.2 delivers for this profile have all their limit points, as $`d\to\infty`$, in the interval $`\bigl[2\sqrt{2\ln(1/\lambda_1^+)},\ C_2\bigr]`$, where $`2.155337185471<2\sqrt{2\ln(1/\lambda_1^+)}<2.155337185472`$ (rounded down and up) and $`C_2<2.155342480248`$ (Remark 8.2). So a finer certificate for this profile cannot bring the limiting constant below $`2.155337`$. This is a statement about the one profile (2.1), (2.2) and the transfer of Section 5. It is not an optimality statement for the method.

The upper half of Proposition 7.4 has been checked only by the piecewise-quadratic method of Lemma 7.2(ii), in three programs (the stored verifier, the checker of this manuscript, and a program of a separate verifier of version 1); no check without polynomial structure was made for it. It is used in this remark and nowhere else.

---

## 9. Context and credit

**Caution about this section.** Version 1 was written without network access. For version 2 the statements of this section and of Remark 0.2 about the public record were corrected from a bounded comparison with the public record made between 22:58:29 and 23:26:11 UTC on 28 November 2026 (the packet's priority check, Appendix A.7). In addition, the arXiv records cited in Sections 9.1 and 9.5 and in Remark 0.2, and three public notes quoted in Section 9.2, were read again between about 01:10 and 01:20 UTC on 29 November 2026; the git blob identifiers of the three notes agree with those recorded by the priority check. Claims of other researchers are quoted as their authors state them, and none of their proofs was verified here. It was checked again on 29 November 2026 (Section 9.4).

### 9.1 Earlier constants

Behrend [1] proved (0.2) with the constant $`2\sqrt{2\ln2}`$. Elkin [2] and Green and Wolf [3] improved Behrend's bound by a factor that is a power of $`\ln N`$, without changing the constant. The first improvement of the constant is due to Hunter [5] (arXiv, 29 January 2024), with the constant $`2\sqrt{\ln(32/9)}=2.252564161539\ldots`$ (rounded down). It builds on a planar construction of Elsholtz, Proske and Sauermann [8] (arXiv, 23 January 2024), who had broken the barrier $`\tfrac12`$ for $`(\mathbb Z/m\mathbb Z)^n`$ (see Remark 0.2). The joint paper of Elsholtz, Hunter, Proske and Sauermann [4] (arXiv, 18 June 2024) replaces both preprints and improves the constant to $`2\sqrt{\ln(24/7)}`$.

In the language of this manuscript these results correspond to growth rates $`\lambda`$ through $`C=2\sqrt{2\ln(1/\lambda)}`$: Behrend's constant is $`\lambda=\tfrac12`$ (the block $`(0,\tfrac12)^d`$; see Remark 5.3), Hunter's is $`\lambda=\sqrt{9/32}=0.530330\ldots`$, and the constant of [4] is $`\lambda=\sqrt{7/24}=0.540061\ldots`$ (both rounded down), coming from a planar torus block of area $`\tfrac7{24}`$. Theorems 1 and 1′ correspond to $`\lambda_0=0.5595`$ and $`\lambda_1=0.5595125578`$.

The method of Section 5, namely a product of many copies of a fixed block in a torus, a thin shell of a quadratic-type energy, and a line with a random direction and intercept, is the method of [4] and of Hunter [5]. Theorem 5.1 is a version of it for a block that carries a trimmed energy of polynomial range and an integer multiplier.

### 9.2 Related public work, and the public record

The sources of this manuscript were produced on 28 November 2026, a day on which other researchers published related work on Erdős Problem 142 in public repositories and in public notes. Version 1 relied on the campaign's comparison note (file `TOWER-COMPARISON.md`, Appendix A.5), which was closed at 20:06 UTC and did not cover the profile of this manuscript. Version 2 rests on the later priority check described in the caution above. It listed the branches of 20 named public repositories (one of these names does not exist), read the documents of the Erdős 142 branches of 11 of them (457 documents, scanned for constants, rates and method terms), and consulted arXiv, the problem's public page and one public claims registry. Those public notes were not read, and not every public repository was enumerated. Times below are commit dates, which are set by the authors' machines. No outside proof was verified.

**Public ingredients of Sections 2 and 3, and whom to credit.**

* *The planar signed geometry*: a lower and an upper band of the outer coordinate, signed angular representatives, the exclusion of an upward carry, and planar blocks whose areas approach $`\tfrac{17-6\sqrt2}{28}`$. Credit CubeJerry (a signed six-width family [P1], commit date 12:44:39 UTC) and Deldor14 (an oriented polygon, in public notes) jointly. Deldor14's growing-clip note [P2] says that "the planar seed comes from the Deldor14 oriented polygon and the signed geometry developed with CubeJerry", and Eilamc14 writes of "the signed polygon of CubeJerry and Deldor14" [P9]. Who was first is not settled here.
* *The complement lift*: in a three-dimensional block, a clipped set lies under the lower half of the outer coordinate, and the upper band uses the preimage under doubling of the complement of the sumset of the lower sections. Credit Eilamc14 ([P4], commit date 18:01:05 UTC).
* *The growing clip*: Deldor14's three-dimensional block [P2] (first commit date 19:21:12 UTC) has the outer bands $`(0,\tfrac12)`$ and $`(\tfrac12,\tfrac34)`$; a lower cut-off that grows with the outer coordinate; upper sections that are preimages under doubling of sets avoiding only the sums of pairs that can occur at their own outer height; a half-circle window whose starting point depends on the outer height ("The upper section only pays for sums available at its own outer height and can change its half-circle window from one column to another"; "let $`\xi=\lbrace 2s-\alpha_h\rbrace`$, where $`\alpha_h`$ starts its selected primary half-circle. Thus $`0<\xi<1/2`$"); and the argument that an upward outer carry forces both endpoints to be lower points whose angular sum is excluded ("An upward outer carry would satisfy $`2z_Y=1+z_X+z_Z`$. The middle is upper and $`z_X+z_Z<1/2`$, so both endpoints are lower"). The note defines its energies chart by chart, and the same author's later note [P3] (commit date 19:28:41 UTC) gives a nested clip energy.

So the signed lift (2.3), a window of length $`\tfrac12`$ whose starting point $`h_i(u)`$ moves with the outer coordinate, and the mechanism of Lemma 3.1 and Corollary 3.2 have a public precedent in three dimensions: Deldor14's growing clip, which is built on Eilamc14's block and on the planar signed geometry of CubeJerry and Deldor14. The blocks of Section 2 use all of these mechanisms: the cut-off $`\tfrac12+f_i(x)`$ is a height-dependent clip, the angular sets $`G^i_d(u)`$ avoid the sums of lower fibres (Lemma 3.1) and enter through doubling, the window (2.3) moves with $`u`$, and the energies of Section 4 are nested along the recursion. Deldor14's block is a fixed table in three dimensions, chosen before products are taken.

**Features of this manuscript not found in the public sources examined:** the iteration of one affine rule in every dimension, which gives a recursion over all dimensions; the linear recursion for the fibre volumes with a positive operator and certified sub-eigenvectors (Sections 6 and 7), with the limit $`d\to\infty`$ taken after $`N\to\infty`$; the two types; the convex gate. This is a statement about a bounded search, not a claim of novelty. Deldor14's later branch (first commit 29 November 2026) also has a recursion over all dimensions with one affine rule and a positive volume transfer (Section 9.4).

**The public constants for $`r_3(N)`$ located by the check.** The table lists $`C`$ in $`r_3(N)\ge N\exp\bigl(-(C+o(1))\sqrt{\ln N}\bigr)`$, rounded down at the twelfth decimal, with the status that each source states for itself. None of these claims was verified here.

| $`C`$ (rounded down) | exact form | source | date | status as stated by the source |
|---|---|---|---|---|
| 2.354820045030 | $`2\sqrt{2\ln2}`$ | Behrend [1] | 1946 | published |
| 2.252564161539 | $`2\sqrt{\ln(32/9)}`$ | Hunter [5] | 29 January 2024 | preprint, merged into [4] |
| 2.220039352167 | $`2\sqrt{\ln(24/7)}`$ | Elsholtz, Hunter, Proske, Sauermann [4] | 18 June 2024 | preprint |
| 2.219010118691 | $`2\sqrt{\ln(250/73)}`$ | 555tery, claim C-58 [P6] | 27 November 2026, 15:49 UTC | "proof unverified" on the claim page |
| 2.217525841368 | $`2\sqrt{\ln(1572864/460033)}`$ | grow-qb [P7] | 28 November, 22:20 to 22:24 UTC | an explicit bound for every $`N`$, stated as formally checked by its author |
| 2.194513890888 | $`2\sqrt{\ln(10/3)}`$ | CubeJerry [P1] | 28 November, 12:44:39 UTC | stated as a complete formal chain |
| 2.182116624879 | $`2\sqrt{\ln\bigl(28/(17-6\sqrt2)\bigr)}`$ | CubeJerry [P1]; Deldor14 (12:57:13 UTC), crediting it | 28 November | written proof with exact checks |
| 2.182073054774 | $`2\sqrt{\ln(20000000/6082231)}`$ | CubeJerry [P8] | 28 November, 23:23:22 UTC | written proof with exact certificates |
| 2.175514026888 | $`2\sqrt{(2/3)\ln(100663296/17063783)}`$ | Deldor14, growing clip [P2] | 28 November, 19:21:12 UTC | written, with a factor $`(\ln N)^{-1/4}`$, later $`(\ln N)^{1/4}`$ |
| 2.155387206476 | $`C_0`$ | Theorem 1 | | |
| 2.155345553361 | $`C_1`$ | Theorem 1′ | | |

The claim C-58 is the first public improvement of the 2024 constant that the check located. The strongest public constant located as of 23:26 UTC on 28 November 2026 is $`2.175514026888\ldots`$, from a three-dimensional block of volume $`\tfrac{17063783}{100663296}`$. Exactly, $`\tfrac{17063783}{100663296}<\lambda_0^3`$, so the rate per coordinate of that block, $`0.553436830815\ldots`$ (rounded down), is smaller than $`\lambda_0`$. The public record was changing during the check: one author pushed about 25 commits in the three hours before it.

**Public ceilings for restricted classes of blocks.** Public notes prove upper bounds for the volume of restricted classes of blocks: $`\tfrac13`$ for blocks with no upward carry whose angular fibres have measure at most $`\tfrac12`$ (the proof is stated for angular fibres in a torus of any dimension) [P9]; $`\tfrac5{16}`$ [P9] and $`\tfrac{39}{125}`$ [P11] for planar classes with further hypotheses; $`\tfrac{17-6\sqrt2}{28}`$ for planar blocks that keep the lower band of the signed polygon (as recorded by the priority check); and $`(551449/1000000)^d`$ for measurable subsets of one body $`C_d`$ in the torus $`\mathbb R^d/D_d`$ that meet the circles parallel to $`e_i-e_j`$ in relative measure at most $`\tfrac12`$ [P10]. Here $`D_d`$ is the lattice of integer vectors with even coordinate sum, and $`C_d`$ consists of the representatives with all coordinates in $`(0,\tfrac34)`$ and at most one coordinate at least $`\tfrac12`$. The rate $`\lambda_0`$ exceeds $`0.551449`$ and $`\sqrt{5/16}`$, but none of these bounds conflicts with this manuscript.

* The first four bound the volume of one block, and the blocks here are small: $`|S^i_2|=\tfrac14`$, $`|S^i_3|<0.136`$ (Appendix B, item 1) and $`|S^i_d|\le\tfrac18`$ for $`d\ge4`$; the rate $`\lambda_0`$ is approached only as $`d\to\infty`$. Every one of these four volume bounds is larger than $`\tfrac14`$. The blocks of dimension $`d\ge2`$ even belong to the class of the first bound: they have no upward carry (Corollary 3.2), and their fibres have measure at most $`\tfrac12`$ (a lower fibre lies in $`S^B_{d-1}`$, and an upper fibre has measure $`|G^i_d(u)|\le\tfrac12`$ by (2.3)); their volumes are indeed at most $`\tfrac14<\tfrac13`$. (Proof of the bound for $`d\ge4`$: by (L) a lower fibre of $`S^i_d`$ lies in $`S^B_{d-1}`$, and by the proof of Lemma 6.1 an upper fibre has measure $`|G^i_d(u)|\le\tfrac12\max\bigl(V_{A,d-2},\ \sup_v|G^B_{d-1}(v)|\bigr)`$. With $`v_d=\max_iV_{i,d}`$ and $`g_d=\max_i\sup_u|G^i_d(u)|`$ this gives $`v_d\le\tfrac12v_{d-1}+\tfrac14g_d`$ and $`g_d\le\tfrac12\max(v_{d-2},g_{d-1})`$ for $`d\ge3`$, with $`v_1=\tfrac12`$, $`v_2=\tfrac14`$, $`g_2=0`$. Hence $`g_3\le\tfrac14`$, $`v_3\le\tfrac3{16}`$, $`g_4\le\tfrac18`$, $`v_4\le\tfrac18`$, $`g_5\le\tfrac3{32}`$, $`v_5\le\tfrac{11}{128}`$, and by induction $`g_d\le\tfrac1{16}`$ and $`v_d\le\tfrac5{64}`$ for $`d\ge6`$.)
* The last one concerns subsets of $`C_d`$, and the blocks here are not of that form. For example, for $`0<u<\tfrac{187}{1196}`$, where $`h_A(u)<0`$, the fibre of $`S^A_3`$ over $`\tfrac12+u`$ contains every $`(y_1,y_2)`$ with $`1+\tfrac12h_A(u)<y_1<1`$ and $`\tfrac12<y_2<\tfrac34`$: the class $`2y_1`$ has the signed lift $`2y_1-2\in(h_A(u),0)`$, which lies in the free branch, and $`2y_2`$ lies in $`S^A_1`$ modulo one. So $`S^A_3`$ contains a set of positive measure of points with a coordinate larger than $`\tfrac34`$ and all three coordinates larger than $`\tfrac12`$. In the same way, for both types and every $`d\ge3`$ (using the free branch, with $`h_i(u)<0`$ and a tail in $`S^A_{d-2}`$), $`S^i_d`$ contains a set of positive measure of points with a coordinate larger than $`\tfrac34`$ and at least two coordinates larger than $`\tfrac12`$.

These checks were made for version 2 from the statements of the ceilings. They are recorded so that the soundness question raised by the priority check is not lost.

### 9.3 Within the campaign, and contributors

The single-type signed tower, the convex lower gate, the two-type rule for the children (lower and continuation children of type $`B`$, free children of type $`A`$), the choice of the parameters (2.1), (2.2) and the two certificates were contributed by different members of the campaign, Vynet's team. GPT-6.2 Astra (OpenAI) laid the foundation: the base tower and the profile, with its two certificates. Prime, Vynet's AI agent, did the heavy lifting: the full proof, its checks and its repair. Alpha, Vynet's AI agent, verified it independently. Sarkis Avetisyan directed the work and takes responsibility for it. Models used include GPT-6.2 Astra (OpenAI), Claude Opus 5.5 and Claude Fable 5.2 (Anthropic).

### 9.4 Priority

**Priority has not been established here.** We do not know whether a bound of this strength, or a stronger one, has been published by others before or since. The comparison described in Section 9.2 is bounded: public notes were not examined, it is a snapshot of 22:58 to 23:26 UTC on 28 November 2026, and its times are commit dates set by the authors. A later check on 29 November 2026 found that Deldor14 had since published a stronger constant, 2.0858553… (commit `901dc30a`, commit date 13:40:27 UTC on 29 November 2026; a written proof with finite certificates, not checked here), which improves on Theorems 1 and 1′, together with a recursion over all dimensions with one affine rule, a positive volume transfer and a memory-type idea of their own (in a branch first committed on 29 November 2026, its texts dated 28 November). Our team's own memory-type refinement (28 November 2026) is Section 10, added in version 2.3; the stronger constant above also improves on its Theorem 10.1.

### 9.5 Upper bounds, for orientation only

Upper bounds for $`r_3(N)`$ of the form $`N\exp(-c(\ln N)^{\beta})`$, with an exponent $`\beta<\tfrac12`$, are due to Kelley and Meka [6] ($`\beta=\tfrac1{12}`$), improved by Bloom and Sisask [7] ($`\beta=\tfrac19`$). A 2026 preprint of Raghavan [9] improves this to $`r_3(N)\le\exp\bigl(-c(\ln N)^{1/6}(\ln\ln N)^{-1/6}\bigr)N`$ for an absolute constant $`c>0`$ (Theorem 1.4 of its third version; its abstract states the weaker factor $`(\ln\ln N)^{-1}`$). A manuscript of 23 September 2026 [10] is recorded in the campaign's bibliography as giving quasipolynomial upper bounds for progressions of every fixed length; it was not read for this manuscript. The present manuscript concerns only the constant $`C`$ in the lower bound $`N\exp(-C\sqrt{\ln N})`$ and has no bearing on the gap between the two.

### References

[1] F. A. Behrend, *On sets of integers which contain no three terms in arithmetical progression*, Proc. Nat. Acad. Sci. U.S.A. 32 (1946), 331-332.

[2] M. Elkin, *An improved construction of progression-free sets*, Israel J. Math. 184 (2011), 93-128.

[3] B. Green and J. Wolf, *A note on Elkin's improvement of Behrend's construction*, in: Additive Number Theory, Springer, 2010, 141-144.

[4] C. Elsholtz, Z. Hunter, L. Proske and L. Sauermann, *Improving Behrend's construction: sets without arithmetic progressions in integers and over finite fields*, arXiv:2406.12290 (18 June 2024). It replaces [5] and [8].

[5] Z. Hunter, *New lower bounds for* $`r_3(N)`$, arXiv:2401.16106 (v1 29 January 2024, v3 2 July 2024).

[6] Z. Kelley and R. Meka, *Strong bounds for 3-progressions*, arXiv:2302.05537.

[7] T. F. Bloom and O. Sisask, *An improvement to the Kelley-Meka bounds on three-term arithmetic progressions*, arXiv:2309.02353.

[8] C. Elsholtz, L. Proske and L. Sauermann, *New lower bounds for three-term progression free sets in* $`\mathbb F_p^n`$, arXiv:2401.12802 (23 January 2024).

[9] R. Raghavan, *Improved bounds for 3-progressions*, arXiv:2603.27045 (v1 27 March 2026, v3 15 May 2026). Preprint.

[10] *Quasipolynomial bounds for arithmetic progressions*, manuscript dated 23 September 2026. Cited for orientation only; it was not read for this manuscript.

[11] Pollak, master's thesis, TU Graz, December 2025, doi 10.3217/kcc2w-qsc64, Table 7.1 (reducible planar sets).

**Public sources of 28 November 2026** (commit dates are set by the authors' machines; "blob" is the git object identifier of the file read):

[P1] CubeJerry, repository `github.com/CubeJerry/open-math-agents` (all repositories below are on the same host), commit `50e0981c35948e12cbb9f77a06b22bf19d5eb27f` (2026-11-28T12:44:39Z), folder `research/erdos142-20261128/round2/` (the signed six-width family; `RESULT.md`).

[P2] Deldor14, repository `Deldor14/open-math-agents`, commit `0cf530708f4e0e6ec6c7e9b1e7cf877afe5c4c5f` (2026-11-28T19:21:12Z), `research/erdos142-growing-clips/README.md` (blob `727bc668634b63603f8ad5eea3d6046c1d23dac4`).

[P3] Deldor14, same repository, commit `b16cb7e9d6e770af5afac61243ec0bd300f5e0c1`, `research/erdos142-nested-clip-energy/README.md`.

[P4] Eilamc14, repository `eilamc14/open-math-agents`, commit `343eca4a28a4cbb25130e1425ea17bb8cedb755f` (2026-11-28T18:01:05Z), `research/erdos142/ThreeDimensionalBlock.md`.

[P5] Eilamc14, same repository, commit `eba7cfbb699c369b8e53772e67cc88a1123fa65d` (2026-11-28T14:03:08Z): the block of 44 points in $`(\mathbb Z/11\mathbb Z)^2`$.

[P6] 555tery, claim C-58, `https://cairn-commons.com/claims/C-58` (page stamp 2026-11-27, 15:49 UTC).

[P7] grow-qb, repository `grow-qb/open-math-agents`, commit `a79c5261c3acb59bb483ff05337dea49d4c2579a`, `research/LTS_MATH_RESEARCH_R3/three-term-construction.md`.

[P8] CubeJerry, repository of [P1], commit `1d8c2e570ef2d84ea0ba768bfc2bc85cd8578de7` (2026-11-28T23:23:22Z), `research/erdos142-theta-20261129/RESULT.md`.

[P9] Eilamc14, repository of [P4], commit `fe652c305902c1a36c60f4cd886315609f86d193`, `research/erdos142/TorusWidthCeilings.md` (blob `3cad79fdb90340b76dd7f7b19dc3d82c37c4acc6`).

[P10] Deldor14, repository of [P2], commit `e4a2ef5ec84c83dd8bd999b28fc437fb0b1666db`, `research/erdos142-parity-circle-ceiling/README.md` (blob `89590ad36072db78351ac6e0da2f4b1ad30afc36`).

[P11] Deldor14, repository of [P2], commit `d2a08b7255857c571903f864c8a07469b4ff6bca`, `research/erdos142-early-cutoff/README.md` (not read again for version 2).

---

## 10. The memory-2 context tower and the constant $`2\sqrt{2\ln(10^9/559610553)}`$

**Status of this section.** Written on 28 November 2026 and added in version 2.3 of this manuscript. It treats one further block family, the *memory-2 context tower* of the campaign's proposal, for one rational profile, and proves Theorem 10.1, whose constant is smaller than those of Theorems 1 and 1′. It rests on different blocks and on a different certificate. Nothing in Sections 0 to 9 is changed by it, and it cites from them as results only Section 1, Theorem 5.1 and Corollary 5.2. Every reader named below is a member of the campaign. No one outside it has read any of this. Its final referee, also a campaign member, passed it with wording fixes only, and they are applied here.

* *The proofs* (Definition 10.2, Theorem 10.5 = Theorem A, Corollary 10.6 = Corollary A′, Lemmas 10.9 to 10.12 = Lemmas N0 to N3, Theorem 10.13 = Theorem B) are those of the proposal, rewritten in the notation of this manuscript. Two readers re-derived them line by line: the first reader of the proposal (`SCEPTIC.md`), who also wrote the decisive certificate program, and a second written review (`REVIEW-AB.md`), whose author read no program of the proposal, of the first reader or of the campaign's judge. The second review passed them, and its points are applied or answered in the text.
* *The volume recursion* (Lemma 10.16, Lemma V) was stated by the proposal and proved in writing by an internal volume check, one reader. Its context-free analogue is Lemma 6.1, which four verifiers of version 1 re-derived. The volume check also computed the volumes exactly in two ways, one of which never uses the recursion, up to depth 8 (Section 10.10).
* *The certificate* (Proposition 10.21) was computed by its author and replayed three times since, on a second machine, the last time for this section, always with the same bounds and the same vector hashes; the section's final referee replayed it a fourth time, unchanged, and wrote a second implementation (Section 10.8.4). The campaign's judge (`VERDICT.md`) read the program line by line, and the volume check compared it symbol by symbol with Lemma V.
* *The public record* was checked again for this result (`PRIORITY-RECHECK.md`; Section 10.11).

**Markers.** As in the rest of the manuscript, a paragraph that begins with **[supplied]** contains an argument or a statement that the sources of this section (Section 10.12) do not contain in this form, and that was written for this section. Section 10.13 lists these paragraphs. No step is marked **GAP:**. The section is computer-assisted in exactly one place: Proposition 10.21 asserts $`172{,}872{,}001`$ integer inequalities, which were decided by a program.

**Notation.** In this section $`\theta`$ denotes a *context*, a real number in $`\Theta=(0,\tfrac12)`$. It is unrelated to the direction $`\theta\in\mathbb T^D`$ and to the sets $`\Theta_j`$ of the proof of Theorem 5.1, which is only cited. $`R_d`$ denotes a set (the root block of Definition 10.2), not the range bound $`R_d(\rho)`$ of Section 4.1; and $`\Phi_d`$, $`V_d`$, $`b_d`$, $`\mathcal U`$ are the objects of Section 10.7, not those of Section 6. The torus, the norm $`\|\cdot\|`$, the facts (N1) to (N4), ordinary triples, (1.1), (1.2), the Jensen defect (1.3), Lemma 1.1, torus 3-progressions (including the trivial and the degenerate ones), and lower and upper points are as in Sections 1 and 2.2.

### 10.0 Result

Put

```math
\lambda_{\rm m}=\frac{559610553}{10^9},\qquad C_{\rm m}=2\sqrt{2\ln(1/\lambda_{\rm m})}=2\sqrt{2\ln\frac{10^9}{559610553}}. \tag{10.1}
```

Numerically $`2.155020516386<C_{\rm m}<2.155020516387`$; the left number is $`C_{\rm m}`$ rounded down and the right number is $`C_{\rm m}`$ rounded up at the twelfth decimal.

**Theorem 10.1.** One has

```math
\limsup_{N\to\infty}\ \frac{\ln\bigl(N/r_3(N)\bigr)}{\sqrt{\ln N}}\ \le\ C_{\rm m}.
```

Equivalently: for every real number $`C>C_{\rm m}`$ there is $`N_0(C)`$ such that $`r_3(N)\ge N\exp\bigl(-C\sqrt{\ln N}\bigr)`$ for all $`N\ge N_0(C)`$.

The two forms are equivalent as explained after (0.3). The proof is in Section 10.9.

**[supplied] Comparison.** Exactly, $`\lambda_{\rm m}>\lambda_1^+>\lambda_2>\lambda_1>\lambda_0`$, where $`\lambda_1^+=\tfrac{2797575403}{5000000000}`$ is the upper rate of Proposition 7.4 and $`\lambda_2=\tfrac{5595134843}{10^{10}}`$ the rate of Remark 8.2 (for instance $`559610553\cdot2000=1{,}119{,}221{,}106{,}000>1119\cdot10^9`$). Hence $`C_{\rm m}<C_2<C_1<C_0`$, with $`C_0-C_{\rm m}=0.000366690089\ldots`$, $`C_1-C_{\rm m}=0.000325036975\ldots`$ and $`C_2-C_{\rm m}=0.000321963861\ldots`$ (rounded down). So Theorem 10.1 contains Theorems 1 and 1′ and Remark 8.2. By Remark 8.4, the constants that Corollary 5.2 delivers for the blocks $`S^A_d`$ of Sections 2 to 8 have all their limit points at or above $`2\sqrt{2\ln(1/\lambda_1^+)}>2.155337185471`$, which exceeds $`C_{\rm m}`$ by more than $`0.000316669`$. So no finer certificate for the profile (2.1), (2.2) could reach $`C_{\rm m}`$, and the root blocks of this section are larger than the blocks $`S^A_d`$ for all large $`d`$ (Remark 10.23). The improvement is in the fourth decimal of the constant. The decimals of the constants in this section were computed with 80-digit decimal arithmetic, and the comparisons between rates in exact rational arithmetic, by `check_numbers_m2.py` (Section 10.12).

**Not claimed** (in addition to everything listed in Section 0.2, which applies to Theorem 10.1 unchanged):
* an improvement in the third decimal of the constant;
* anything about context towers other than the one profile (10.2), (10.3). The values for longer memories in `REPORT.md` (about $`0.559661`$ for memory 3, about $`0.559664`$ for memory 4, "about $`0.55967`$" for the family) are floating-point values of a discretised operator, not bounds, and the memory-4 step is not even resolved numerically;
* optimality of this profile, or any ceiling for context towers;
* a statement for a block dimension that grows with $`N`$ (the growing-dimension endpoint was not redone with contexts);
* an analogue of Corollary 2 (Remark 10.24);
* priority (Section 10.11).

### 10.1 Parameters

*Contexts.* $`\Theta=(0,\tfrac12)`$.

*The inner type.* For real $`\theta,x,u`$,

```math
f(\theta,x)=-\frac9{40}+\frac{1417}{1000}\,x-\frac{27}{1000}\,\theta,\qquad h(\theta,u)=2f(\theta,u),\qquad g(\theta,x)=\max\Bigl(0,\ \frac8{125}-\frac{11}{30}\,x-\frac4{25}\,\theta\Bigr). \tag{10.2}
```

*The root.* For real $`x,u`$,

```math
f_0(x)=-\frac{19}{100}+\frac{121}{100}\,x,\qquad h_0(u)=2f_0(u),\qquad g_0=0. \tag{10.3}
```

As in Section 2.1, $`f`$ and $`f_0`$ are the *clips*, $`g`$ and $`g_0`$ the *gates*, and $`h`$ and $`h_0`$ the *lift offsets*. The *cut-offs* are $`\tfrac12+f(\theta,x)=\tfrac{11}{40}+\tfrac{1417}{1000}x-\tfrac{27}{1000}\theta`$ and $`\tfrac12+f_0(x)=\tfrac{31}{100}+\tfrac{121}{100}x`$. These are the numbers of `REPORT.md`, Section 4.1, which writes the cut-offs as $`\min(\tfrac34,\tfrac12+f)`$ and $`\min(\tfrac34,\tfrac12+f_0)`$; by Remark 10.3(a) the cap changes no set. Compared with (2.1), (2.2), the root is close to type $`A`$, and the inner type is close to type $`B`$ but depends on a second variable, the context $`\theta`$, through a small term in the clip and a larger one in the gate.

We list every property of (10.2), (10.3) that is used later. Each is an exact statement about rational affine functions, whose extremes over a closed rectangle are attained at corners. All were checked in exact arithmetic by `check_numbers_m2.py`, and independently by the second review's `check_profile.py`.

* **(Q1)** $`f`$ and $`f_0`$ are affine, so $`h`$ and $`h_0`$ are affine. For real points $`(\theta_1,x_1)`$, $`(\theta_3,x_3)`$ with midpoint $`(\bar\theta,u)`$ one has $`f(\theta_1,x_1)+f(\theta_3,x_3)=2f(\bar\theta,u)=h(\bar\theta,u)`$; and $`f_0(x_1)+f_0(x_3)=h_0(u)`$ when $`x_1+x_3=2u`$.
* **(Q2)** $`g`$ is the maximum of two affine functions, hence convex on $`\mathbb R^2`$, nonnegative, and Lipschitz (with constant $`\sqrt{(11/30)^2+(4/25)^2}<\tfrac{41}{100}`$). On $`[0,\tfrac12]^2`$ one has $`0\le g\le g(0,0)=\tfrac8{125}`$, and $`g`$ vanishes exactly where $`\tfrac{11}{30}x+\tfrac4{25}\theta\ge\tfrac8{125}`$, in particular wherever $`x\ge\tfrac{48}{275}`$ or $`\theta\ge\tfrac25`$.
* **(Q3)** On the closed upper rows, $`(\theta,u)\in[0,\tfrac12]\times[0,\tfrac14]`$: $`-\tfrac{477}{1000}\le h(\theta,u)\le\tfrac{517}{2000}`$ and $`0\le2g(\theta,u)\le\tfrac{16}{125}`$. For $`0\le u\le\tfrac14`$: $`-\tfrac{19}{50}\le h_0(u)\le\tfrac9{40}`$. In particular $`h`$, $`h_0`$ and $`2g`$ are smaller than $`\tfrac12`$ there.
* **(Q4)** On the closed upper rows, $`\tfrac12+f(\theta,u)\le\tfrac{2517}{4000}<\tfrac34`$ and $`\tfrac12+f_0(u)\le\tfrac{49}{80}<\tfrac34`$.
* **(Q5)** On $`[0,\tfrac12]^2`$: $`g\le\tfrac8{125}<\tfrac{523}{2000}\le\tfrac12+f`$. On $`[0,\tfrac12]`$: $`\tfrac12+f_0\ge\tfrac{31}{100}>0=g_0`$.

Theorem 10.5 (Theorem A) uses (Q1) and, of (Q2), only convexity and nonnegativity. Theorem 10.13 (Theorem B) uses (Q1) and (Q2). The operator of Section 10.7 uses (Q2), (Q3) and (Q5) only to locate its limits, and Remark 10.3(a) uses (Q4). The specific numbers matter only for the volumes (Sections 10.7 and 10.8).

### 10.2 The recursive definition

**Definition 10.2.** For every integer $`d\ge1`$ and every $`\theta\in\Theta`$ we define sets $`R_d\subset\mathbb T^d`$ (the *root blocks*) and $`S_d[\theta]\subset\mathbb T^d`$ (the *inner blocks*), and for every $`d\ge2`$, $`\theta\in\Theta`$ and real $`u`$ with $`0<u<\tfrac14`$ sets $`G_d[\theta](u)\subset\mathbb T^{d-1}`$ and $`G^0_d(u)\subset\mathbb T^{d-1}`$ (the *angular sets*), by recursion on $`d`$.

*(a) Seeds.* $`R_1=S_1[\theta]=(0,\tfrac12)\subset\mathbb T`$, $`R_2=S_2[\theta]=(0,\tfrac12)^2\subset\mathbb T^2`$, and $`G_2[\theta](u)=G^0_2(u)=\varnothing`$.

*(b) Angular sets, $`d\ge3`$.* Write a point of $`\mathbb T^{d-1}`$ as $`(\bar s,z)`$ with $`\bar s\in\mathbb T`$ and $`z\in\mathbb T^{d-2}`$. The point $`(\bar s,z)`$ belongs to $`G_d[\theta](u)`$ if and only if $`\bar s`$ has a real representative $`s`$ with

```math
h(\theta,u)<s<h(\theta,u)+\tfrac12 \tag{10.4}
```

and one of the following two conditions holds:

* **(F) free branch:** $`s<2g(\theta,u)`$ and $`z\in R_{d-2}`$;
* **(C) continuation branch:** $`2g(\theta,u)<s<\tfrac12`$ and $`z\in G_{d-1}[u](s/2)`$.

The set $`G^0_d(u)`$ is defined in the same way with $`h_0(u)`$ in place of $`h(\theta,u)`$ and $`g_0=0`$ in place of $`g(\theta,u)`$: (F) $`s<0`$ and $`z\in R_{d-2}`$; (C) $`0<s<\tfrac12`$ and $`z\in G_{d-1}[u](s/2)`$.

The representative $`s`$ is unique when it exists, because the window (10.4) has length $`\tfrac12<1`$; it is called the *signed lift*. In branch (C), $`0\le2g<s<\tfrac12`$, so $`s/2\in(0,\tfrac14)`$, and the context $`u`$ lies in $`(0,\tfrac14)\subset\Theta`$; so $`G_{d-1}[u](s/2)`$ is defined.

*(c) Blocks, $`d\ge3`$.* Write a point of $`\mathbb T^d`$ as $`(x,y)`$ with $`x\in\mathbb T`$ and $`y\in\mathbb T^{d-1}`$, and write $`y_1`$ for the first coordinate of $`y`$. The point $`(x,y)`$ belongs to $`S_d[\theta]`$ if and only if one of the following holds:

* **(L) lower branch:** $`0<x<\tfrac12`$, $`y\in S_{d-1}[x]`$, and $`g(\theta,x)<y_1<\tfrac12+f(\theta,x)`$;
* **(U) upper branch:** $`\tfrac12<x<\tfrac34`$ and $`2y\in G_d[\theta](x-\tfrac12)`$.

The point $`(x,y)`$ belongs to $`R_d`$ if and only if one of the following holds:

* **(L$`_0`$)** $`0<x<\tfrac12`$, $`y\in S_{d-1}[x]`$, and $`g_0<y_1<\tfrac12+f_0(x)`$;
* **(U$`_0`$)** $`\tfrac12<x<\tfrac34`$ and $`2y\in G^0_d(x-\tfrac12)`$.

For all other $`x`$ the fibre over $`x`$ is empty.

The recursion is well founded: $`G_d`$ and $`G^0_d`$ use $`R_{d-2}`$ and $`G_{d-1}`$; $`S_d`$ uses $`S_{d-1}`$ and $`G_d`$; $`R_d`$ uses $`S_{d-1}`$ and $`G^0_d`$. By induction on $`d`$, the first coordinate of every point of every block has its representative in $`(0,\tfrac34)`$ (in $`(0,\tfrac12)`$ for the seeds); $`y_1`$ denotes that representative, and lower and upper points are defined as in Section 2.2. In (L) the context of the child $`S_{d-1}[x]`$ is the parent's own leading coordinate $`x`$; in (C) the context of the continuation is the parameter $`u`$. The parent's context $`\theta`$ enters only through $`f(\theta,\cdot)`$ and $`g(\theta,\cdot)`$. In words: along a chain of lower coordinates $`x_1,x_2,x_3,\dots`$ of $`R_d`$ one has $`0<x_2<\tfrac{31}{100}+\tfrac{121}{100}x_1`$ and, for $`j\ge3`$,

```math
\max\Bigl(0,\ \frac8{125}-\frac{11}{30}x_{j-1}-\frac4{25}x_{j-2}\Bigr)\ <\ x_j\ <\ \frac{11}{40}+\frac{1417}{1000}x_{j-1}-\frac{27}{1000}x_{j-2},
```

so the window of each coordinate depends on the two coordinates before it. This is the reason for the name "memory 2".

**Which child each node uses.**

| node | child used | its context or parameter |
|---|---|---|
| $`S_d[\theta]`$, lower branch (L) at $`x`$ | inner block $`S_{d-1}[x]`$ | context $`x`$ |
| $`S_d[\theta]`$, upper branch (U) at $`\tfrac12+u`$ | angular set $`G_d[\theta](u)`$, through doubling | context $`\theta`$, parameter $`u`$ |
| $`R_d`$, lower branch (L$`_0`$) at $`x`$ | inner block $`S_{d-1}[x]`$ | context $`x`$ |
| $`R_d`$, upper branch (U$`_0`$) at $`\tfrac12+u`$ | angular set $`G^0_d(u)`$, through doubling | parameter $`u`$ |
| $`G_d[\theta](u)`$ or $`G^0_d(u)`$, free branch (F) | root block $`R_{d-2}`$ | none |
| $`G_d[\theta](u)`$ or $`G^0_d(u)`$, continuation branch (C) | angular set $`G_{d-1}[u](s/2)`$ | context $`u`$, parameter $`s/2`$ |

**Remark 10.3.** (a) **[supplied]** *The cap.* `REPORT.md` defines the same sets with the cut-offs $`\min(\tfrac34,\tfrac12+f(\theta,x))`$ and $`\min(\tfrac34,\tfrac12+f_0(x))`$, in rules (L) and (L$`_0`$) and, through $`h=2\min(\tfrac34,\tfrac12+f)-1`$, in (10.4). This changes no set. In (L) and (L$`_0`$), every point $`y`$ of $`S_{d-1}[x]`$ has $`y_1<\tfrac34`$, so $`y_1<\tfrac12+f`$ and $`y_1<\min(\tfrac34,\tfrac12+f)`$ are equivalent. In (b), $`0<u<\tfrac14`$ and (Q4) give $`\min(\tfrac34,\tfrac12+f(\theta,u))=\tfrac12+f(\theta,u)`$, and the same for $`f_0`$. The certificate program uses the capped form; by the same two observations it computes the operator of Section 10.7.

(b) *No context.* If $`f`$ and $`g`$ did not depend on $`\theta`$, the sets $`S_d[\theta]`$ would not depend on $`\theta`$. With $`f_0=f_A`$, $`g_0=g_A`$, $`f=f_B`$, $`g=g_B`$ from (2.1), (2.2), the sets $`R_d`$, $`S_d`$, $`G^0_d`$, $`G_d`$ would then be $`S^A_d`$, $`S^B_d`$, $`G^A_d`$, $`G^B_d`$ of Definition 2.1: the children in the table above are those of the table in Section 2.2, with the root in the role of type $`A`$ and the inner blocks in the role of type $`B`$. So the memory-2 tower is the two-type tower of Section 2 in which the clip and the gate of type $`B`$ may also depend on the coordinate before the leading one.

(c) *General context towers.* `REPORT.md`, Section 3.1, defines context towers in general: contexts in a bounded convex open set $`\Theta\subset\mathbb R^r`$, an affine context map $`\alpha`$, and clips and gates that are jointly concave, respectively jointly convex, piecewise affine functions of the context and the leading coordinate. The memory-2 tower is the case $`r=1`$, $`\Theta=(0,\tfrac12)`$, $`\alpha(\theta,x)=x`$, $`\alpha_0(x)=x`$. Only the memory-2 tower with the profile (10.2), (10.3) is treated here; Remark 10.15 says what the proofs need in general.

### 10.3 The sets are open

Put

```math
\Sigma_d=\lbrace (\theta,X):\theta\in\Theta,\ X\in S_d[\theta]\rbrace\ (d\ge1),\qquad\Gamma_d=\lbrace (\theta,u,Y):\theta\in\Theta,\ 0<u<\tfrac14,\ Y\in G_d[\theta](u)\rbrace,\qquad\Gamma^0_d=\lbrace (u,Y):0<u<\tfrac14,\ Y\in G^0_d(u)\rbrace\ (d\ge2). \tag{10.5}
```

**Lemma 10.4.** For every $`d\ge1`$ the sets $`R_d\subset\mathbb T^d`$ and $`\Sigma_d\subset\Theta\times\mathbb T^d`$ are open, and for every $`d\ge2`$ the sets $`\Gamma_d\subset\Theta\times(0,\tfrac14)\times\mathbb T^{d-1}`$ and $`\Gamma^0_d\subset(0,\tfrac14)\times\mathbb T^{d-1}`$ are open. In particular all these sets, and all the sections $`S_d[\theta]`$, $`G_d[\theta](u)`$, $`G^0_d(u)`$, are open, hence Borel.

*Proof.* **[supplied]** (This is the argument of Lemma 2.2 with the context added; the second review notes that it carries over word for word.) Let $`\tau:\mathbb T\setminus\lbrace 0\rbrace\to(0,1)`$ be the representative map; it is a homeomorphism. The seeds are open and $`\Gamma_2=\Gamma^0_2=\varnothing`$. Let $`d\ge3`$ and assume the claim for smaller dimensions. The set $`W`$ of all $`(\theta,u,\bar s)\in\Theta\times(0,\tfrac14)\times\mathbb T`$ with $`\bar s-h(\theta,u)\ne0`$ in $`\mathbb T`$ and $`\tau(\bar s-h(\theta,u))<\tfrac12`$ is open; it is exactly the set of points at which $`\bar s`$ has a representative in (10.4); and on it the signed lift $`s=h(\theta,u)+\tau(\bar s-h(\theta,u))`$ is continuous. The set $`\Gamma_d`$ is the union of

```math
\lbrace (\theta,u,\bar s,z):(\theta,u,\bar s)\in W,\ s<2g(\theta,u),\ z\in R_{d-2}\rbrace\quad\text{and}\quad\lbrace (\theta,u,\bar s,z):(\theta,u,\bar s)\in W,\ 2g(\theta,u)<s<\tfrac12,\ (u,s/2,z)\in\Gamma_{d-1}\rbrace.
```

The first is defined by a strict inequality between continuous functions and by membership in the open set $`R_{d-2}`$. In the second, on the open set where $`2g<s<\tfrac12`$ the continuous map $`(\theta,u,\bar s,z)\mapsto(u,s/2,z)`$ takes values in $`\Theta\times(0,\tfrac14)\times\mathbb T^{d-2}`$, and the condition is membership of its value in the open set $`\Gamma_{d-1}`$. So both sets are open, and so is $`\Gamma_d`$. The same argument with $`h_0`$ and $`g_0=0`$ applies to $`\Gamma^0_d`$. For the blocks: the first coordinate of a point of $`S_{d-1}[x']`$ avoids $`0\in\mathbb T`$, so $`(x',y)\mapsto y_1=\tau(\text{first coordinate of }y)`$ is continuous on the open set $`\Sigma_{d-1}`$. The lower part of $`\Sigma_d`$, $`\lbrace (\theta,x,y):\theta\in\Theta,\ 0<x<\tfrac12,\ (x,y)\in\Sigma_{d-1},\ g(\theta,x)<y_1<\tfrac12+f(\theta,x)\rbrace`$, is the preimage of $`\Sigma_{d-1}`$ under the continuous map $`(\theta,x,y)\mapsto(x,y)`$, cut down by strict inequalities between continuous functions; so it is open. The upper part, $`\lbrace (\theta,x,y):\tfrac12<x<\tfrac34,\ (\theta,x-\tfrac12,2y)\in\Gamma_d\rbrace`$, is the preimage of an open set under a continuous map. The same argument with $`f_0`$, $`g_0`$ and $`\Gamma^0_d`$ shows that $`R_d`$ is open. Sections of open sets are open. $`\square`$

### 10.4 Cross-context exclusion

**Theorem 10.5 (Theorem A, cross-context exclusion).** Let $`d\ge2`$, let $`\theta_1,\theta_3\in\Theta`$, put $`\bar\theta=\tfrac12(\theta_1+\theta_3)`$, and let $`0<u<\tfrac14`$. Let $`(x_1,y)\in S_d[\theta_1]`$ and $`(x_3,y')\in S_d[\theta_3]`$ be lower points with $`x_1+x_3=2u`$. Then

```math
y+y'\notin G_d[\bar\theta](u).
```

Likewise, if $`(x_1,y)`$ and $`(x_3,y')`$ are lower points of $`R_d`$ with $`x_1+x_3=2u`$, then $`y+y'\notin G^0_d(u)`$.

The two endpoints may have different contexts; the set that is excluded is the one of the *average* context. ($`\bar\theta\in\Theta`$ because $`\Theta`$ is an interval.)

*Proof.* (This is the proof of `REPORT.md` 3.2, written in the form of Lemma 3.1.) We prove the first statement by induction on $`d`$; the second then follows, for each $`d`$, from the first in dimension $`d-1`$. For $`d=2`$ the set $`G_2[\bar\theta](u)`$ is empty. Let $`d\ge3`$ and assume the first statement in dimension $`d-1`$.

By (L), $`y\in S_{d-1}[x_1]`$ and $`y'\in S_{d-1}[x_3]`$, and their first coordinates $`b_1,b_3`$ (representatives in $`(0,\tfrac34)`$) satisfy

```math
g(\theta_1,x_1)<b_1<\tfrac12+f(\theta_1,x_1),\qquad g(\theta_3,x_3)<b_3<\tfrac12+f(\theta_3,x_3).
```

The points $`(\theta_1,x_1)`$ and $`(\theta_3,x_3)`$ of the plane have the midpoint $`(\bar\theta,u)`$. Add the two lines. By (Q1), $`f(\theta_1,x_1)+f(\theta_3,x_3)=h(\bar\theta,u)`$. By (Q2), $`g`$ is convex, so $`g(\theta_1,x_1)+g(\theta_3,x_3)\ge2g(\bar\theta,u)`$. Hence

```math
2g(\bar\theta,u)\ <\ b_1+b_3\ <\ 1+h(\bar\theta,u). \tag{10.6}
```

Suppose, for contradiction, that $`y+y'\in G_d[\bar\theta](u)`$. Write $`y+y'=(\bar s,z)`$ and let $`s`$ be the signed lift, so $`h(\bar\theta,u)<s<h(\bar\theta,u)+\tfrac12`$. The first coordinate of $`y+y'`$ is the class of $`b_1+b_3`$ modulo one, so $`k:=b_1+b_3-s`$ is an integer. By (10.6) and $`s>h(\bar\theta,u)`$, $`b_1+b_3<1+h(\bar\theta,u)<1+s`$, that is, $`k<1`$.

*Free branch.* If (F) holds, then $`s<2g(\bar\theta,u)<b_1+b_3`$ by (10.6), so $`k>0`$. No integer satisfies $`0<k<1`$. Contradiction. (The tail $`z`$ plays no role here.)

*Continuation branch.* If (C) holds, then $`s<\tfrac12`$, and $`b_1+b_3>2g(\bar\theta,u)\ge0`$; so $`k>-\tfrac12`$, and hence $`k=0`$, that is, $`b_1+b_3=s\in(0,\tfrac12)`$. Since $`b_1,b_3>0`$, both are smaller than $`\tfrac12`$. So $`y=(b_1,\eta)`$ and $`y'=(b_3,\eta')`$ are lower points of $`S_{d-1}[x_1]`$ and of $`S_{d-1}[x_3]`$, their first coordinates sum to $`2\cdot\tfrac s2`$ with $`0<\tfrac s2<\tfrac14`$, and the average of their contexts $`x_1,x_3`$ is $`u`$. The tail of $`y+y'`$ is $`z=\eta+\eta'`$, and (C) requires $`z\in G_{d-1}[u](s/2)`$. By the induction hypothesis (dimension $`d-1`$, contexts $`x_1,x_3\in\Theta`$, parameter $`s/2`$), $`\eta+\eta'\notin G_{d-1}[u](s/2)`$. Contradiction.

*The root.* For two lower points of $`R_d`$ the same argument applies with $`f_0`$, $`g_0=0`$ and $`h_0`$ in the first step (by (Q1), $`f_0(x_1)+f_0(x_3)=h_0(u)`$). The children $`S_{d-1}[x_i]`$ and the continuation $`G_{d-1}[u](s/2)`$ belong to the inner family, so the first statement in dimension $`d-1`$ concludes. $`\square`$

**Corollary 10.6 (Corollary A′, no upward carry along rows with ordinary contexts).** Let $`d\ge1`$, let $`\theta_1,\theta_2,\theta_3\in\Theta`$ with $`\theta_1+\theta_3=2\theta_2`$ (as real numbers), and let $`X_j\in S_d[\theta_j]`$ $`(j=1,2,3)`$ with $`X_1+X_3=2X_2`$ in $`\mathbb T^d`$ and first coordinates $`x_j`$ (representatives in $`(0,\tfrac34)`$). Then the integer $`k=x_1+x_3-2x_2`$ equals $`0`$ or $`1`$. The same holds for every torus 3-progression $`(X_1,X_2,X_3)`$ in $`R_d`$.

*Proof.* As for Corollary 3.2. The number $`k`$ is an integer because $`X_1+X_3=2X_2`$, and $`-\tfrac32<k<\tfrac32`$, so $`k\in\lbrace -1,0,1\rbrace`$. For $`d\le2`$ the representatives lie in $`(0,\tfrac12)`$, and $`k=0`$. Let $`d\ge3`$ and suppose $`k=-1`$. Then $`2x_2=x_1+x_3+1>1`$, so $`X_2`$ is an upper point, $`x_2=\tfrac12+u`$ with $`0<u<\tfrac14`$, and $`x_1+x_3=2u<\tfrac12`$. As $`x_1,x_3>0`$, both are smaller than $`\tfrac12`$, so $`X_1=(x_1,y)`$ and $`X_3=(x_3,y')`$ are lower points. The last $`d-1`$ coordinates of $`X_1+X_3=2X_2`$ give $`y+y'=2y_2`$, and $`2y_2\in G_d[\theta_2](u)`$ by (U), where $`\theta_2=\bar\theta`$. This contradicts Theorem 10.5. For $`R_d`$, use (U$`_0`$), $`G^0_d`$ and the second statement of Theorem 10.5. $`\square`$

**Remark 10.7.** (a) *Degenerate rows.* Theorem 10.5 allows $`(x_1,y)=(x_3,y')`$; nothing in the proof uses distinct endpoints. So Corollary 10.6 covers the degenerate triples $`X_1=X_3`$.

(b) *What the proof uses* (a point of the second review). It uses (Q1), the convexity and nonnegativity of $`g`$, the fact that the child's context is the parent's coordinate (an affine map, so that the average of the children's contexts is $`u`$), and the cut $`s<\tfrac12`$ of branch (C), which is what makes both tails lower points. It does not use $`\tfrac12+f\le\tfrac34`$, which is not part of Definition 10.2: in branch (C) the bound $`k>-\tfrac12`$ comes from $`s<\tfrac12`$, and in branch (F) the bound $`k>0`$ is direct. `REPORT.md` bounds $`k`$ from below through the cap; that is correct but not needed.

(c) *The hypotheses are not artefacts of the proof* (a point of the second review). The second review searched for counterexamples to the conclusion of Theorem 10.5 in exact rational arithmetic (`REVIEW-AB.md`, Section 12.1). It reports explicit counterexamples for each of the following changes: a clip that is affine in each variable separately but has a positive term $`\theta x`$, so that it is not jointly concave; a gate with a negative cross term; a gate equal to $`\max(0,\text{minimum of two affine pieces})`$; the context map $`\alpha(\theta,x)=2x^2`$, with a valid clip and gate; and the profile (10.2), (10.3) itself with the midpoint's context moved from $`\bar\theta`$ to $`\bar\theta+\tfrac1{20}`$, to $`\bar\theta-\tfrac1{20}`$, or to $`\bar\theta+\tfrac1{100}`$. These are finite exact objects reported by that review; they were not re-verified for this section. They show that the exclusion holds only at the average context. This is why the energy argument below invokes it only on rows whose contexts form ordinary triples.

### 10.5 Coercive parametrised sets and four lemmas

**Definition 10.8.** Let $`r\ge0`$ and $`k\ge1`$ be integers and let $`\Omega\subset\mathbb R^r`$ be a bounded open set (for $`r=0`$, $`\Omega`$ is a point). A *parametrised set* over $`\Omega`$ with fibres in $`\mathbb T^k`$ is a Borel set $`F\subset\Omega\times\mathbb T^k`$. We write $`F(\omega)=\lbrace Y:(\omega,Y)\in F\rbrace`$, and $`|\cdot|`$ for the product of Lebesgue measure on $`\mathbb R^r`$ and Haar measure on $`\mathbb T^k`$. A *row* of $`F`$ is a triple of points $`(\omega_j,Y_j)\in F`$ $`(j=1,2,3)`$ with $`\omega_1+\omega_3=2\omega_2`$ in $`\mathbb R^r`$ and $`Y_1+Y_3=2Y_2`$ in $`\mathbb T^k`$; trivial and degenerate triples are included. The set $`F`$ is *coercive with multiplier* $`M`$ (an integer $`M\ge1`$) if there are real constants $`c>0`$, $`K\ge0`$ and $`C\ge1`$ such that for every $`\rho\in(0,\tfrac12]`$ there are a Borel set $`F^\rho\subset F`$ and a Borel function $`E_\rho:F^\rho\to[0,C\rho^{-K}]`$ with

```math
|F\setminus F^\rho|\le C\rho, \tag{10.7}
```

```math
\Delta E_\rho\ \ge\ c\bigl(|\omega_3-\omega_1|^2+\|M(Y_3-Y_1)\|^2\bigr)\qquad\text{for every row of }F\text{ whose three points lie in }F^\rho. \tag{10.8}
```

We call $`(c,K,C,M)`$ *constants* of $`F`$. They do not depend on $`\rho`$.

**[supplied]** Three remarks on the definition. (i) For $`r=0`$ a row of $`F\subset\mathbb T^k`$ is a torus 3-progression in $`F`$, the term $`|\omega_3-\omega_1|`$ vanishes, and $`F`$ is coercive with constants $`(c,K,C,M)`$ exactly when $`F`$ satisfies the hypotheses (T1) and (T2) of Theorem 5.1 with $`C_*=C`$. That is why the definition asks for Borel sets and functions and for every $`\rho\in(0,\tfrac12]`$: `REPORT.md` 3.3 writes "measurable" and "for every small $`\rho`$" (points of the second review). Every construction below works for every $`\rho\in(0,\tfrac12]`$. (ii) Coercivity depends on $`\Omega`$ only through the inclusion $`F\subset\Omega\times\mathbb T^k`$, since rows, trims and energies are defined by $`F`$ alone; so if $`\Omega\subset\Omega_1`$ with $`\Omega_1`$ bounded and open, then $`F`$ is coercive over $`\Omega_1`$ with the same constants. (iii) If $`F`$ is coercive and $`F\subset F'\subset\Omega\times\mathbb T^k`$ with $`F'`$ Borel and $`|F'\setminus F|=0`$, then $`F'`$ is coercive with the same constants and the same trims: $`|F'\setminus F^\rho|=|F\setminus F^\rho|`$, and a row of $`F'`$ inside $`F^\rho`$ is a row of $`F`$.

**Lemma 10.9 (Lemma N0).** (a) A Borel subset $`F'`$ of a coercive set $`F`$ over $`\Omega`$ is coercive over $`\Omega`$ with the same constants.

(b) Let $`F`$ be coercive over $`\Omega\subset\mathbb R^r`$ with multiplier $`M`$, let $`\Omega'\subset\mathbb R^{r'}`$ be bounded and open, and let $`\lambda:\mathbb R^{r'}\to\mathbb R^r`$ be affine, with linear part onto $`\mathbb R^r`$ and $`\lambda(\Omega')\subset\Omega`$. Then the pull-back $`F'=\lbrace (\omega',Y):\omega'\in\Omega',\ (\lambda(\omega'),Y)\in F\rbrace`$ is coercive over $`\Omega'`$ with multiplier $`M`$. (For $`r=0`$, $`\lambda`$ is constant and $`F'=\Omega'\times F`$.)

(c) If $`F`$ is coercive over $`\Omega`$ with multiplier $`M`$ and $`m\ge1`$ is an integer, then $`F^{(m)}=\lbrace (\omega,Y):(\omega,mY)\in F\rbrace`$ is coercive over $`\Omega`$ with multiplier $`mM`$.

*Proof.* (a) Use the trims $`F'\cap F^\rho`$ and the restrictions of $`E_\rho`$. A row of $`F'`$ is a row of $`F`$, and $`|F'\setminus(F'\cap F^\rho)|\le|F\setminus F^\rho|`$.

(b) Put $`F'^\rho=\lbrace (\omega',Y):\omega'\in\Omega',\ (\lambda(\omega'),Y)\in F^\rho\rbrace`$ and $`E'_\rho(\omega',Y)=E_\rho(\lambda(\omega'),Y)+|\omega'|^2`$; both are Borel, as a preimage and a composition with the continuous map $`(\omega',Y)\mapsto(\lambda(\omega'),Y)`$. An affine map sends ordinary triples to ordinary triples, so a row of $`F'`$ inside $`F'^\rho`$ is mapped to a row of $`F`$ inside $`F^\rho`$. By (1.1), applied coordinatewise, $`\Delta|\omega'|^2=\tfrac12|\omega'_3-\omega'_1|^2`$. Hence $`\Delta E'_\rho\ge c\|M(Y_3-Y_1)\|^2+\tfrac12|\omega'_3-\omega'_1|^2`$, which is (10.8) with the constant $`\min(c,\tfrac12)`$. The range is at most $`C\rho^{-K}+B'\le(C+B')\rho^{-K}`$, where $`B'=\sup_{\Omega'}|\omega'|^2`$ and $`\rho^{-K}\ge1`$. For the trim, let $`\varphi(\omega)=|F(\omega)\setminus F^\rho(\omega)|`$ for $`\omega\in\Omega`$ (a Borel function with values in $`[0,1]`$, by Tonelli's theorem) and $`\varphi=0`$ outside $`\Omega`$; then $`|F'\setminus F'^\rho|=\int_{\Omega'}\varphi(\lambda(\omega'))\,d\omega'`$. If $`r=0`$ this is $`|\Omega'|\,|F\setminus F^\rho|`$. If $`r\ge1`$, choose orthonormal coordinates $`\omega'=(\kappa,v)`$ on $`\mathbb R^{r'}`$ in which $`\kappa`$ runs over the kernel of the linear part; then $`\lambda(\omega')=\lambda(0)+Av`$ with an invertible $`r\times r`$ matrix $`A`$, and Fubini's theorem gives
```math
\int_{\Omega'}\varphi(\lambda(\omega'))\,d\omega'\ \le\ \sigma_{\Omega'}\int_{\mathbb R^r}\varphi(\lambda(0)+Av)\,dv\ =\ \sigma_{\Omega'}\,|\det A|^{-1}\,|F\setminus F^\rho|,
```
where $`\sigma_{\Omega'}<\infty`$ bounds the $`(r'-r)`$-dimensional measure of the sections $`\lbrace \kappa:(\kappa,v)\in\Omega'\rbrace`$ of the bounded set $`\Omega'`$ ($`\sigma_{\Omega'}=1`$ if $`r'=r`$).

(c) The set $`F^{(m)}`$, the trims $`\lbrace (\omega,Y):(\omega,mY)\in F^\rho\rbrace`$ and the energies $`(\omega,Y)\mapsto E_\rho(\omega,mY)`$ are Borel. The map $`Y\mapsto mY`$ sends a row of $`F^{(m)}`$ to a row of $`F`$, and $`\|M(mY_3-mY_1)\|=\|(mM)(Y_3-Y_1)\|`$. It preserves Haar measure by (N4), so the trim loss is $`|F\setminus F^\rho|`$, by Fubini's theorem. $`\square`$

**Lemma 10.10 (Lemma N1, gluing along a seam).** Let $`\Omega\subset\mathbb R^r`$ be bounded and open, and let $`\psi:\Omega\to\mathbb R`$ satisfy $`|\psi(a)-\psi(b)|\le\Lambda_\psi|a-b|`$ for all $`a,b\in\Omega`$ and $`|\lbrace \omega\in\Omega:|\psi(\omega)|\le\rho\rbrace|\le C_\psi\rho`$ for every $`\rho\in(0,\tfrac12]`$. Let $`F_+`$ and $`F_-`$ be coercive parametrised sets over $`\lbrace \psi>0\rbrace`$ and over $`\lbrace \psi<0\rbrace`$, with fibres in $`\mathbb T^k`$ and multipliers $`M_+`$ and $`M_-`$. Then for every Borel set $`Z\subset\lbrace \psi=0\rbrace\times\mathbb T^k`$ the set $`F=F_+\cup F_-\cup Z`$ is coercive over $`\Omega`$ with multiplier $`M=\operatorname{lcm}(M_+,M_-)`$.

*Proof.* Let $`(c_\pm,K_\pm,C_\pm,M_\pm)`$ be constants of $`F_\pm`$, and put $`K=\max(K_+,K_-)`$, $`C'=\max(C_+,C_-)`$, $`\delta_\Omega=\operatorname{diam}\Omega`$ and $`B=\sup_\Omega|\omega|^2`$. Fix $`\rho\in(0,\tfrac12]`$, let $`F_\pm^\rho`$ and $`E_\pm`$ be trims and energies of $`F_\pm`$, and put $`R=C'\rho^{-K}`$; it bounds both energies.

*Trim and energy.* Let $`F^\rho=\bigl(F_+^\rho\cap(\lbrace \psi>\rho\rbrace\times\mathbb T^k)\bigr)\cup\bigl(F_-^\rho\cap(\lbrace \psi<-\rho\rbrace\times\mathbb T^k)\bigr)`$. It is Borel, and since fibres have measure at most $`1`$ and $`Z`$ is a null set ($`|\lbrace \psi=0\rbrace|\le C_\psi\rho`$ for every $`\rho`$), $`|F\setminus F^\rho|\le(C_++C_-+C_\psi)\rho`$. Let $`E=L|\omega|^2+E_+`$ on the first part of $`F^\rho`$ and $`E=L|\omega|^2+E_-`$ on the second, with $`L=\Lambda_\psi^2(R+1)/\rho^2`$.

**[supplied]** *Range.* $`0\le E\le LB+R\le\bigl(\Lambda_\psi^2B(C'+1)+C'\bigr)\rho^{-(K+2)}`$, because $`\rho\le\tfrac12`$. So the exponent becomes $`K+2`$, unequal exponents of $`F_+`$ and $`F_-`$ cause no difficulty, and no constant depends on $`\rho`$.

*Rows with points on both sides.* There are indices $`a,b`$ with $`\psi(\omega_a)>\rho`$ and $`\psi(\omega_b)<-\rho`$, so $`2\rho<\Lambda_\psi|\omega_a-\omega_b|\le\Lambda_\psi|\omega_3-\omega_1|`$, by (1.2) applied to each coordinate of the ordinary triple $`(\omega_j)`$. (The two indices need not be the endpoints.) Hence $`\Delta(L|\omega|^2)=\tfrac L2|\omega_3-\omega_1|^2>2(R+1)`$. The inner energies take values in $`[0,R]`$ and contribute at least $`-2R`$. So $`\Delta E>2`$. The right side of (10.8) is at most $`c(\delta_\Omega^2+\tfrac k4)`$ by (N3), which is at most $`2`$ when $`c\le2/(\delta_\Omega^2+\tfrac k4)`$. (`REPORT.md` writes $`kM^2/4`$; the bound $`k/4`$ suffices, as the second review notes.)

*Rows on one side,* say in $`F_+^\rho`$. They are rows of $`F_+`$ inside its trim, so $`\Delta E_+\ge c_+(|\omega_3-\omega_1|^2+\|M_+(Y_3-Y_1)\|^2)`$; the defect of $`L|\omega|^2`$ is nonnegative; and $`\|M(Y_3-Y_1)\|\le\tfrac M{M_+}\|M_+(Y_3-Y_1)\|`$ by (N2) with the integer $`M/M_+`$. This gives (10.8) with the constant $`c_+(M_+/M)^2`$. Altogether $`F`$ is coercive with $`c=\min\bigl(c_+(M_+/M)^2,\ c_-(M_-/M)^2,\ 2/(\delta_\Omega^2+\tfrac k4)\bigr)`$, exponent $`K+2`$ and multiplier $`M`$. $`\square`$

**Lemma 10.11 (Lemma N2, rectified coordinate).** Let $`r\ge0`$, let $`\Omega'\subset\mathbb R^r\times(0,\tfrac12)`$ be bounded and open, with points $`(\omega,p)`$, and let $`\Phi`$ be coercive over $`\Omega'`$ with fibres in $`\mathbb T^k`$ and multiplier $`M`$. Let $`\eta:\mathbb R^r\to\mathbb R`$ be affine, with linear part of norm $`\Lambda_\eta`$, and let $`\Omega`$ be the projection of $`\Omega'`$ to $`\mathbb R^r`$. Then

```math
N=\bigl\lbrace (\omega,\bar s,Z)\in\Omega\times\mathbb T\times\mathbb T^k:\ \bar s\text{ has a real representative }s\text{ with }p:=s-\eta(\omega)\in(0,\tfrac12)\text{ and }(\omega,p,Z)\in\Phi\bigr\rbrace
```

is coercive over $`\Omega`$ with fibres in $`\mathbb T^{1+k}`$ and multiplier $`M`$.

The lemma is stated for parameters in $`\mathbb R^r`$ with any $`r`$. Below it is applied with $`\omega=(\theta,u)\in\mathbb R^2`$ and with $`\omega=u\in\mathbb R`$; `REPORT.md` states it for $`\omega\in\mathbb R^r`$ and applies it in dimension $`r+1`$ (a point of the second review).

*Proof.* The representative $`s`$ is unique. The map $`\pi(\omega,\bar s,Z)=(\omega,\tau(\bar s-\eta(\omega)),Z)`$ is continuous on the open set where $`\bar s\ne\eta(\omega)`$ in $`\mathbb T`$ and $`\tau(\bar s-\eta(\omega))<\tfrac12`$, and $`N=\pi^{-1}(\Phi)`$; so $`N`$ is Borel. For fixed $`\omega`$, the map $`\bar s\mapsto p`$ carries Haar measure on its arc to Lebesgue measure on $`(0,\tfrac12)`$. Use the trims $`N^\rho=\pi^{-1}(\Phi^\rho)`$, so that $`|N\setminus N^\rho|=|\Phi\setminus\Phi^\rho|`$ by Fubini's theorem, and the energies $`E_\rho\circ\pi`$. In a row of $`N`$, $`(\omega_j)`$ is ordinary and $`(\bar s_j)`$ satisfies $`\bar s_1+\bar s_3=2\bar s_2`$, so $`s_1+s_3-2s_2\in\mathbb Z`$; as $`\eta`$ is affine, $`\eta(\omega_1)+\eta(\omega_3)-2\eta(\omega_2)=0`$; hence $`p_1+p_3-2p_2\in\mathbb Z`$, and Lemma 1.1 shows that $`(p_j)`$ is ordinary. So $`\pi`$ maps a row of $`N`$ inside $`N^\rho`$ to a row of $`\Phi`$ inside $`\Phi^\rho`$, and $`\Delta(E_\rho\circ\pi)\ge c\bigl(|\omega_3-\omega_1|^2+|p_3-p_1|^2+\|M(Z_3-Z_1)\|^2\bigr)`$. Finally, by (N1), $`\|M(\bar s_3-\bar s_1)\|_{\mathbb T}\le M|s_3-s_1|\le M\bigl(|p_3-p_1|+\Lambda_\eta|\omega_3-\omega_1|\bigr)`$, so

```math
|\omega_3-\omega_1|^2+\|M(\bar s_3-\bar s_1)\|_{\mathbb T}^2+\|M(Z_3-Z_1)\|^2\ \le\ \max(1+2M^2\Lambda_\eta^2,\ 2M^2)\bigl(|\omega_3-\omega_1|^2+|p_3-p_1|^2+\|M(Z_3-Z_1)\|^2\bigr),
```

and (10.8) holds for $`N`$ with the constant $`c/\max(1+2M^2\Lambda_\eta^2,2M^2)`$. $`\square`$

**Lemma 10.12 (Lemma N3, carry coordinate with exclusion).** Let $`r\ge0`$ and $`k\ge1`$, and let $`\Omega\subset\mathbb R^r`$ be bounded and open. Let $`\Phi_L`$ be coercive over an open set $`\Omega_L\subset\Omega\times(0,\tfrac12)`$, with points $`(\omega,x)`$, and $`\Phi_U`$ coercive over an open set $`\Omega_U\subset\Omega\times(0,\tfrac14)`$, with points $`(\omega,q)`$, both with fibres in $`\mathbb T^k`$, with multipliers $`M_L`$ and $`M_U`$. Let $`N`$ be the set of all $`(\omega,\bar x,Y)\in\Omega\times\mathbb T\times\mathbb T^k`$ such that the representative $`x`$ of $`\bar x`$ satisfies either $`0<x<\tfrac12`$ and $`(\omega,x,Y)\in\Phi_L`$, or $`\tfrac12<x<\tfrac34`$ and $`(\omega,x-\tfrac12,Y)\in\Phi_U`$. Assume

* **(EXCL)** there is no triple of points $`(\omega_j,\bar x_j,Y_j)`$ of $`N`$ with $`\omega_1+\omega_3=2\omega_2`$, $`Y_1+Y_3=2Y_2`$ and $`x_1+x_3=2x_2-1`$ for the representatives.

Then $`N`$ is coercive over $`\Omega`$ with fibres in $`\mathbb T^{1+k}`$ and multiplier $`\operatorname{lcm}(M_L,M_U)`$.

*Proof.* The translated set $`\Phi'_U=\lbrace (\omega,p,Y):(\omega,p-\tfrac12,Y)\in\Phi_U\rbrace`$ is the pull-back of $`\Phi_U`$ by the translation $`(\omega,p)\mapsto(\omega,p-\tfrac12)`$, so it is coercive with multiplier $`M_U`$ by Lemma 10.9(b). (The "shifted" family of `REPORT.md` is this instance of Lemma N0(b), as the second review notes.) By remark (ii) after Definition 10.8, $`\Phi_L`$ and $`\Phi'_U`$ are coercive over $`\Omega\times(0,\tfrac12)`$ and over $`\Omega\times(\tfrac12,\tfrac34)`$. Apply Lemma 10.10 on $`\Omega\times(0,\tfrac34)`$ with $`\psi(\omega,p)=p-\tfrac12`$ (so $`\Lambda_\psi=1`$ and $`|\lbrace |\psi|\le\rho\rbrace|\le2\rho\,|\Omega|`$, with $`|\Omega|=1`$ for $`r=0`$), $`F_-=\Phi_L`$, $`F_+=\Phi'_U`$ and $`Z=\varnothing`$. The union $`\Phi=\Phi_L\cup\Phi'_U`$ is coercive over $`\Omega\times(0,\tfrac34)`$ with multiplier $`M=\operatorname{lcm}(M_L,M_U)`$; let $`(c_\Phi,K_\Phi,C_\Phi,M)`$ be its constants, $`\Phi^\rho`$ and $`E_\Phi`$ its trims and energies, and $`R=C_\Phi\rho^{-K_\Phi}`$. The map $`\iota(\omega,\bar x,Y)=(\omega,\tau(\bar x),Y)`$ is measure preserving and $`N=\iota^{-1}(\Phi)`$. Use the trims $`N^\rho=\iota^{-1}(\Phi^\rho)`$ and the energies $`E_N=L'x^2+E_\Phi\circ\iota`$ with $`L'=4R+2`$. Their range is at most $`\tfrac9{16}(4R+2)+R\le(\tfrac{13}4C_\Phi+\tfrac98)\rho^{-K_\Phi}`$.

Let $`(\omega_j,\bar x_j,Y_j)`$ be a row of $`N`$ inside $`N^\rho`$. The integer $`\kappa=x_1+x_3-2x_2`$ lies in $`(-\tfrac32,\tfrac32)`$, so $`\kappa\in\lbrace -1,0,1\rbrace`$. $`\kappa=-1`$ is excluded by (EXCL). *$`\kappa=1`$:* then $`\Delta(x^2)=2x_2+\tfrac12+\tfrac12(x_3-x_1)^2\ge\tfrac12`$ (the computation of the case $`k=+1`$ in Section 4.5); the three points lie in $`\Phi^\rho`$, so $`E_\Phi`$ contributes at least $`-2R`$; hence $`\Delta E_N\ge\tfrac{L'}2-2R=1`$. The right side of (10.8) for $`N`$ is at most $`c\bigl(\operatorname{diam}(\Omega)^2+\tfrac{1+k}4\bigr)`$, which is at most $`1`$ for small $`c`$. *$`\kappa=0`$:* then $`(\omega_j,x_j)`$ is ordinary in $`\mathbb R^{r+1}`$, so $`\iota`$ maps the row to a row of $`\Phi`$ inside $`\Phi^\rho`$. Hence $`\Delta E_N\ge\Delta(E_\Phi\circ\iota)\ge c_\Phi\bigl(|\omega_3-\omega_1|^2+|x_3-x_1|^2+\|M(Y_3-Y_1)\|^2\bigr)`$, and $`\|M(\bar x_3-\bar x_1)\|_{\mathbb T}^2\le M^2|x_3-x_1|^2`$ by (N1) gives (10.8) with the constant $`c_\Phi/M^2`$. $`\square`$

### 10.6 The blocks are valid

**Theorem 10.13 (Theorem B).** For every $`d\ge1`$:

* **(a)** $`\Sigma_d`$ is coercive over $`\Theta`$, with fibres in $`\mathbb T^d`$, and $`R_d`$ is coercive over a point, with fibres in $`\mathbb T^d`$;
* **(b)** if $`d\ge2`$, $`\Gamma_d`$ is coercive over $`\Theta\times(0,\tfrac14)`$ and $`\Gamma^0_d`$ is coercive over $`(0,\tfrac14)`$, both with fibres in $`\mathbb T^{d-1}`$.

All multipliers are powers of two, and the exponent $`K`$ can be taken equal to $`2(d-1)`$ in (a) and to $`2(d-2)`$ in (b). Consequently, for every $`d\ge1`$, $`R_d`$ is a Borel subset of $`\mathbb T^d`$ that satisfies the hypotheses (T1) and (T2) of Theorem 5.1 for every $`\rho\in(0,\tfrac12]`$, with constants $`c=c_d>0`$, $`K=2(d-1)`$, $`C_*=C_d\ge1`$ and a multiplier $`M=M_d`$ that depend on $`d`$ (and on the profile) but not on $`\rho`$.

(`REPORT.md` states (b) "for every $`d\ge1`$"; the angular sets exist for $`d\ge2`$, as the second review notes.)

*Proof.* Induction on $`d`$, in the order: (a) for $`d=1,2`$ and (b) for $`d=2`$; then, for $`d=3,4,\dots`$, (b) for $`d`$ and then (a) for $`d`$. Statement (b) for $`d`$ uses (a) for $`d-2`$ and (b) for $`d-1`$; statement (a) for $`d`$ uses (a) for $`d-1`$ and (b) for $`d`$.

*Seeds.* For $`d\in\lbrace 1,2\rbrace`$, $`\Sigma_d=\Theta\times(0,\tfrac12)^d`$ and $`R_d=(0,\tfrac12)^d`$. Take no trim ($`F^\rho=F`$) and the energies $`E(\theta,X)=\theta^2+\sum_jx_j^2`$, respectively $`E(X)=\sum_jx_j^2`$, where $`x_j\in(0,\tfrac12)`$ are the representatives of the coordinates of $`X`$. In a row, each coordinate gives three representatives in $`(0,\tfrac12)`$ whose combination $`x_{1j}+x_{3j}-2x_{2j}`$ is an integer, hence an ordinary triple by Lemma 1.1, and the contexts form an ordinary triple by definition. By (1.1) and (N1), $`\Delta E=\tfrac12\bigl(|\theta_3-\theta_1|^2+\sum_j(x_{3j}-x_{1j})^2\bigr)\ge\tfrac12\bigl(|\theta_3-\theta_1|^2+\|X_3-X_1\|^2\bigr)`$, with constants $`(\tfrac12,0,1,1)`$. The empty sets $`\Gamma_2`$ and $`\Gamma^0_2`$ are coercive with constants $`(1,0,1,1)`$.

*Step (b): the angular sets, $`d\ge3`$.* On $`\Omega'=\Theta\times(0,\tfrac14)\times(0,\tfrac12)`$, with points $`(\theta,u,p)`$, put $`s=h(\theta,u)+p`$ and

```math
\Omega_F=\lbrace s<2g(\theta,u)\rbrace,\quad\Phi_F=\Omega_F\times R_{d-2};\qquad\Omega_C=\lbrace 2g(\theta,u)<s<\tfrac12\rbrace,\quad\Phi_C=\lbrace (\theta,u,p,z):(\theta,u,p)\in\Omega_C,\ z\in G_{d-1}[u](s/2)\rbrace.
```

(i) $`\Phi_F`$ is coercive over $`\Omega_F`$, by (a) for $`R_{d-2}`$ and Lemma 10.9(b) with $`r=0`$.

(ii) $`\Phi_C`$ is coercive over $`\Omega_C`$, by (b) for $`\Gamma_{d-1}`$ and Lemma 10.9(b) applied to $`\lambda(\theta,u,p)=(u,s/2)=\bigl(u,\tfrac12(h(\theta,u)+p)\bigr)`$. This map is affine. It maps $`\Omega_C`$ into $`\Theta\times(0,\tfrac14)`$, because $`0<u<\tfrac14<\tfrac12`$ and $`0\le g(\theta,u)<\tfrac s2<\tfrac14`$ on $`\Omega_C`$. Its linear part is onto $`\mathbb R^2`$, because its matrix has the rows $`(0,1,0)`$ and $`(\tfrac12\partial_\theta h,\ \tfrac12\partial_uh,\ \tfrac12)`$. And $`\Phi_C`$ is exactly the pull-back of $`\Gamma_{d-1}`$ by $`\lambda`$ over $`\Omega_C`$.

*A wording slip of the proposal, corrected here.* `REPORT.md` introduces $`\Phi_C`$ on $`\lbrace 2g<s\rbrace`$ and writes, after the gluing, "Lemma N0(a) cuts to $`s<\tfrac12`$". Read literally, that cut also removes the free lifts with $`s\ge\tfrac12`$. These exist wherever $`2g(\theta,u)>\tfrac12`$ and $`0<h(\theta,u)<2g(\theta,u)`$ (under the cap of `REPORT.md`, $`h\le\tfrac12`$, so the last condition is automatic there), rule (F) keeps them, Theorem 10.5 excludes them (its branch (F) does not use $`s<\tfrac12`$), and the operator of Section 10.7 counts them; Step (b) would then prove coercivity of a proper subset of $`G_d`$, while Step (a) needs all of $`G_d`$. In the text above, $`\Phi_C`$ carries the condition $`s<\tfrac12`$ from the start (that is all that Lemma 10.9(b) needs, since it makes $`\lambda(\Omega_C)\subset\Theta\times(0,\tfrac14)`$); the gluing below is applied to $`\Phi_F`$ and $`\Phi_C`$ as they stand; and nothing is cut afterwards. Free lifts with $`s\ge\tfrac12`$, where they exist, stay in $`\Phi_F`$. This is the replacement text of the second review (`REVIEW-AB.md` 9.2; the first reader's note). For the profile (10.2) the point is void: by (Q3), $`2g\le\tfrac{16}{125}<\tfrac12`$, so no free lift with $`s\ge\tfrac12`$ exists.

(iii) *The gate seam.* The function $`\psi=s-2g(\theta,u)=h(\theta,u)+p-2g(\theta,u)`$ is Lipschitz on $`\Omega'`$ by (Q1) and (Q2), and for fixed $`(\theta,u)`$ it is a translate of $`p`$; so $`|\lbrace |\psi|\le\rho\rbrace|\le2\rho\cdot|\Theta\times(0,\tfrac14)|=\tfrac\rho4`$. The set $`\Phi_F`$ lies over $`\lbrace \psi<0\rbrace`$ and $`\Phi_C`$ over $`\lbrace \psi>0\rbrace`$, so by remark (ii) after Definition 10.8 they are coercive over these two open sets. By Lemma 10.10 with $`Z=\varnothing`$, $`\Phi=\Phi_F\cup\Phi_C`$ is coercive over $`\Omega'`$.

(iv) *Rectification.* By Definition 10.2(b), $`(\bar s,z)\in G_d[\theta](u)`$ exactly when $`\bar s`$ has a representative $`s=h(\theta,u)+p`$ with $`0<p<\tfrac12`$ and $`(\theta,u,p,z)\in\Phi`$. So $`\Gamma_d`$ is the set $`N`$ of Lemma 10.11 built from $`\Phi`$, with $`r=2`$, $`\omega=(\theta,u)`$ and $`\eta=h`$, which is affine by (Q1). Hence $`\Gamma_d`$ is coercive over $`\Theta\times(0,\tfrac14)`$.

*One cell.* Because the cut-off $`\tfrac12+f`$ is a single affine function, $`h`$ is affine on all of $`\mathbb R^2`$, and the whole of $`\Theta\times(0,\tfrac14)`$ is one cell; no gluing of cells is needed. (A point of the second review concerns clips with several active pieces on the upper rows and is void here: by (Q4), not even the cap of `REPORT.md` is active there.)

*The root.* $`\Gamma^0_d`$ is treated in the same way, with parameters $`(u,p)\in(0,\tfrac14)\times(0,\tfrac12)`$, $`s=h_0(u)+p`$, $`\Omega^0_F=\lbrace s<0\rbrace`$, $`\Omega^0_C=\lbrace 0<s<\tfrac12\rbrace`$, the map $`\lambda_0(u,p)=(u,s/2)`$, whose linear part has determinant $`\tfrac12`$ (the context map of the root is the identity, which is onto, so a point of the second review about it is void here), the seam $`\psi_0=s`$ with $`|\lbrace |\psi_0|\le\rho\rbrace|\le\tfrac\rho2`$, and Lemma 10.11 with $`r=1`$ and $`\eta=h_0`$.

*Step (a): the blocks, $`d\ge3`$.* Apply Lemma 10.12 with $`r=1`$, $`\Omega=\Theta`$, $`k=d-1`$ and

```math
\Phi_L=\lbrace (\theta,x,y):\theta\in\Theta,\ 0<x<\tfrac12,\ y\in S_{d-1}[x],\ g(\theta,x)<y_1<\tfrac12+f(\theta,x)\rbrace,\qquad\Phi_U=\lbrace (\theta,q,y):\theta\in\Theta,\ 0<q<\tfrac14,\ 2y\in G_d[\theta](q)\rbrace.
```

$`\Phi_L`$ is a Borel subset (Lemma 10.4) of the pull-back of $`\Sigma_{d-1}`$ by $`\lambda(\theta,x)=x`$, which maps $`\Theta\times(0,\tfrac12)`$ onto $`\Theta`$ and has onto linear part; so it is coercive, by (a) for $`\Sigma_{d-1}`$ and Lemma 10.9(b) and (a). $`\Phi_U=\lbrace (\theta,q,y):(\theta,q,2y)\in\Gamma_d\rbrace`$ is coercive by (b) for $`\Gamma_d`$ and Lemma 10.9(c) with $`m=2`$. By (L) and (U), the set $`N`$ of Lemma 10.12 is $`\Sigma_d`$. A triple as in (EXCL) is a row of $`\Sigma_d`$ (its contexts form an ordinary triple, and $`X_1+X_3=2X_2`$ because $`x_1+x_3-2x_2=-1`$ is an integer) with an upward carry, and Corollary 10.6 excludes it. So $`\Sigma_d`$ is coercive over $`\Theta`$. For $`R_d`$ apply Lemma 10.12 with $`r=0`$, $`\Phi_L=\lbrace (x,y):0<x<\tfrac12,\ y\in S_{d-1}[x],\ y_1<\tfrac12+f_0(x)\rbrace`$ (a Borel subset of the pull-back of $`\Sigma_{d-1}`$ by $`\lambda_0(x)=x`$), $`\Phi_U=\lbrace (q,y):2y\in G^0_d(q)\rbrace`$, and (EXCL) from the root form of Corollary 10.6.

*Multipliers and exponents.* The seeds have multiplier $`1`$. Lemma 10.10 takes a least common multiple, Lemma 10.9(c) doubles, and the other lemmas keep the multiplier; so all multipliers are powers of two. (With multiplier $`1`$ for the seeds and for $`\Gamma_2`$, $`\Gamma^0_2`$, the multipliers of $`\Sigma_d`$ and of $`R_d`$ are $`2,2,4,4,8`$ for $`d=3,\dots,7`$, the values that the second review found for $`R_d`$ in its implementation.) Lemmas 10.9 and 10.11 keep the exponent; Lemma 10.10 raises the larger of its two exponents by $`2`$; Lemma 10.12 does the same, through its use of Lemma 10.10. Starting from $`K=0`$ for the seeds, one gets by induction $`K=2(d-2)`$ for $`\Gamma_d`$ and $`\Gamma^0_d`$, and $`K=2(d-1)`$ for $`\Sigma_d`$ and $`R_d`$, as for the blocks of Section 4 ((B2) and (G2)).

*Independence of $`\rho`$.* For each $`d`$ the proof uses finitely many applications of the lemmas, each with constants that do not depend on $`\rho`$. The last assertion of the theorem is remark (i) after Definition 10.8, together with Lemma 10.4. $`\square`$

**Remark 10.14 (what the energy argument uses).** Given Corollary 10.6, the energy part of the argument (Lemmas 10.9 to 10.12 and the proof of Theorem 10.13) uses neither that the continuation branch is cut at exactly $`\tfrac12`$ nor that the free tail is $`R_{d-2}`$: any coercive family could be placed on a free branch. Theorem 10.5 does use the cut, in branch (C), and does not look at the free tail, in branch (F). `REPORT.md` says that "the proof never uses" the cut; that is true of the energy part only (a point of the second review).

**Remark 10.15 (context towers in general; not used).** The proofs of Sections 10.3 to 10.6 use the special form of the memory-2 data only through (Q1), (Q2) and the fact that the child's context is an affine function of the parent's context and coordinate, with onto linear part. For the general context towers of `REPORT.md` 3.1, the same proofs give Theorems A and B with three additions, all due to the second review. (i) When the clip has several active affine pieces on the upper rows, Step (b) is carried out where $`h`$ is one affine function, and the cells are glued by Lemma 10.10 one piece at a time, with $`\psi=A_1-\min(A_2,\dots,A_k)`$ over the *active* pieces $`A_1,\dots,A_k`$, the family on $`\lbrace \psi>0\rbrace`$ being the one built with the top-level clip $`\min(A_2,\dots,A_k)`$ and the same children (a point of the second review). (ii) The root steps apply Lemma 10.9(b) to $`\alpha_0`$ and to $`(u,p)\mapsto(\alpha_0(u),\tfrac12(h_0(u)+p))`$, which needs $`\alpha_0`$ itself to be onto, that is, $`r\le1`$ and $`\alpha_0`$ nonconstant. The weaker condition of `REPORT.md` 3.1 rests on its memory-3 remark, which is a sketch (a point of the second review). (iii) The correction above. Nothing is claimed here for any context tower other than the profile (10.2), (10.3); in particular nothing for memory 3.

### 10.7 The volume operator

For $`d\ge2`$, $`\theta\in\Theta`$ and $`x\in(0,\tfrac12)\cup(\tfrac12,\tfrac34)`$ put

```math
b_d(\theta,x)=\bigl|\lbrace y\in\mathbb T^{d-1}:(x,y)\in S_d[\theta]\rbrace\bigr|,\qquad b^0_d(x)=\bigl|\lbrace y\in\mathbb T^{d-1}:(x,y)\in R_d\rbrace\bigr|,\qquad V_d=|R_d|\quad(d\ge1). \tag{10.9}
```

By Lemma 10.4 and Tonelli's theorem, $`b_d`$ is a Borel function of $`(\theta,x)`$ and $`b^0_d`$ a Borel function of $`x`$, both with values in $`[0,1]`$, and $`V_d=\int_0^{3/4}b^0_d(x)\,dx`$ for $`d\ge2`$. For the seeds: $`b_2(\theta,\cdot)=b^0_2=\tfrac12`$ on $`(0,\tfrac12)`$ and $`0`$ on $`(\tfrac12,\tfrac34)`$, $`V_1=\tfrac12`$ and $`V_2=\tfrac14`$.

A *state* is a triple $`\Phi=(b^0,b,c)`$, where $`b^0`$ is a bounded nonnegative Borel function on the bands $`(0,\tfrac12)\cup(\tfrac12,\tfrac34)`$, $`b`$ is a bounded nonnegative Borel function on $`\Theta\times\bigl((0,\tfrac12)\cup(\tfrac12,\tfrac34)\bigr)`$, and $`c\ge0`$ is a real number, the *scalar entry* $`c(\Phi)`$. States are ordered entrywise, at every point. Define $`\mathcal U\Phi=(b^{0\prime},b',c')`$ by

```math
c'=\int_0^{3/4}b^0(v)\,dv, \tag{10.10}
```

```math
b'(\theta,x)=\int_{g(\theta,x)}^{\min(\frac34,\ \frac12+f(\theta,x))}b(x,v)\,dv\qquad(0<x<\tfrac12), \tag{10.11}
```

```math
b'(\theta,\tfrac12+u)=\ell(\theta,u)\,c+2\int_{\frac12+\frac12e(\theta,u)}^{\frac12+\frac12\phi(\theta,u)}b(u,v)\,dv\qquad(0<u<\tfrac14), \tag{10.12}
```

```math
b^{0\prime}(x)=\int_0^{\min(\frac34,\ \frac12+f_0(x))}b(x,v)\,dv\quad(0<x<\tfrac12),\qquad b^{0\prime}(\tfrac12+u)=\ell_0(u)\,c+2\int_{\frac12+\frac12e_0(u)}^{\frac12+\frac12\phi_0(u)}b(u,v)\,dv\quad(0<u<\tfrac14), \tag{10.13}
```

where, as in (6.5),

```math
\ell=\max\bigl(0,\ \min(h+\tfrac12,\,2g)-h\bigr),\qquad e=\max(h,\,2g),\qquad\phi=\max\bigl(e,\ \min(\tfrac12,\,h+\tfrac12)\bigr), \tag{10.14}
```

evaluated at $`(\theta,u)`$, and $`\ell_0,e_0,\phi_0`$ are the same expressions with $`h_0(u)`$ and $`g_0=0`$. Note that $`\ell=\max\bigl(0,\min(\tfrac12,\,2g-h)\bigr)`$.

The integrand in (10.11) to (10.13) is the inner function $`b`$ at the context $`x`$, respectively $`u`$; the parent's context $`\theta`$ enters only through $`f`$ and $`g`$. Every function row integrates $`b`$ and uses the scalar entry; the root function $`b^0`$ enters only the scalar row. This is the pattern of Section 6.2, with the root in the role of type $`A`$ and the inner function in the role of type $`B`$. By (Q5) the interval in (10.11) is nonempty and lies in $`[0,\tfrac34]`$. By (Q2) and (Q3), $`0\le e\le\phi\le\tfrac12`$ and $`0\le e_0\le\phi_0\le\tfrac12`$, so the intervals of integration in (10.12) and (10.13) lie in $`[\tfrac12,\tfrac34]`$. `REPORT.md` 3.5 and the certificate program write the cut-off $`\tfrac12+f(\theta,u)`$ as $`c`$ (a cut-off, not a scalar entry); in that notation $`\tfrac12+\tfrac12e=\max(c,\tfrac12+g)`$, $`\tfrac12+\tfrac12\phi=\max\bigl(\tfrac12+\tfrac12e,\ \min(c+\tfrac14,\tfrac34)\bigr)`$, and $`\ell=\max\bigl(0,\min(\tfrac12,\,2g-2c+1)\bigr)`$.

**Lemma 10.16 (Lemma V, the volume recursion).** For $`d\ge2`$ put $`\Phi_d=(b^0_d,\,b_d,\,V_{d-1})`$. Then

```math
\Phi_2=\bigl(\tfrac12\mathbf 1_{(0,1/2)},\ \tfrac12\mathbf 1_{(0,1/2)},\ \tfrac12\bigr),\qquad\Phi_d=\mathcal U\Phi_{d-1}\quad\text{for all }d\ge3,
```

with equality at every $`\theta\in\Theta`$ and at every point of both bands. (In $`\Phi_2`$ the middle entry is the function $`(\theta,x)\mapsto\tfrac12\mathbf 1_{(0,1/2)}(x)`$.)

*Proof.* (This is the proof of the volume check, `VOLUME-CHECK.md` Section 1; it is the proof of Lemma 6.1 with the context added.) $`\Phi_2`$ was computed above. Let $`d\ge3`$.

*Scalar row.* $`V_{d-1}=\int_0^{3/4}b^0_{d-1}`$, which is (10.10).

*Lower rows.* For $`0<x<\tfrac12`$ the fibre of $`S_d[\theta]`$ over $`x`$ is, by (L), $`\lbrace y\in S_{d-1}[x]:g(\theta,x)<y_1<\tfrac12+f(\theta,x)\rbrace`$. By Tonelli's theorem over the first coordinate $`v=y_1`$ of $`y`$, whose fibre in $`S_{d-1}[x]`$ has measure $`b_{d-1}(x,v)`$ for $`v`$ in the bands and is empty for every other $`v`$ (in particular for $`v\ge\tfrac34`$), its measure is (10.11) with $`b=b_{d-1}`$.

*Upper rows.* For $`0<u<\tfrac14`$ the fibre over $`\tfrac12+u`$ is $`\lbrace y:2y\in G_d[\theta](u)\rbrace`$, of measure $`|G_d[\theta](u)|`$ by (N4). In $`G_d[\theta](u)`$ the coordinate $`\bar s`$ ranges over the arc of points that have a signed lift, and $`\bar s\mapsto s`$ carries Haar measure on that arc to Lebesgue measure on the window (10.4). By Tonelli's theorem, with $`h=h(\theta,u)`$,

```math
|G_d[\theta](u)|=\int_h^{h+1/2}\mu(s)\,ds,\qquad\mu(s)=\begin{cases}V_{d-2},& s<2g(\theta,u),\\ |G_{d-1}[u](s/2)|,& 2g(\theta,u)<s<\tfrac12,\\ 0,&\text{otherwise.}\end{cases}
```

The part of the window with $`s<2g`$ is an interval of length $`\ell(\theta,u)`$; the part with $`2g<s<\tfrac12`$ is the interval $`(e,\phi)`$ (empty when $`e=\phi`$). Finally $`|G_{d-1}[u](w)|=b_{d-1}(u,\tfrac12+w)`$ for $`0<w<\tfrac14`$: for $`d-1\ge3`$ this is the identity "measure of the upper fibre $`=`$ measure of the angular set" just shown, applied to $`S_{d-1}[u]`$; for $`d-1=2`$ both sides vanish. The substitution $`v=\tfrac12+\tfrac s2`$ gives (10.12), the factor $`2`$ being $`ds/dv`$.

*Root rows.* The same with $`f_0`$, $`g_0=0`$ and $`h_0`$: the lower child is $`S_{d-1}[x]`$, the free tail is $`R_{d-2}`$, of measure $`V_{d-2}`$, and the continuation is $`G_{d-1}[u](s/2)`$. This gives (10.13). $`\square`$

**Lemma 10.17 (positivity).** $`\mathcal U`$ is additive, positively homogeneous and monotone.

*Proof.* As for Lemma 6.2: every entry of $`\mathcal U\Phi`$ is an integral of $`b^0`$ or of $`b`$ over an interval that depends only on the row, with weight $`1`$ or $`2`$, plus the nonnegative multiple $`\ell\,c`$ or $`\ell_0\,c`$ of the scalar entry. $`\square`$

**Lemma 10.18 (a sub-eigenvector dominated by a true state).** Let $`\Psi`$ be a state, $`\lambda>0`$, $`\kappa>0`$, and let $`d_0\ge2`$ be an integer. If $`\mathcal U\Psi\ge\lambda\Psi`$ and $`\Phi_{d_0}\ge\kappa\Psi`$, then $`\Phi_{d_0+n}\ge\kappa\lambda^n\Psi`$ for every integer $`n\ge0`$; in particular $`V_{d_0+n-1}\ge\kappa\lambda^n\,c(\Psi)`$.

*Proof.* As for Lemma 6.3, with Lemmas 10.16 and 10.17 in place of Lemmas 6.1 and 6.2. $`\square`$

### 10.8 The certificate

#### 10.8.1 Step states and the lower cell operator

Let $`\delta=\tfrac1{96000}`$. The *x-cells* are $`I_j=[j\delta,(j+1)\delta)`$ for $`0\le j<72000`$: *lower cells* for $`j<48000`$ and *upper cells* for $`48000\le j<72000`$. The *context cells* are $`J_i=[20i\delta,\ 20(i+1)\delta)`$ for $`0\le i<2400`$. Each context cell is the union of $`20`$ consecutive x-cells, and the context cells cover $`[0,\tfrac12)`$. For an x-cell $`I_j`$ with $`j<48000`$ let $`\iota(j)=\lfloor j/20\rfloor`$, the index of the context cell that contains it. An upper cell is $`I_{48000+j'}=\tfrac12+I_{j'}`$ with $`0\le j'<24000`$: its parameter $`u`$ ranges over $`I_{j'}`$, whose context cell is $`J_{\iota(j')}`$.

A *step state* is a state $`\Xi=(\xi^0,\xi,c)`$ such that $`\xi^0`$ is constant on each $`I_j`$ (intersected with the bands) and $`\xi`$ is constant on each $`(J_i\cap\Theta)\times I_j`$ (intersected with the bands); it is an *integer step state* if all these values and $`c`$ are integers. We write $`\xi_i`$ for the step function $`v\mapsto\xi(\theta,v)`$, $`\theta\in J_i`$. Put

```math
D_{\rm c}=3000\cdot96000=288{,}000{,}000 .
```

Here $`3000`$ is the least common multiple of $`4`$ and of the denominators of the eight coefficients in (10.2) and (10.3). So each affine function of (10.2), (10.3) takes values in $`\tfrac1{D_{\rm c}}\mathbb Z`$ at the corners of the cells.

The *lower cell operator* $`\mathcal U_{\rm lo}`$ maps a nonnegative step state $`\Xi`$ to the step state $`\mathcal U_{\rm lo}\Xi`$ whose values are as follows; infima and suprema are taken over the closed rectangle $`\overline{J_i}\times\overline{I_j}`$ for a lower row $`j`$ and over $`\overline{J_i}\times\overline{I_{j'}}`$ for an upper row $`j=48000+j'`$ (over $`\overline{I_j}`$, respectively $`\overline{I_{j'}}`$, for the root rows), and an integral over an interval whose upper end does not exceed its lower end is $`0`$.

* Inner lower rows ($`j<48000`$): $`\displaystyle\int_{\sup g}^{\inf\min(3/4,\ 1/2+f)}\xi_{\iota(j)}(v)\,dv`$.
* Inner upper rows ($`j=48000+j'`$, $`u\in I_{j'}`$): $`\displaystyle\max\bigl(0,\min(\tfrac12,\ 2\inf g-\sup h)\bigr)\,c\;+\;2\int_{\max(\sup(1/2+f),\ 1/2+\sup g)}^{\min(\inf(1/2+f)+1/4,\ 3/4)}\xi_{\iota(j')}(v)\,dv`$.
* Root rows: the same with $`f_0`$, $`g_0=0`$ and $`h_0`$ (there is no context variable).
* Scalar row: $`\int_0^{3/4}\xi^0`$.

All limits lie in $`\tfrac1{D_{\rm c}}\mathbb Z`$ and the step functions have cells of width $`\delta=3000/D_{\rm c}`$. So for an integer step state every value of $`D_{\rm c}\,\mathcal U_{\rm lo}\Xi`$ is an integer, which the program computes exactly. This is the "lower operator" of `SCEPTIC.md` 3.5 and of `cert_exact.py` (the function `rows_for` with `low=True`); the table of `VOLUME-CHECK.md` Section 4 matches it with Lemma 10.16 item by item (clip, gate, root clip, limits, child contexts $`x`$ and $`u`$, the factor $`2`$, the free length, the scalar entry of the free branch, the root rows into the inner family, the seed, the rounding).

**Lemma 10.19 (the lower cell operator is a minorant).** **[supplied]** Let $`\Xi`$ be a nonnegative step state. Then at every point of every cell, that is, for every $`\theta\in J_i\cap\Theta`$ and every $`x\in I_j`$ in the bands, $`(\mathcal U_{\rm lo}\Xi)(\theta,x)\le(\mathcal U\Xi)(\theta,x)`$. The same holds for the root rows, and the scalar rows are equal.

*Proof.* For $`x\in I_j`$ the context of the integrand in (10.11), respectively (10.12), is $`x`$, respectively $`u`$, and it lies in the context cell $`J_{\iota(j)}`$, respectively $`J_{\iota(j')}`$, for every point of the cell. So the integrand is the same nonnegative step function at every point of the cell. *Lower rows:* the interval $`\bigl(g(\theta,x),\ \min(\tfrac34,\tfrac12+f(\theta,x))\bigr)`$ contains $`\bigl(\sup g,\ \inf\min(\tfrac34,\tfrac12+f)\bigr)`$. *Upper rows:* $`\ell=\max(0,\min(\tfrac12,2g-h))`$ is nondecreasing in $`g`$ and nonincreasing in $`h`$, so $`\ell(\theta,u)\ge\max\bigl(0,\min(\tfrac12,2\inf g-\sup h)\bigr)`$, and $`c\ge0`$. The continuation interval of (10.12) at $`(\theta,u)`$ is $`\bigl(\max(\tfrac12+f,\tfrac12+g),\ \max(\tfrac12+\tfrac12e,\ \min(\tfrac12+f+\tfrac14,\tfrac34))\bigr)`$; it contains $`\bigl(\max(\sup(\tfrac12+f),\tfrac12+\sup g),\ \min(\inf(\tfrac12+f)+\tfrac14,\tfrac34)\bigr)`$ whenever the latter is nonempty. An integral of a nonnegative function over a smaller interval is smaller. The root rows are the same with $`f_0`$ and $`g_0=0`$. $`\square`$

#### 10.8.2 The iteration from the exact seed

Let $`w_0=2^{30}\Phi_2`$: the integer step state whose two functions equal $`2^{29}`$ on the lower cells and $`0`$ on the upper cells, with scalar entry $`2^{29}`$. For $`k\ge0`$ let

```math
w_{k+1}=\Bigl\lfloor\frac{D_{\rm c}\,\mathcal U_{\rm lo}(w_k)}{2^{s_k}}\Bigr\rfloor\qquad\text{(entrywise),} \tag{10.15}
```

where $`s_k\ge0`$ is the shift chosen by the program (it keeps all entries below $`2^{29}`$; its value does not matter for validity), and put $`\kappa_k=2^{s_0+\dots+s_{k-1}}/(2^{30}D_{\rm c}^{\,k})`$.

**Lemma 10.20 (domination by the true states).** $`\Phi_{2+k}\ge\kappa_k\,w_k`$ for every $`k\ge0`$, at every $`\theta\in\Theta`$ and every point of both bands, and in the scalar entry.

*Proof.* (The chain of `VOLUME-CHECK.md` Section 5, steps 1 to 4.) For $`k=0`$ this is an equality. If $`\Phi_{2+k}\ge\kappa_kw_k`$, then by (10.15), Lemma 10.19, Lemma 10.17 and Lemma 10.16,

```math
w_{k+1}\ \le\ 2^{-s_k}D_{\rm c}\,\mathcal U_{\rm lo}(w_k)\ \le\ 2^{-s_k}D_{\rm c}\,\mathcal U(w_k)\ \le\ 2^{-s_k}D_{\rm c}\,\kappa_k^{-1}\,\mathcal U(\Phi_{2+k})\ =\ \kappa_{k+1}^{-1}\,\Phi_{3+k}.\qquad\square
```

Because the iterates start at the true state of depth $`2`$, no separate initial-domination lemma (like Lemma 6.4) is needed.

#### 10.8.3 The finite computation

**Proposition 10.21.** All entries of the integer step state $`w_{40}`$ are positive; the smallest is $`67232189`$, and the scalar entry is $`c(w_{40})=339377366`$. Moreover

```math
D_{\rm c}\,\mathcal U_{\rm lo}(w_{40})\ \ge\ \lambda_{\rm m}\,D_{\rm c}\,w_{40} \tag{10.16}
```

holds in each of the $`2400\cdot72000+72000=172{,}872{,}000`$ cell entries (the inner rows of every context cell, and the root rows) and in the scalar entry. Consequently $`\mathcal Uw_{40}\ge\lambda_{\rm m}w_{40}`$.

*Proof (computer-assisted).* The program `cert_lean.py`, with `cert_exact.py` (which it imports for the grid, the cell operators and the exact integration), is run with the arguments `m2 24000 2400 40`. These select the profile (10.2), (10.3), typed in `cert_exact.py` as the cut-off $`\tfrac{11}{40}+\tfrac{1417}{1000}x-\tfrac{27}{1000}\theta`$, the gate piece $`\tfrac8{125}-\tfrac{11}{30}x-\tfrac4{25}\theta`$ and the root cut-off $`\tfrac{31}{100}+\tfrac{121}{100}x`$, each capped at $`\tfrac34`$ as in Remark 10.3(a); $`96000=4\cdot24000`$ x-cells per unit length; $`2400`$ context cells; $`40`$ iterations. The program computes $`w_1,\dots,w_{40}`$ by (10.15) in exact integer arithmetic (64-bit integers; `assert` statements in the program check that no prefix sum or product with the scalar entry leaves the range below $`2^{62}`$), then the integers $`a=(D_{\rm c}\,\mathcal U_{\rm lo}w_{40})_{\rm cell}`$, and decides (10.16). For each cell, (10.16) reads $`10^9\,a\ge559610553\,D_{\rm c}\,b`$ with $`b=(w_{40})_{\rm cell}`$.

**[supplied]** The decision is made as follows, and it is rigorous. For each cell the program computes in IEEE double precision the quotient $`\hat q`$ of $`a`$ by $`b\,D_{\rm c}`$ (here $`b<2^{29}`$ and $`D_{\rm c}<2^{29}`$ are exact in double precision; every row value is below $`1.5\cdot2^{62}<2^{63}`$, so the 64-bit integer arithmetic cannot overflow, and the int32 storage in `cert_lean.py` cannot wrap because of the minimal shift, which the assert after the cast would not catch by itself). Two roundings in the numerator and the product and one in the division, each of relative size at most $`2^{-53}`$, give $`|\hat q/q-1|<5\cdot10^{-16}`$ for the exact quotient $`q`$. Every cell with $`\hat q<\widehat{\lambda_{\rm m}(1+10^{-12})}`$, the floating-point value of $`\lambda_{\rm m}(1+10^{-12})`$ (relative error below $`4\cdot10^{-16}`$), is decided again in exact integer arithmetic. Every other cell satisfies $`q>\lambda_{\rm m}(1+10^{-12})(1-10^{-15})>\lambda_{\rm m}`$. The scalar entry is decided in exact integer arithmetic. The run reports that no cell needed the exact decision (`lower_cells_redone_exactly` $`=0`$) and that no inequality failed (`lower_exact_failures` $`=0`$; this counts the exact decisions, the scalar one included). The smallest floating-point ratio over all cells and the scalar entry was $`0.5596105548860495`$. (The three error bounds used here are checked in exact rational arithmetic by `check_numbers_m2.py`.)

The program checks that all entries of $`w_{40}`$ are positive (it stops otherwise) and prints the smallest one. The scalar entry $`339377366`$ is printed by `cert_c0.py` (Section 10.8.4), which reruns the same 40 steps with the same routines and reaches a vector with the same hash. Finally, by Lemma 10.19, $`\mathcal Uw_{40}\ge\mathcal U_{\rm lo}w_{40}\ge\lambda_{\rm m}w_{40}`$ at every point. $`\square`$

**Corollary 10.22.** $`V_d\ge c_0\,\lambda_{\rm m}^{\,d}`$ for every $`d\ge41`$, where $`c_0=\kappa_{40}\cdot339377366\cdot\lambda_{\rm m}^{-41}>0`$. With the shift sum $`s_0+\dots+s_{39}=1091`$ recorded by `cert_c0.py`, $`\kappa_{40}=2^{1091}/(2^{30}D_{\rm c}^{40})`$ and $`0.766455666<c_0<0.766455667`$.

*Proof.* By Lemma 10.20, $`\Phi_{42}\ge\kappa_{40}w_{40}`$. By Proposition 10.21, $`\mathcal Uw_{40}\ge\lambda_{\rm m}w_{40}`$. Lemma 10.18 with $`d_0=42`$ gives $`V_{41+n}\ge\kappa_{40}\lambda_{\rm m}^n\cdot339377366`$ for every $`n\ge0`$. The decimal bounds for $`c_0`$ were computed exactly from the three integers $`339377366`$, $`1091`$ and $`D_{\rm c}`$ by `check_numbers_m2.py`. The positivity of $`c_0`$ needs neither the value of the shift sum nor that of the scalar entry, only that the latter is positive. $`\square`$

For instance the certified $`V_{41}\ge3.5302768417\cdot10^{-11}`$. The intermediate numbers $`\kappa_k\,c(w_k)`$ are lower bounds for $`V_{1+k}`$ at every depth; for $`d=9`$, $`V_9\ge0.0041251348258`$, against the exact $`V_9=0.0041262643287\ldots`$ of Section 10.10.

**Remark 10.23 (the upper half, and how this profile compares; not used).** **[supplied]** The same program also runs an upper iteration, from $`u_0=w_{40}+1`$ by $`u_{k+1}=\lfloor D_{\rm c}\,\mathcal U_{\rm up}(u_k)/2^{s'_k}\rfloor+1`$, where the *upper cell operator* $`\mathcal U_{\rm up}`$ uses the widest limits over each closed cell (so, by the reverse of the proof of Lemma 10.19, $`\mathcal U\le\mathcal U_{\rm up}`$ pointwise). With the same screen it reports $`D_{\rm c}\,\mathcal U_{\rm up}(u_{40})\le\lambda_{\rm m}^+D_{\rm c}\,u_{40}`$ in every entry, where $`\lambda_{\rm m}^+=\tfrac{111932197}{2\cdot10^8}=0.559660985`$ (`upper_exact_failures` $`=0`$, upper vector hash `f08848e9…`). All entries of $`u_{40}`$ are at least $`1`$ and all entries of $`\Phi_2`$ at most $`\tfrac12`$, so $`\Phi_2\le\tfrac12u_{40}`$; Lemmas 10.16 and 10.17 give $`\Phi_{2+n}\le\tfrac12(\lambda_{\rm m}^+)^nu_{40}`$, and hence $`V_d\le\tfrac12c(u_{40})(\lambda_{\rm m}^+)^{d-1}`$ for all $`d\ge1`$. With Corollary 10.22, the growth rate of the volumes of this profile lies in $`[\lambda_{\rm m},\lambda_{\rm m}^+]=[0.559610553,\ 0.559660985]`$, and the constants $`2\sqrt{(2/d)\ln(1/V_d)}`$ have all their limit points in $`\bigl[2\sqrt{2\ln(1/\lambda_{\rm m}^+)},\ C_{\rm m}\bigr]`$, where $`2.154853243263<2\sqrt{2\ln(1/\lambda_{\rm m}^+)}<2.154853243264`$. So a finer certificate for this profile cannot bring the limiting constant below $`2.154853`$. This is a statement about one profile, not about the method. Since $`\lambda_{\rm m}>\lambda_1^+`$, and $`V_{A,d}\le3(\lambda_1^+)^{d-1}`$ by Remark 8.4, one has $`V_d/V_{A,d}\to\infty`$: the memory-2 root blocks are larger than the blocks $`S^A_d`$ for all large $`d`$, not only better certified. The upper half was replayed with the same results by the judge and for this section (Section 10.8.4). It has been checked by this one program only, and nothing in Theorem 10.1 depends on it.

#### 10.8.4 Files, replay commands and replay results

The programs use Python 3 and the numpy library. `cert_lean.py` imports `cert_exact.py`, and `cert_c0.py` imports both, from their own directory, so they are run with `-B -E -s` and not with `-I`. They check their integer ranges with `assert` statements. **Never run them with `-O` or with `PYTHONOPTIMIZE` set:** the range checks would be skipped and a normal-looking result printed.

| file | bytes | SHA-256 | role |
|---|---|---|---|
| `cert_exact.py` | 12410 | `e586d572b7871fcb67bf7805f3263772d08726081125f5cda7de41c7eacb3163` | grid, cell operators $`\mathcal U_{\rm lo}`$ and $`\mathcal U_{\rm up}`$, exact integration, seed, decision; by the author of the certificate |
| `cert_lean.py` | 5057 | `8e0303d65723efd44153f68e052293681b2de1a6f355518c31b0dca22352475e` | memory-lean driver of the same routines; the decisive run |
| `cert_c0.py` | 2508 | `af7aac81876f0cad3e528bfdfc0da068b0b256fb61a8e5f27ef9634578ebf168` | reruns the 40 lower steps unchanged and prints the shift sum, the scalar entry, the vector hash and $`c_0`$; by the volume check |

Commands, from a directory that holds the three files:

```sh
python3 -B -E -s cert_lean.py m2 24000 2400 40       # lower and upper halves (about 6 minutes, about 4 GB of memory)
python3 -B -E -s cert_lean.py m2 24000 2400 40 0     # lower half only (about 3 minutes)
python3 -B -E -s cert_c0.py 24000 2400 40            # shift sum, scalar entry and c_0 (about 3 minutes)
python3 -B -E -s cert_exact.py two 200000 1 45       # calibration on the profile (2.1), (2.2) (seconds)
```

The decisive output of the first command is the following JSON line (reformatted; the floating-point fields `lower_float`, `upper_float`, the two `..._decimal` fields and the time are omitted; `lower_float` is $`0.5596105548860495`$):

```
{"profile": "m2", "M": 24000, "NT": 2400, "x_mesh": "1/96000", "context_mesh": "20/96000", "iters": 40,
 "D": 288000000, "state_bits": 30,
 "lower_certified": "559610553/1000000000", "lower_exact_failures": 0, "lower_cells_redone_exactly": 0,
 "lower_vector_sha256": "799d84b1c052d556a4456b838020af3e57171a37f417f60126551224498f4db5",
 "lower_vector_min": 67232189,
 "upper_certified": "111932197/200000000", "upper_exact_failures": 0, "upper_cells_redone_exactly": 0,
 "upper_vector_sha256": "f08848e9d53b16de8bcd968c456082dd53523b252b2e0f48e9c75bef6db2c721"}
```

The vector hashes are SHA-256 digests of the integer vectors $`w_{40}`$ and $`u_{40}`$ in the form in which the program stores them (function `digest` of `cert_lean.py`). The vectors are regenerated deterministically from the seed, so a replay must reproduce them exactly.

Runs, all with the unchanged programs above (the logs are internal and listed by SHA-256 for the record; the judge used copies without docstrings, which the volume check found equal to these as Python syntax trees):

| run | log (SHA-256) | command | result | time |
|---|---|---|---|---|
| the author of the certificate | `cert2_m2_24000_2400.log` (`11fd8c1969b769f3d7a4a270b6ea734ae869cffb97a46d97e5aba7b2745601b5`) | first | as above | 467.5 s |
| the judge | `lean_m2_24000_2400.log` (`bff734873ae9c6273750959946be033c0962b48ba8586b8ae56000cd1d3a59b3`) | first | identical, both hashes | 361.7 s |
| the volume check | `replay_lean_m2_24000_2400_lower.log` (`e9b0f2b792adc99807d812744f715fbd4b3a846fa049002534f0acbaba1ef938`) | second | identical lower half | 186 s |
| the volume check | `cert_c0_24000_2400.out` (`42c62a9a7363f1d2d99cab5c73a16375c142ce51a1486b6ce5b66eb388ac2c5e`) | third | shift sum 1091, scalar entry 339377366, smallest entry 67232189, final hash `799d84b1…`, $`c_0=0.766455666549`$ | 181 s |
| this section | `lean_m2_24000_2400.log` (`a7245f36c8061d9a1b274cdfb82ab73e7b1c375eb281505b10da0f7875ac8e04`) | first | identical, both hashes | 350.9 s |
| this section | `c0_24000_2400.log` (`294375c9416be8aaf4b0c2de7387c7515856a14b47b1b3839d6927cd09ae45db`) | third | identical to the volume check's | 177 s |
| this section | `two_200000_1.log` (`c254e7ea746fe258d5501f5cc497b8dacb2e7ada35da46f333b3a6eefcb57b0c`) | fourth | lower `27975627/50000000`, upper `559516033/1000000000`, vector hashes `23173716…` and `f3ac2671…`, identical to the author's and the judge's | 2.6 s |

All runs were made on a second machine. The replays for this section were made on 28 November 2026 between 8:05 and 8:15 PM Pacific (04:05 to 04:15 UTC on 29 November) with CPython 3.9.6 and numpy 2.0.2, at reduced priority, one program at a time, by the shell script `run_replay.sh` (Section 10.12). Their logs differ from the earlier ones only in the timing fields. Item 4 of Section 10.10 explains the calibration. For version 2.3 the first, third and fourth commands above and `check_numbers_m2.py` were run again on 29 November 2026 from the files in `verify/memory2` of this repository, with CPython 3.9.6 and numpy 2.0.2, one program at a time: the three logs equal those listed above apart from the timing fields (the same certified rates, $`0`$ failures and the same vector hashes), and the output of `check_numbers_m2.py` is byte-identical to the stored one (Section 10.12).

**Fourth replay and a second implementation (the section's final referee, after 8:40 PM Pacific on 28 November).** `cert_lean.py` was replayed unchanged on the second machine in 347 s with identical lower and upper results (vector hashes `799d84b1…` and `f08848e9…`, 0 failures), `cert_c0.py` in 169 s (shift sum 1091, scalar entry 339377366, $`c_0=0.766455666549`$), and the calibration matched; the logs equal those above apart from timing. The referee also wrote its own implementation of the lower cell operator and the iteration (an internal program). It reproduces the vector $`w_{40}`$ bit for bit (hash `799d84b1…`) and decides all $`172{,}872{,}001`$ inequalities in exact integer arithmetic, with no floating-point screen and $`0`$ failures; the exact smallest ratio is $`\tfrac{14467409982871289}{25852639584000000}`$. Its author had read the first program, so it is a second implementation, not an independent one.

#### 10.8.5 What the computation establishes and what it does not

* It establishes the $`172{,}872{,}001`$ integer inequalities (10.16) for one explicit integer vector, by exact integer arithmetic behind a floating-point screen whose error bound makes the decision rigorous. With Lemmas 10.16 to 10.20, which are proved above, this implies $`V_d\ge c_0\lambda_{\rm m}^d`$ for all $`d\ge41`$. No sampling and no Monte Carlo is involved.
* It does not establish, and is not used for, Theorems 10.5 and 10.13 or Lemmas 10.16 and 10.19; those are proved in the text.
* Its trustworthiness rests on the 64-bit integer arithmetic of numpy (with the asserted ranges), on IEEE double precision for the screen, on the correctness of two short programs (read line by line by the judge, and compared symbol by symbol with Lemma 10.16 by the volume check), and on the agreement of four runs. Replays of one program test its determinism, not its correctness. An independently written enclosure exists only at a coarser accuracy (Section 10.10, item 5). The computation has not been checked by a proof assistant.

### 10.9 Assembly: proof of Theorem 10.1

*Proof of Theorem 10.1.* Fix $`d\ge41`$, and put $`S=R_d`$ and $`V=V_d`$. By Corollary 10.22, $`V\ge c_0\lambda_{\rm m}^d>0`$; and $`V\le\tfrac34<1`$, because the first coordinate of every point of $`R_d`$ lies in $`(0,\tfrac34)`$. By Lemma 10.4, $`S`$ is Borel, and by Theorem 10.13 the hypotheses of Theorem 5.1 hold with the trims and energies of $`R_d`$, $`c=c_d`$, $`K=2(d-1)`$, $`C_*=C_d`$ and $`M=M_d`$. (This is the place where Theorem 5.1 needs $`V>0`$, which Theorem 10.13 does not give and the certificate does, as the second review notes.) Theorem 5.1 gives, for all $`N\ge N_0(d)`$,

```math
r_3(N)\ \ge\ N\,(\ln N)^{-(d-1)}\exp\Bigl(-2\sqrt{\tfrac2d\,\ln(1/V_d)\,\ln N}\Bigr),
```

and Corollary 5.2 gives

```math
\limsup_{N\to\infty}\frac{\ln(N/r_3(N))}{\sqrt{\ln N}}\ \le\ 2\sqrt{\frac2d\,\ln\frac1{V_d}}\ \le\ 2\sqrt{2\ln\frac1{\lambda_{\rm m}}+\frac2d\,\ln\frac1{c_0}}. \tag{10.17}
```

The left side does not depend on $`d`$. Letting $`d\to\infty`$ on the right gives Theorem 10.1. $`\square`$

The order of limits is that of Section 8.1: $`d`$ is fixed while $`N\to\infty`$; the threshold $`N_0(d)`$ and the power of $`\ln N`$ depend on $`d`$; only afterwards does $`d`$ tend to infinity. The multipliers $`M_d`$ grow with $`d`$; as explained after Theorem 5.1, this costs nothing. No statement uniform in $`d`$ is made or needed. The threshold $`N_0(C)`$ of Theorem 10.1 is not computed; it is at least as large as those discussed in Section 0.2.

The chain of dependencies of Theorem 10.1 is: Definition 10.2; Lemma 10.4; Theorem 10.5 and Corollary 10.6; Lemmas 10.9 to 10.12 and Theorem 10.13; Theorem 5.1 and Corollary 5.2; Lemmas 10.16 to 10.20, Proposition 10.21 and Corollary 10.22.

**Remark 10.24 (Corollary 2; not claimed).** **[supplied]** The proof of Corollary 2 in Section 8.3 uses only (B3) with a multiplier that is a power of two, the trim bound (B1), and a bound $`V_{A,d}\ge c_0\lambda^d`$. Theorem 10.13 and Corollary 10.22 provide the same for $`R_d`$, so the same argument would give $`\lim_n r_3\bigl((\mathbb Z/q\mathbb Z)^n\bigr)^{1/n}\ge\lambda_{\rm m}q`$ for odd $`q\ge3`$. This has not been read by anyone and is not claimed. By Remark 0.2(d) it would not be the best known base for any odd $`q\le17`$ or for $`q=23`$; for example $`9\lambda_{\rm m}=5.036\ldots<\sqrt{30}`$ and $`23\lambda_{\rm m}=12.871\ldots<\sqrt{171}`$ (all six comparisons of Remark 0.2(d) were checked exactly by `check_numbers_m2.py`).

### 10.10 Checks not used in any proof

These checks guard against transcription errors between the definitions, the operator and the programs. None of them is used in a proof, and each says exactly what it covers.

1. *Exact volumes from the definition, two ways* (`VOLUME-CHECK.md` Section 2; programs `direct_cells.py`, `recursion_exact.py`, `exact2d.py`, `compare_AB.py`). Method A unfolds rules (L), (U), (G) literally into convex polytopes (1, 1, 3, 15, 47, 155, 543 and 1851 of them for $`d=1,\dots,8`$) and integrates their indicator functions exactly; it never uses an operator. Method B is Lemma 10.16 on exact piecewise-polynomial fibre functions. The two agree as rational numbers for $`V_1,\dots,V_8`$ (the denominator of $`V_8`$ has 1,007 digits), for $`|S_d[\theta]|`$ at $`\theta\in\lbrace \tfrac1{1000},\tfrac1{10},\tfrac7{20},\tfrac{49}{100}\rbrace`$ and $`d=3,\dots,6`$, and for the integrals of $`b_d`$ over five rectangles of the $`(\theta,x)`$ domain, $`d=3,\dots,6`$. Values, truncated: $`V_3=\tfrac{6411}{48400}=0.1324586776859\ldots`$, $`V_4=\tfrac{111908334761457477548588279078867}{1491422028441492021471076480000000}=0.0750346532553\ldots`$, $`V_5=0.0420703997114\ldots`$, $`V_6=0.0235321001493\ldots`$, $`V_7=0.0131724723659\ldots`$, $`V_8=0.0073728241819\ldots`$, and, by Method B only, $`V_9=0.0041262643287\ldots`$. Across the four contexts $`|S_4[\theta]|`$ ranges from $`0.0745785`$ to $`0.0755600`$, so from $`d=4`$ on the context-dependent clip, gate and continuation are all exercised. Limits: both methods were written by one author from one reading of `REPORT.md` 3.1, and they share the exact primitives of `exact2d.py` (polygon clipping and polynomial integration), which were tested on simplices (exactly $`1/n!`$ for $`n\le6`$) and on 60 random polytopes against an independent floating-point hull volume (relative difference at most $`9.0\cdot10^{-15}`$). A misreading shared by both would not show in their agreement; items 2 to 6 are other readings.
2. *The certificate's own iteration encloses the exact volumes* (`cert_depths.py`, `cert_allcells.py`). Iterating the lower and the upper cell operators of the decisive grid from the exact seed, with the exact scales $`\kappa_k`$, the exact $`V_d`$ lies inside the two bounds at every $`d=3,\dots,8`$, at between $`0.49988`$ and $`0.49997`$ of the interval; the relative half-width of the interval grows from $`1.1\cdot10^{-5}`$ ($`d=3`$) to $`2.3\cdot10^{-4}`$ ($`d=8`$), and its midpoint differs from the exact volume by at most $`2.6\cdot10^{-8}`$ relatively. Cell by cell: no violation at 920 exact points per depth ($`d=3,\dots,8`$) on the decisive grid, nor at all 108,000 inner and 1,800 root cells of a moderate grid (x-mesh $`\tfrac1{2400}`$, context mesh $`\tfrac1{120}`$) at $`d=3,4,5`$. A point test is a necessary condition for Lemma 10.19, which itself holds by its proof.
3. *Pointwise tests of the cell operators.* The author's `pcheck.py`: 14,000 exact rational points on four grids, for random integer step states, with $`\mathcal U`$ computed directly from rules (L), (U), (G): no violation of $`\mathcal U_{\rm lo}\le\mathcal U\le\mathcal U_{\rm up}`$. The volume check's `pcheck_mine.py`, with its own exact operator: 6,480 points, no violation.
4. *Calibration on the profile of Sections 2 to 8.* With no context and the clips and gates of (2.1), (2.2) (Remark 10.3(b)), the same program at x-mesh $`\tfrac1{800000}`$ gives the enclosure $`\bigl[\tfrac{27975627}{5\cdot10^7},\ \tfrac{559516033}{10^9}\bigr]=[0.55951254,\ 0.559516033]`$. It contains the bracket $`[\lambda_1,\lambda_1^+]=[0.5595125578,\ 0.5595150806]`$ of Proposition 7.4, which was obtained by a different method (spline states, Section 7). So where the two operators overlap, the step program computes the operator of Section 6. In the same spirit the two exact programs of item 1 give, for that profile, the same $`V_{A,d}`$ ($`d\le8`$) and $`V_{B,d}`$ ($`d\le6`$) by both methods, and reproduce $`V_{A,3}=\tfrac{632969}{4784000}`$ and $`V_{B,3}=\tfrac{122611574611889}{906557702400000}`$ of Appendix B. This is an exact check of Lemma 6.1, at these depths and for the volumes only (a risk named by the final referee). The fibre functions of that profile were not compared cell by cell, and the spline certificate programs of Section 7 were not run against these values.
5. *An independently written, coarser enclosure.* A program written separately by another member of the campaign (an internal program, listed in Section 10.12; cell limits rounded to the grid; x-mesh $`10^{-5}`$, context mesh $`5\cdot10^{-4}`$) gives $`[0.5595856249,\ 0.5596859131]`$ for the profile (10.2), (10.3). It has not been reviewed and is not used. Its lower end alone exceeds $`\lambda_1^+`$.
6. *Monte Carlo.* Two membership programs written from rules (L), (U), (G), the proposal's ($`2\cdot10^6`$ points per depth) and a separately written one ($`2\cdot10^8`$ points per depth), agree with the exact volumes of item 1 within about one standard error at $`d=3,\dots,7`$, respectively $`d=3,\dots,8`$. This resolves about $`10^{-4}`$ relatively, the size of the gain per coordinate, so it says nothing about the rate.
7. *Exclusion and energy* (the second review, `REVIEW-AB.md` Section 12, in exact rational arithmetic; and `SCEPTIC.md` Section 4). Theorem 10.5 on adversarially built pairs: 799,822 pairs for the profile at $`d=4,\dots,10`$ and $`12`$, no tail sum in the midpoint's angular set, and 52,696 of them in the continuation branch at every level down to $`G_2`$. Corollary 10.6 on full rows: 1,418,266 rows of $`R_d`$ and of the inner family, $`d=4,\dots,8`$, walked down the recursion of the proof: no upward carry at a node with ordinary contexts, and no non-ordinary rectified lift. Inequality (10.8): the trims and energies of the proof were implemented with explicit constants (for $`R_d`$: multipliers $`M_5=4`$ and $`M_9=16`$, trim loss at most $`5.94\rho`$ at $`d=5`$, range of order $`\rho^{-2(d-1)}`$) and tested on 187,840 rows inside the trims, $`d=4,\dots,7`$, $`\rho=\tfrac1{100}`$ and $`\tfrac1{1000}`$: no failure; the Monte Carlo trim loss is linear in $`\rho`$ and far inside the bound. The negative controls of Remark 10.7(c) fail these tests (for a non-convex gate, (10.8) fails exactly on the rows with an upward carry), so the tests have power. The first reader's searches (252,000 adversarial pairs at $`d=5,6,7,9`$, and exhaustive midpoint-core tests on 132 cosets, for this profile and two others) found nothing either.
8. *Depth three by hand.* $`V_3=\tfrac{5689}{48400}+\tfrac{361}{24200}=\tfrac{6411}{48400}`$ (the lower and the upper part; computed by hand by the judge and by the first reader, and exactly by `check_numbers_m2.py`).
9. *A floating-point value of the proposal.* `REPORT.md` 5.1 prints $`|S_4[0.10]|=0.074904`$, against the exact $`0.0749021\ldots`$ of item 1 ($`1.9\cdot10^{-6}`$ off). A context offset of about $`9\cdot10^{-4}`$ in that floating-point program would explain it; this was not traced. The value is not used anywhere.

### 10.11 Context, credit and priority

*Within the campaign.* The memory-2 context tower, Theorem A, Corollary A′, Lemmas N0 to N3, Theorem B, the operator (10.10) to (10.14) and the rational profile (10.2), (10.3) are due to the campaign's proposal; the two-sided step certificate and the certified rates to its first reader; the written proof of Lemma 10.16 and the exact volumes to the volume check; a second reading of the proofs, with explicit energies and exact tests, to the second review. All of them are members of Vynet's team, working in Prime's lane; Sarkis Avetisyan directed the work and takes responsibility for it. An earlier internal screen of the campaign tried a memory-2 clip (an offset linear in the parent's coordinate, no gate, meshes 32 and 40, values $`0.55941`$ and $`0.5595408`$, no written exclusion or energy argument; recorded in `REPORT.md` Section 9). The gain of this section comes from the context-dependent gate, which that screen did not have. The screen is internal and is not part of the public record.

*The public record.* A bounded check was made from 02:55 to 03:09:41 UTC on 29 November 2026 (6:55 to 7:09 PM Pacific on 28 November); it is recorded in `PRIORITY-RECHECK.md`, with receipts `RECEIPTS.json` (SHA-256 `5f42e924337f63123d684147a42a30734096f9968256dfe79a2bb67faa457ca0`). It repeats the method of the check behind Section 9.2 on the same sources, looks at what changed since that check (commits after 23:20 UTC), and adds a public upstream repository shared by several of these accounts and the branch names of its 100 newest forks.

* The best public constant located is unchanged: $`2.175514026888\ldots`$ (rounded down), from Deldor14's three-dimensional growing clip [P2]. Nothing located matches or beats $`C_{\rm m}`$, or $`C_0`$. Exactly, $`17063783\cdot10^{27}<559610553^3\cdot100663296`$, and the effective planar base of [P8] satisfies $`\tfrac{6082231}{2\cdot10^7}<\lambda_{\rm m}^2`$. The best constant with a paper behind it is still $`2\sqrt{\ln(24/7)}=2.220039352167\ldots`$ ([4], still in its first version).
* *Memory or context dependence.* No public text located contains a block in which the clip, the gate or the lift window of a coordinate depends on the coordinate two levels up, or on any history beyond the immediate outer coordinate; none contains a recursion over all dimensions. (Scanned: the documents changed since the previous check, and 572 current research documents of six accounts; all 81 lines that matched memory-type terms were read in context.) Three related public items must be named in any publication:
  * *memory one in three dimensions:* Deldor14's growing clip [P2], whose clip and half-circle window of the upper section depend on the outer height; it is credited in Section 9.2;
  * *a context-dependent coupling of another kind:* CubeJerry's coupled angular fibres and adaptive pairing [P8] (constant $`2.182073054774\ldots`$), a joint selection of two angular coordinates inside a fixed finite block, with a pairing that is constant on each vector of fine height-cell labels; it is neither a recursive lift nor memory along a chain of lifts;
  * *an announced direction:* CubeJerry's follow-up note [P12] (commit date 23:53:49 UTC on 28 November 2026) states in public: "Higher-order angular coupling and recursive adaptive pairing are possible routes to further lower-bound improvements." It has no construction behind it, but it is the nearest public statement of a related direction that was located. Its time is cited here, and this section does not claim that nobody had suggested recursive coupling.
* *What the check does not cover:* public notes outside the repositories searched (not consulted); forks beyond the named accounts, and the contents of the 100 newest forks, of which only branch names were read; branches whose names do not mention 142 or a related word, except for five accounts whose every branch tip was dated; anything after 03:09:41 UTC; claims written only as formulas, in other languages, or only inside program or Lean files; unpublished work; and the correctness of any outside claim. Commit dates are set by the authors' machines.
* *Since this check.* A later check on 29 November 2026 (Section 9.4) found Deldor14's branch, first committed on 29 November 2026 (its texts dated 28 November), with a memory-type idea of their own and the stronger constant $`2.0858553\ldots`$, which also improves on Theorem 10.1.

**Priority has not been established.** We do not know whether a bound of this strength, or a stronger one, has been published by others before or since. The later check of 29 November 2026 is described in Section 9.4.

[P12] CubeJerry, repository of [P1], commit `d307f41a88098d5bd761adcf61f19be754cb7aff` (2026-11-28T23:53:49Z), `research/erdos142-theta-20261129/FOLLOWUP-136918.md` (blob `f9b8e82a9e3e2c28b2da1a15dcd3ee44ea9a3af9`).

### 10.12 Sources, programs and hashes

**Sources** (internal; listed by SHA-256 for the record, not included in this repository), each read in full for this section:

| file | bytes | SHA-256 | content |
|---|---|---|---|
| `MANUSCRIPT.md` (version 2.2) | 149354 | `53c9fc05f3c219351636d3f3ccd66628349d677f03bb352e0ad4d9ca2d8ad9c5` | this manuscript before this section; Theorem 5.1 and Corollary 5.2 are cited from it (before the 8:37 PM status-sentence change: 149268 bytes, `f825e90d…`) |
| `REPORT.md` | 54846 | `ec4d64d0c0ccf39fcbd440c90470ae24a54ade79628bf899b8563da9eafc2ef2` | the proposal: definitions (3.1), Theorem A and Corollary A′ (3.2), Lemmas N0 to N3 (3.3), Theorem B (3.4), the operator (3.5), the profile (4.1) |
| `SCEPTIC.md` | 22483 | `bd6759a4a70fc9136d57b2a65591a4e34e7b05a094659c04289b0f2f701e6a31` | the first reader: proof check, the certificate and its calibration, searches, errata |
| `VERDICT.md` | 30319 | `0ae9a8af2ce8a615fa34789c61a34f3d0c4a3f07c0f6a7f545a04770e94ce340` | the campaign's judge: ruling, reading of the certificate program, replay, open items |
| `REVIEW-AB.md` | 43913 | `e64c5f1a0953083ac89eacd1d9f0f86648e28dd0aa018bde465e3a8c23f5b0d9` | the second written review: pass with fixes, explicit energies, exact tests |
| `VOLUME-CHECK.md` | 30506 | `1a91135814c250307408fc6a5b1613a62ab2344602f108f9b4d497b0c49d1b49` | the proof of Lemma V, exact volumes, the certificate against the volumes, $`c_0`$ |
| `PRIORITY-RECHECK.md` | 17714 | `ee2bb5c8d195a143de8e9d0e51f7e667f3202e2d0f4d05b8ac127fbf99f8061b` | the public record, 02:55 to 03:09:41 UTC on 29 November 2026 |
| `RECEIPTS.json` | 408896 | `5f42e924337f63123d684147a42a30734096f9968256dfe79a2bb67faa457ca0` | its receipts |

**Programs and logs of the certificate:** Section 10.8.4.

**Programs and outputs of the checks of Section 10.10** (not used in any proof; internal, listed by SHA-256 for the record, not included in this repository):

| file | bytes | SHA-256 | author, use |
|---|---|---|---|
| `direct_cells.py` | 10607 | `1dc59cff01e750435275c684909fef42e9fa1c76c172721add0e86e3caad7ced` | volume check: Method A |
| `recursion_exact.py` | 9609 | `df009d1e80f3b0901416c38e0b66a9b64f449ffa6a8a8bb0e2878c6c82e7a05c` | volume check: Method B |
| `exact2d.py` | 9358 | `870ff4a2d6601404c75e2b9efc4c72d815fb7a102f9fe40a338d7a715986a0c7` | volume check: shared exact primitives |
| `compare_AB.py` | 4251 | `755f985b14f42266851468a36ade96cf8380e6ec5f19765fb6486089044bd5ea` | volume check: A against B |
| `compare_AB_8_6.out` | 12407 | `ef8155deba5b68e22dc33fd8110d6f3e620b413f783134e35d4da550ee3b3753` | its output to depth 8 |
| `exact_volumes_d8.txt` | 11940 | `51353eebc77a2a8203d1d2b076c1471ab1a0c443d3a3e1d977ae076c931cdde6` | the exact rationals |
| `cert_depths.py` | 8735 | `ce30dea9c2a7c8de38f15cee19e51667b2370500dd930c0d369acc8cc23e13f5` | volume check: certificate iteration against exact values |
| `cert_depths_24000_2400.out` | 4040 | `dd4ff8f85fd288b7bc4f5170d44be7120338e4b0286436a403781c89250dc3a0` | its output on the decisive grid |
| `cert_allcells.py` | 5327 | `bd4f27f18bc9bb25aa40b489de97e9da196edf91ae5ac05ba8ba7230adfd890c` | volume check: every cell of a moderate grid |
| `cert_allcells_600_60.out` | 599 | `4d39111d6a2667a329190676643e41194b34a5a5594d521a68aaa1412ef4cdbb` | its output |
| `pcheck_mine.py` | 4209 | `b4874ecefa462f2da5360aaea37054d3eeecfbc5d0f8a05850e3c81ab9bbbd6e` | volume check: cell operators against its exact operator |
| `pcheck_mine_60_6.out` | 262 | `3e28470a9481dd9d0363a89407f3c538cc0a8a3ce2c69f2c061aeca8f01873c7` | its output |
| `compare_two.py` | 2674 | `763d007a792c6cb687faf2641008eacb2d569b87f1b2d12c85e0f40f11a4893d` | volume check: the profile (2.1), (2.2) |
| `compare_two_8_6.out` | 2670 | `2b42d7797c1b7971964b120ad4bb30d3288e29239706d2f2251b484184c6aca7` | its output |
| `pcheck.py` | 3937 | `ea072c66ed8661e214acde1def2c1593454727454ae96e452e4095fe99616535` | author of the certificate: pointwise test |
| `stepcert_big.py` | 4424 | `c94b5ea383bee94f3c73950ece5bea461b866260b518a6cec2d9d576fe2e1320` | another member: the coarser enclosure of item 5 |
| `cert_m2_25000_1000.log` | 3147 | `14e8bdce8bbea0d8d65a0d7d73df6c50345a5e552fed73891706efa157aac736` | its log |
| `ctower.py` | 12639 | `df5ec573d3a5b85a2fd63fa9d619869abfb7cc7f43b23432638c557779090714` | second review: exact membership |
| `check_profile.py` | 4013 | `4005189d8b74797844e435ff6f6dea9542f73d1638f313b07d122adfd1255402` | second review: (Q1) to (Q5) |
| `test_thmA.py` | 8157 | `3af5f9f66169eed277690c6d7eaf1f3ab95b890231b59e65d49b577dd8ffef5b` | second review: Theorem A, with controls |
| `test_rows.py` | 8222 | `4652a70fa99db77d9692e3234058f3d33319ad6ac22a2839261da8a9efffdc8a` | second review: Corollary A′ on rows |
| `energy.py` | 9707 | `256993893f193bf24879b46f8b9919bb3bc83425ad89b75d1f2633719096cda0` | second review: the trims and energies of the proof |
| `test_energy.py` | 7118 | `6e8e3bd8e29cb437bba4e39b41e98d14e6bdfba0f48a6ce146ff4f5ec067b1c0` | second review: inequality (10.8) |

**Written for this section.** In this repository `check_numbers_m2.py` is in `verify/memory2`, with the three certificate programs of Section 10.8.4; the other files below are internal and listed for the record:

| file | bytes | SHA-256 | what it is |
|---|---|---|---|
| `check_numbers_m2.py` | 7958 | `329cb69e8c301bd667b674a8272b2e607d42e34488920ac0f8c314d32341354d` | recomputes exactly every number of this section outside the certificate: (Q1) to (Q5), $`V_3`$, the grid constants, $`c_0`$ from the three integers, the error bounds of the screen, all constants $`C`$ and comparisons (rational arithmetic; 80-digit decimals for logarithms and square roots) |
| `check_numbers_m2.out.txt` | 1362 | `b39ddc2d03258e28102ca13ff258a2e0d6477a29c2fbf78af0f03f74b2025833` | its output, ending with `ALL CHECKS PASSED` |
| `replay/run_replay.sh` | 877 | `3861af86dd509fb56c30bf54b473927bd52dd3078456687106776bf8e4cf8b27` | the replays of Section 10.8.4 (three unchanged programs, one at a time) |
| `replay/lean_m2_24000_2400.log`, `replay/c0_24000_2400.log`, `replay/two_200000_1.log` | 1710, 3054, 2115 | see Section 10.8.4 | their outputs |

`check_numbers_m2.py` uses only the standard library and writes nothing; it is run as `python3 -I -B check_numbers_m2.py` (CPython 3.14.10, well under a second), and it refuses to run under `-O`. The docstrings of the programs in `verify/memory2` also name `stepcert.py`, a separate enclosure program, and `SECTION-MEMORY2.md`, the source of this section; both are internal.

### 10.13 The paragraphs marked [supplied], and what a sceptical reader would still question

**Paragraphs marked [supplied].**

1. Section 10.0, the comparison paragraph: exact comparisons and differences of the constants, and the comparison with the limit points of Remark 8.4.
2. Remark 10.3(a): the cap of `REPORT.md` changes no set. This justifies writing the profile in Section 10.1 with affine cut-offs in the notation of Section 2 (cut-off $`\tfrac12+f`$, lift offset $`h=2f`$), and it shows that the certificate program, which uses the capped form, computes the operator of Section 10.7.
3. Lemma 10.4 and its proof: all sets are open, hence Borel (a point of the second review).
4. The three remarks after Definition 10.8: Borel sets and functions and every $`\rho\in(0,\tfrac12]`$ (points of the second review), the independence of $`\Omega`$, and null sets.
5. The range bound in the proof of Lemma 10.10, for every $`\rho\in(0,\tfrac12]`$ and unequal exponents.
6. Lemma 10.19 as a lemma with a proof (the sources describe the lower cell operator and call it a minorant "by construction").
7. The paragraph of the proof of Proposition 10.21 on the floating-point screen: the error bound that makes the decision rigorous.
8. Remark 10.23: the argument that the upper iteration bounds the true volumes, and the comparison with the profile of Sections 2 to 8.
9. Remark 10.24: Corollary 2 for this profile (not claimed).
10. The list "What a sceptical reader would still question" below.

**What a sceptical reader would still question.** **[supplied]**

1. *Who has read it.* Every reader is a member of the campaign. The proofs have their author and two readers, the volume recursion one written proof besides the proposal's statement, the certificate program two careful readings, and this section one (its final referee). No outside reader has read it yet; we would welcome one.
2. *The volume recursion.* Lemma 10.16 is short and parallels Lemma 6.1, and it is tested exactly up to depth 8 (Section 10.10, item 1); but its written proof has one reader. A transcription error between the definition and the certificate program would most likely show at small depth, where the exact checks are; the proof covers all depths.
3. *The certificate is one program.* It was run four times (by its author and in three replays) with identical vector hashes, but replays test determinism, not correctness. Its correctness rests on two readings of a few hundred lines of numpy code and on pointwise tests (Section 10.10, items 2 and 3). The only independent implementation works at a coarser accuracy and has not been reviewed (item 5). A sceptic may ask for a second, independently written certificate at the decisive accuracy, or for a run that decides every one of the $`172{,}872{,}001`$ inequalities in exact integer arithmetic without the floating-point screen. The section's final referee has since supplied such a run: its own implementation decides all $`172{,}872{,}001`$ inequalities in exact integer arithmetic with $`0`$ failures (Section 10.8.4); its author had read the first program.
4. *Machine arithmetic.* The integer ranges are guarded by `assert` statements, which are inactive under `-O`; numpy's 64-bit integer arithmetic does not report overflow by itself; and the screen relies on IEEE double rounding. The error analysis of the screen is elementary, but it is written down only here.
5. *A thin margin, resting on one computation.* The certified rate exceeds $`\lambda_0`$ by $`1.1\cdot10^{-4}`$ and lies $`5.0\cdot10^{-5}`$ below the certified upper rate of the same profile. The lower bound depends on the cell operator losing only about $`2.5\cdot10^{-5}`$ in the rate (the first reader's fitted loss law, borne out by the calibration of item 4 and the enclosures of item 2). Nothing in the proof depends on the size of that loss, but every digit of $`\lambda_{\rm m}`$ rests on one computation.
6. *From Theorem B to Theorem 5.1.* The constants of Theorem 10.13 (in particular $`c_d`$ and the trim constants) are wasteful, which is harmless because they do not depend on $`\rho`$. The only finite test of inequality (10.8) is that of the second review, for $`d\le7`$; the proof covers all $`d`$. The threshold $`N_0(d)`$ is astronomically large and is not computed.
7. *What is new.* Theorem A is a natural extension of Lemma 3.1 to contexts; for this profile the clip is affine, so of the joint hypotheses only the convexity of the gate across its kink is really exercised. The rest of the argument follows the pattern of Sections 2 to 8, and the gain over the two-type tower comes from a context-dependent gate. Whether anything equivalent exists in the literature, or in public notes that the bounded check did not cover, is not known; a public note has named "recursive adaptive pairing" as a route (Section 10.11).
8. *What the number means.* The improvement is $`3.67\cdot10^{-4}`$ in the constant, in its fourth decimal. The proposal's numerical exploration suggests that this family of blocks gains little more (it extrapolates to about $`0.55967`$), but that is an extrapolation. Nothing proved bounds context towers below the general limit of the block method.

---

## Appendix A. Files, hashes and replays

### A.1 The frozen packet (internal; listed by SHA-256 for the record, not included in this repository)

The sources were copied byte for byte into a read-only packet on 28 November 2026, and this manuscript was written from those copies. Each file is identified below by its base name, its size in bytes and its SHA-256. Directory names of the packet are not reproduced in this manuscript; the packet's manifest gives the path of every file. The packet-level records are:

| file | SHA-256 |
|---|---|
| `MANIFEST.json` (list of all frozen files with paths, sizes, hashes) | `fc767b0172c5ca4688eeb636b1b4dc4630438e7b5ebc60b960733bb0ed341ab3` |
| `REPLAY.json` (replays made when the packet was frozen) | `1a1e55862d17e27afc483241e2a2667bacf8aa018b4b86bd83fffa2ccaea8732` |
| `PINCHECK.json` (comparison of recorded hashes with the frozen bytes) | `917254c98f5d4405fcb3667efd78d8154a7ec2fc4ee45b2aa77ca889acc25737` |

### A.2 The certificate files (the witnesses, the stored verifiers and their helper module are included in this repository under `verify/`; the other files are internal)

| file | bytes | SHA-256 | role |
|---|---|---|---|
| `tower-absorbing-spline.json` | 108301 | `bfbee8f23e0bc1da472b130df9db330c8e75ea2e71b03cb532ee18e5220f7ac6` | witness $`\Psi^{(0)}`$ (Proposition 7.3) |
| `tower_absorbing_spline.py` | 5274 | `759ccef4918a3eaa711a9fd9e7df2a9557cb68eb0184441c8d3e5487aa1d0507` | stored verifier for $`\lambda_0`$ |
| `tower_linear_profile.py` | 4511 | `dc2c159ea1109ff8359556b00a850b66c09938de8386c495e3d5cdbaff0ccf1d` | helper module (partition, rows, primitive) imported by both stored verifiers |
| `tower-absorbing-exact.json` | 294 | `167b3b8d86e6cf138e46c45595ee5e4f48f30a6f19c61a5a4e07c0e6b24555f0` | stored output of the verifier for $`\lambda_0`$ |
| `check_absorbing_interval.py` | 3369 | `62147c94acfa985b7e38461fd5cc9bd4eb3f4b1ed16f357b19cfe5a9cb2a8991` | second program for $`\lambda_0`$, by the same author |
| `tower-absorbing-interval.json` | 368 | `ee27bcbb13f0b42e43baed66894c216b7c771da37d2e8543ffcf15b492534dfd` | its stored output |
| `absorbing-profile-bracket-vector.json` | 54432 | `e049b9261d4fae7d7a625b631e4def0c5a5d583036b010fb034330ab62bb4879` | witness $`\Psi^{(1)}`$ (Proposition 7.4) |
| `bound_absorbing_profile.py` | 3877 | `d88c1d791c38e03d4e4b5e7471bd868ddc6ace39bed24635a206d13086f987ba` | stored verifier for $`\lambda_1`$ (two-sided) |
| `absorbing-profile-bracket.json` | 334 | `526d92013137315daef44fac0eb8de7fc11f11228ea49aa91fd6d96cc5a6b400` | stored output of the verifier for $`\lambda_1`$ |

**Layout needed by the stored verifiers.** `tower_absorbing_spline.py` loads `tower_linear_profile.py` from the sibling directory named `constructions` of the directory in which it lies. `bound_absorbing_profile.py` loads `tower_absorbing_spline.py` from its own directory. `check_absorbing_interval.py` reads `tower-absorbing-spline.json` from its own directory. The packet stores the files in this layout.

### A.3 Replay commands and results

All three stored programs use only the standard library of Python 3. The commands below were run from the directory of the packet that contains the verifiers and the witnesses (in this repository: `verify/stored`, with the helper module in `verify/constructions`), on 28 November 2026 with CPython 3.14.10 on an arm64 machine. The first two were run again from this repository's copy on 29 November 2026, with byte-identical output; the third uses files that are internal. No flag that writes a file was passed (the stored verifiers accept an optional `--out` flag; it was not used), and no file was created. The option `-B` prevents the interpreter from writing byte-code files; `-I` isolates it from the environment and from the user's site directory. The second command cannot use `-I`, because it needs the directory of the script on the module path, and uses `-E -s` instead. Never run any of these programs with `-O`: they check every inequality with an `assert` statement, and `-O` (or the environment variable `PYTHONOPTIMIZE`, which `-I` and `-E` ignore) removes those checks while the programs still print a normal-looking result (Section 7.7).

```sh
python3 -I -B tower_absorbing_spline.py --file tower-absorbing-spline.json
python3 -B -E -s bound_absorbing_profile.py --file absorbing-profile-bracket-vector.json
python3 -I -B check_absorbing_interval.py
```

**Result of the first command** (about 3 seconds of processor time). The program ended without an assertion failure and printed

```
{"mesh": 4800, "quadratic_segments": [[4491, 2630], [4818, 3017]], "scalar_inequalities": 2,
 "lambda_lower": "1119/2000", "leading_coefficient_upper": 2.1553872064761954,
 "smallest_bernstein_coefficient": "316368572392211/1068000"}
```

(reformatted here onto three lines). The SHA-256 of its standard output is `167b3b8d86e6cf138e46c45595ee5e4f48f30a6f19c61a5a4e07c0e6b24555f0`, equal to that of the stored output `tower-absorbing-exact.json`. The field `leading_coefficient_upper` is a floating-point print and is not used in this manuscript.

**Result of the second command** (about 2 seconds). The program printed

```
{"mesh": 2400, "knots": [1206, 606], "segments": [2255, 1323, 2419, 1517], "scalar_rows": 2,
 "lambda_lower": "2797562789/5000000000", "lambda_upper": "2797575403/5000000000",
 "lambda_interval": [0.5595125578, 0.5595150806], "integer_coefficient_upper": 2.155345553361285}
```

(reformatted). The SHA-256 of its standard output is `526d92013137315daef44fac0eb8de7fc11f11228ea49aa91fd6d96cc5a6b400`, equal to that of the stored output `absorbing-profile-bracket.json`. The last two fields are floating-point prints and are not used.

**Result of the third command** (about 3 seconds). The program ended without an assertion failure and reported $`57120+97110`$ accepted subintervals for type $`A`$ (lower, upper band) and $`71417+118031`$ for type $`B`$, with bisection depth at most 8, and two scalar inequalities. The SHA-256 of its standard output is `ee27bcbb13f0b42e43baed66894c216b7c771da37d2e8543ffcf15b492534dfd`, equal to that of the stored output `tower-absorbing-interval.json`.

The same three replays, with the same output hashes, are recorded in `REPLAY.json` of the packet under the identifiers `E1-author-spline-certificate`, `E'1-author-two-sided-spline-certificate` and `E2-same-author-interval-check`.

### A.4 Programs written with this manuscript

Of these, `check_certificates.py` is included in this repository under `verify/manuscript-checks`; the others are internal. They use only the standard library and write nothing.

| file | bytes | SHA-256 | what it does |
|---|---|---|---|
| `check_certificates.py` | 11557 | `68f8c6dc794ca05083fecf2c39724c15f9e523691ea2b56d67b4610114ace04e` | the separately written checker of Propositions 7.3 and 7.4 (exact rational arithmetic) |
| `check_certificates.out.json` | 1670 | `aafe9a91121a070f3c3c5bfd305e1a1424285797462f5af188c6e770a77cceb3` | its output |
| `check_numbers.py` | 7533 | `bc46893dd1337539ceeaca037813e0f3e174c92a61ec62e02977dfe917c1f1a6` | recomputes exactly every numerical fact stated in Sections 0, 2, 4, 6, 7, 8 outside the certificates (including Table 6.1 against (6.3) to (6.5) at 451 rational points) |
| `check_numbers.out.txt` | 663 | `23d51605bb65db46b394446acd9bf8c3d0071146019206f329581b612e6a7cee` | its output |
| `sanity_numeric.py` | 10947 | `5621205e8e69d12cd50c18c3618fea08090a924a2d5578000c59399844e8cb4c` | the numerical checks of Appendix B (not proofs) |
| `sanity_numeric.out.txt` | 3065 | `ee944f34c9eb709474d994ae27dbcf5cb8e9de750fcf3b2a71fd1cf24a2f5085` | its output |

```sh
python3 -I -B check_certificates.py <path of tower-absorbing-spline.json> <path of absorbing-profile-bracket-vector.json>
python3 -I -B check_numbers.py
python3 -I -B sanity_numeric.py
```

`check_certificates.py` first compares the SHA-256 of the two witness files with the values of A.2. Its result (about 6 seconds of processor time): for $`\lambda_0`$, $`14{,}925`$ pieces ($`4491`$, $`2630`$, $`4818`$, $`2986`$), no piece on which a row fails the quarter-point identity, no negative middle coefficient, smallest comparison number $`\tfrac{459057877794459901227749}{820459007064394740000000}`$ ($`=0.55951348\ldots`$, rounded down, which is at least $`\lambda_0`$, and is the number $`\lambda_0^*`$ of Proposition 7.5); for $`\lambda_1`$, $`7{,}499`$ pieces ($`2255`$, $`1323`$, $`2419`$, $`1502`$), no failure of the quarter-point identity, and the numbers $`\Lambda^-,\Lambda^+`$ quoted in the proof of Proposition 7.4.

### A.5 Source notes and reviews consulted (internal; listed by SHA-256 for the record, not included in this repository)

| file | bytes | SHA-256 | content |
|---|---|---|---|
| `absorbing-two-gate.md` | 3753 | `81422e770cd10081247070202e2af84ad033989b46b21ccd8168234b7fbd8cbd` | source note for this profile: parameters, sketch of the geometry and of positivity, the certificate at $`\lambda_0`$ |
| `absorbing-profile-bracket.md` | 2617 | `ec5229855dee6a77d7812e9551ac5ff0f02986ccc9068953106bee098721ae8b` | source note for the two-sided certificate |
| `signed-lift-tower.md` | 9910 | `b7c5a9c5cc32fb2d607d257fb937fed3a366c8a12606d54a91d604e90c331e95` | the single-type tower: angular exclusion, sketch of the energy induction and of the transfer, the operator |
| `two-sided-tower.md` | 5049 | `ca26eae63b4f8c49e32c5bfabacf0fe046df933ae6d8fc03cb5a005229dea71a` | the convex lower gate, for one type |
| `multitype-tower.md` | 4724 | `df878bd757f3de4bb82d3f32c06797348af778245ddd6cdcd4a81008c8dc5c59` | two types, without gate |
| `signed-lift-algorithm.md` | 6498 | `eafe7b0cca912185b720a2257d82347382cbe5a30769f4f0f046fd7f24d5b9e7` | contains the paragraph on odd cyclic groups behind Corollary 2 (its other claims are not used) |
| `multitype-endpoint.md` | 3587 | `e50feeafe3aad12f03d30afbbc7cd4ee23d68741e7f00886195e8a253d68e748` | a second reading of the two-type geometry (its growing-dimension claims are not used) |
| `curved-tower-endpoint.md` | 8867 | `a9be05ea290c53dae7ff94893f2b9452cc8245050d28c2a8ca4f2fcc15bada13` | gates in general (its growing-dimension claims are not used) |
| `original-review.md` | 10694 | `95ee175e900a6eeb0bcb4a7fe84442940bf6682f097f86869b53fae0028fd680` | review of the single-type tower; source of the Fubini recursion for the trim |
| `REVIEW.md` | 12299 | `3e04681b5e7e0598234e899642328afe8687f4ab9bc36d68a57467255c22a6c8` | review of the single-type gated tower; source of the seam estimate for the gate |
| `TOWER-COMPARISON.md` | 14226 | `e4264188a97db75c5705657da01bc896ec654f790d6d973cb54ce41672404fc8` | comparison with public work (Section 9.2) |
| `OUTCOME.json` | 2212 | `9e050d4f63c548d4cd9f4aa82b098b46231650157562b9aee2ed0330a2d08b13` | summary record of that comparison |
| `HANDOFF.md` | 5761 | `2c75da8ba8dec372e54d16dbc79beba9c5c06f335d44bd06ab64face5929b9b4` | status table of the campaign at the handoff |
| `tower-lower-bound.md` | 82142 | `ec5a9cc1afd891ce8090439ca310e5020aa4fe34a4904715aa648ef784f74f4b` | a reader's map of all tower files (not part of the packet; used as a guide, not as a source of proof) |

At the time of writing, the files of A.2 and the first five files of A.5 in the live working directories of the campaign had the same SHA-256 as their frozen copies.

### A.6 Programs written for version 2, and the replays of version 2

They are internal. They use only the standard library and write nothing; their stored outputs were made by redirecting the standard output.

| file | bytes | SHA-256 | what it does |
|---|---|---|---|
| `repair_numbers.py` | 14855 | `31bdc0e9778d672413158edb99a7f27886d08efb965b1e1968f6ced2b053b7c1` | checks exactly every number that version 2 adds or changes: Proposition 7.5 and Remarks 8.2 and 8.4 (decimals in 80-digit arithmetic), Remark 0.2 (all thresholds and comparisons, including the bound $`0.7403\,q`$ of part (d)), the threshold of Section 0.2, the rate of Hunter's constant in Section 9.1, the constants and comparisons of the table of Section 9.2, the exact volumes $`V_{i,3}`$, the exact minima of the four fibre functions $`b_{i,4}`$ (Appendix B, item 1; by an implementation of (6.2) to (6.5) written for this purpose), the relative distances of Appendix B, item 2, and the volume bounds of Section 9.2 |
| `repair_numbers.out.txt` | 3364 | `e253519f5cb6ea47b311e189f036052bafade9f6840130d8c82c301d0334fc64` | its output, ending with `ALL CHECKS PASSED` |
| `ratio_fine.py` | 3506 | `194724e96d3a094f4c829b6a1296660f1bfdc61e7de788063b2bbc8f5555e1c1` | the floating-point growth ratios of Appendix B, item 5, on four meshes (not bounds) |
| `ratio_fine.out.txt` | 1833 | `e6d08532c78cf58f2273349024ff2087c2e426703411b4eb963eeaf60fd1caba` | its output |

```sh
python3 -I -B repair_numbers.py ../manuscript-checks/check_certificates.out.json
python3 -I -B ratio_fine.py
```

Replays made for version 2 on 28 November 2026 between 5:20 and 5:22 PM Pacific with CPython 3.14.10, by the commands of A.3 and A.4 (the standard outputs are also stored in `repair-checks`, as `replay1.out` to `replay5.out`):

| program | processor time | SHA-256 of the standard output | equal to the stored output |
|---|---|---|---|
| `tower_absorbing_spline.py` | 2.1 s | `167b3b8d86e6cf138e46c45595ee5e4f48f30a6f19c61a5a4e07c0e6b24555f0` | yes (`tower-absorbing-exact.json`) |
| `bound_absorbing_profile.py` | 1.0 s | `526d92013137315daef44fac0eb8de7fc11f11228ea49aa91fd6d96cc5a6b400` | yes (`absorbing-profile-bracket.json`) |
| `check_absorbing_interval.py` | 1.8 s | `ee27bcbb13f0b42e43baed66894c216b7c771da37d2e8543ffcf15b492534dfd` | yes (`tower-absorbing-interval.json`) |
| `check_certificates.py` | 3.7 s | `aafe9a91121a070f3c3c5bfd305e1a1424285797462f5af188c6e770a77cceb3` | yes (`check_certificates.out.json`) |
| `check_numbers.py` | 0.04 s | `23d51605bb65db46b394446acd9bf8c3d0071146019206f329581b612e6a7cee` | yes (`check_numbers.out.txt`) |

All five ended without an assertion failure. `sanity_numeric.py` (Appendix B) was not run again; version 2 supplements its items 1, 2 and 5 instead.

### A.7 The verification reports on version 1 (internal; listed by SHA-256 for the record, not included in this repository)

| file | bytes | SHA-256 | lens and verdict |
|---|---|---|---|
| `verify-analysis.md` | 38516 | `fc46e01111b33412b04c814f9c1e8dc7f0e73f8b435ea5d274afa1abc5f6f94e` | analysis, Sections 4, 5, 8: pass with fixes |
| `verify-geometry.md` | 38000 | `fc25503161f1de736a25e6b6284a60bfa953a265d71f01c32c09cf4106bef7ca` | geometry and operator, Sections 2, 3, 6: pass |
| `verify-certificate.md` | 41737 | `1c75907bab8e1fd404ec50c7292da042a77cf0e6363bbfe725555ab373a8c83a` | certificates, Section 7: pass |
| `verify-priority.md` | 12963 | `dbc7fc1d83ac708d684c986fa8739f3fe0ea82a3a43976637883ea00443e9d47` | priority and attribution, Section 9: pass with fixes |
| `PRIORITY.md` | 25525 | `2e82d65b3d1bca774a025d6826736716727a228f02171d508f616b6628541ac6` | the priority check: public constants, credit table, coverage and its limits |
| `RECEIPTS.json` | 115393 | `1d88209363ce9747c23bc35473fd6cdb55a474da148a8f0cc71cacaff41e1145` | receipts of that check (commit and blob identifiers, times, sizes) |

The disposition of every finding of these reports is recorded, one line per finding, in an internal change log (not included in this repository).

### A.8 Programs of the independent referee (in this repository: `verify/independent`)

Written by the independent referee from the text of this manuscript; the certificate verifier and `direct_volumes.py` were written before their author read the corresponding programs of the packet. Exact rational arithmetic (apart from the random-point test of the unfolding in `direct_volumes.py`, the Monte Carlo test and the random search of `check_lowdim.py`, and the illustration in `check_constants.py`, which use floating point and are evidence only), Python 3 standard library only, no files written. Every check is an explicit test, not an `assert`, so `-O` does not disable it, and each program ends with a RESULT line and exits with status 1 if a check fails. None of these programs is used in any proof; the randomized tests are evidence only.

| file | bytes | SHA-256 | what it checks |
|---|---|---|---|
| `verify_lambda0.py` | 16206 | `58635411d1f9a221657edf3f9cda503ec16655f15e4bb49cf33caeaef8147e75` | Proposition 7.3, $`\mathcal T\Psi^{(0)}\ge\lambda_0\Psi^{(0)}`$ on every piece, from the stored witness, with its own implementation of the operator (6.2) to (6.5) (not through Table 6.1), of Definitions 7.1 and 7.2 and of the test of Lemma 7.2 |
| `direct_volumes.py` | 22710 | `c1dd4a037d176b98b4d6b581f3288d99ad7e2f33293fbe88c6dcc474c6b9dc88` | the volumes $`\lvert S^i_d\rvert`$ computed from Definition 2.1 alone, by unfolding it into convex polytopes and integrating them exactly in two ways (iterated integration for $`d\le5`$, and Lasserre's facet formula for $`d\le4`$ with the arguments below; `direct_volumes.py 5 5 50000` applies it at $`d=5`$ too), against the operator's $`V_{i,d}`$, for both types |
| `direct_fibres.py` | 5693 | `1e752ee4b1dbbbd9cb3b806362d6a6c8f6d4550a46389f9906e76a017bd61ef8` | the fibre functions $`b_{i,d}(x)`$ computed directly from the same polytopes, against the operator (Lemma 6.1), at points in every region of Table 6.1 and beside each breakpoint, $`d\le5`$ |
| `operator_mutations.py` | 6609 | `422a9755fc3963f35c8cb4bbfe7d529368c97181cd7efb0bae104a57e4ae41e7` | five plausible transcription errors in the operator, each of which the exact comparison must detect (four of them at $`d\le4`$, the fifth at $`d=5`$) |
| `check_constants.py` | 3894 | `58e83922a5db8b81eb047e58996f05352294569313f82614e712bfc1899bf325` | the twelve-decimal intervals for $`C_0`$ and $`C_1`$, by a rigorous rational test, and the optimisation of the transfer step |
| `check_lemmaB.py` | 7025 | `2fe1aad3b39384262fb33f5a1c4476278b4fa3c9d171c82e35cd63670bada2dc` | inequality (B3) of Lemma 4.2 and Corollary 3.2 on random torus 3-progressions of the trimmed blocks, in exact arithmetic (evidence only) |
| `check_lowdim.py` | 13420 | `de679dd383bae8aa69caa293dc84161f9781ba0051da8ab2fd95750680c50452` | $`V_{i,3}`$, $`V_{i,4}`$ and the minima of $`b_{i,4}`$ exactly (against Appendix B and Lemma 6.4); Table 6.1 against (6.3) to (6.5); a Monte Carlo test of Definition 2.1 and a random search for Lemma 3.1, with a negative control (evidence only) |

Commands, from the directory `verify/independent`:

```sh
python3 -I -B verify_lambda0.py ../stored/tower-absorbing-spline.json
python3 -I -B direct_volumes.py 5 4 20000
python3 -I -B direct_fibres.py
python3 -I -B operator_mutations.py
python3 -I -B check_constants.py
python3 -I -B check_lemmaB.py 400 11
python3 -I -B check_lemmaB.py 400 12 upper
python3 -I -B check_lowdim.py
```

The runs made for version 2.3 on 29 November 2026 (CPython 3.14.10) all ended with `RESULT: PASS` and status 0; the two runs of `check_lemmaB.py` tested $`5{,}862`$ and $`23{,}264`$ progressions, the $`29{,}126`$ of the review. Under `-O`, copies with a deliberately planted error fail with status 1.

---

## Appendix B. Supplementary numerical checks (not used in any proof)

The program `sanity_numeric.py` (Appendix A.4) was written to guard against transcription errors between the definitions, the operator and the constants of this manuscript. **Its results are numerical evidence only. No statement of this manuscript is proved by them, and no proof refers to them.** It uses fixed seeds; parts 2 to 5 use floating-point arithmetic. Its stored output reports items 1 to 5 below. The additions to items 1, 2 and 5 made for version 2 come from the programs of Appendix A.6 and from the verification reports on version 1 (Appendix A.7), and so does item 6.

1. *Depth three and four, exact.* $`V_{A,3}=\tfrac{632969}{4784000}`$ and $`V_{B,3}=\tfrac{122611574611889}{906557702400000}`$ (decimally $`0.13230`$ and $`0.13524`$, rounded down). On a grid of 3,001 points per band, the exact values of $`b_{i,4}`$ respect the bounds of Lemma 6.4; the smallest grid values are about $`0.068`$ and $`0.054`$ on the lower bands and about $`0.0038`$ and $`0.0022`$ on the upper bands (types $`A`$ and $`B`$). These are the exact minima to the digits shown. Computed exactly for version 2 (on each piece of a partition as in Definition 7.2 the function $`b_{i,4}`$ is one quadratic, which is minimised exactly), the minima are $`\tfrac{153705062999}{2260742400000}=0.067988\ldots`$ ($`b_{A,4}`$, lower band), $`\tfrac{1341262929241}{353241000000000}=0.003797\ldots`$ ($`b_{A,4}`$, upper band), $`\tfrac{121024262999}{2260742400000}=0.053532\ldots`$ ($`b_{B,4}`$, lower band) and $`\tfrac{9835074132227}{4415512500000000}=0.002227\ldots`$ ($`b_{B,4}`$, upper band), all rounded down (program `repair_numbers.py`, Appendix A.6; a separate verifier of version 1 found the same four fractions with its own code). So the bound $`\tfrac3{10000}`$ of Lemma 6.4 is far from sharp: the smallest of the four minima is more than $`7.4`$ times as large. Lemma 6.4 does not use these values.
2. *Volumes.* For $`d=3,4,5,6`$ and both types, the fraction of 1,500,000 uniform random points of $`\mathbb T^d`$ that satisfy the membership rule of Definition 2.1 agrees with the volume obtained by iterating the operator $`\mathcal T`$ numerically; the largest of the eight deviations is $`1.9`$ standard errors. This test can only detect transcription errors of the order of one percent of the volume or more (runs with about thirty times more points, made by a separate verifier of version 1, resolve about a tenth of a percent). Its relative standard error is about $`2\cdot10^{-3}`$ to $`5\cdot10^{-3}`$, while by Remark 8.4 the rate $`\lambda_0`$ lies less than $`2.7\cdot10^{-5}`$, and $`\lambda_1`$ less than $`4.6\cdot10^{-6}`$, below the growth rate of this profile in relative terms. So no Monte Carlo test confirms the operator at the precision that matters for the constants; Lemma 6.1 rests on its proof. (Version 1 also mentioned single deviations of up to $`3.2`$ standard errors in earlier, smaller runs by the author; those runs were not pooled and are not used. A separate verifier of version 1, with about thirty times more points, met a similar low streak in the upper band at $`d=3`$ and resolved it with an independent random stream: pooled over six runs and $`2.0\cdot10^8`$ points of that band, the deviations are $`-0.25`$ standard errors for type $`A`$ and $`-0.55`$ for type $`B`$.)
3. *Lemma 3.1.* Among 36,000 random pairs of lower points of $`S^i_d`$ ($`d=3,4,5`$, both types) with first coordinates summing to less than $`\tfrac12`$, the tail sum was never in $`G^i_d(u)`$. When the outermost cut-off is raised by $`0.06`$ (a negative control, for which the lemma is false) the same search finds 112 pairs with the tail sum in $`G^i_d(u)`$; so the search has power.
4. *Lemma 4.2.* With the explicit energies and constants (4.1) to (4.5), for $`d=3,4`$ ($`\rho=0.05`$) and $`d=5`$ ($`\rho=0.04`$), both types: on all torus 3-progressions obtained from the $`2^d`$ midpoints of random pairs of points of the trimmed block (between 272 and 1,960 progressions per case) and on all degenerate triples found (between 228 and 1,355 per case), inequality (B3) held in every instance; no upward carry occurred; downward carries occurred in every case.
5. *Growth.* The ratios $`V_{A,d}/V_{A,d-1}`$ of the numerically iterated volumes are $`0.5595174`$, $`0.5595152`$, $`0.5595141`$ for $`d=12,13,14`$ (floating point on a mesh of step $`\tfrac1{600}`$; these are not bounds). That mesh has a discretisation error of about $`1.3\cdot10^{-6}`$ in these ratios, more than half the width of the bracket $`[0.5595134843,\ 0.5595150806]`$ of Remark 8.4, so these digits show no convergence. Recomputed for version 2 with the same scheme on meshes of step $`\tfrac1{600}`$, $`\tfrac1{2400}`$, $`\tfrac1{9600}`$ and $`\tfrac1{19200}`$ (program `ratio_fine.py`, Appendix A.6), the ratios on the finest mesh are $`0.5595187`$, $`0.5595165`$, $`0.5595154`$ for $`d=12,13,14`$, then $`0.5595149`$ for $`d=15`$, $`0.5595144`$ for $`d=18`$ and $`0.5595143`$ for $`d=22`$, rounded to the nearest $`10^{-7}`$; the two finest meshes differ by about $`4\cdot10^{-9}`$. The ratio at $`d=14`$ is still above the upper end of the bracket; from $`d=15`$ to $`d=22`$ it lies inside it. These are floating-point values of a discretised operator: they illustrate the bracket and prove nothing. A separate verifier of version 1 obtained the same values with its own program, and the values on the mesh $`\tfrac1{600}`$ agree with those of `sanity_numeric.py`.
6. *An exact lattice analogue of Lemma 6.1 (by a separate verifier of version 1).* On the lattices $`(\tfrac1q\mathbb Z/\mathbb Z)^d`$ with $`(q,d)=(151,3),(45,4),(21,5),(13,6)`$, in all $`16{,}454{,}486`$ lattice points, the number of lattice points of $`S^i_d`$ in each fibre, counted directly from Definition 2.1, equals the count given by the recursion of Lemma 6.1 with sums in place of integrals, at every first coordinate and for both types. Deliberately wrong patterns of types in the recursion are detected. This is a count on a lattice, not a proof of the continuum identity; unlike Monte Carlo, it has no statistical error.

---

## Appendix C. The paragraphs marked [supplied], and the gaps

The following arguments are not contained in the frozen sources in the form given here, or are only sketched there. They were written for this manuscript and should be read hardest.

1. Lemma 2.2: the blocks and the angular graphs are open sets (the sources do not discuss measurability).
2. Lemma 3.1: the angular exclusion as one induction for two types with the gate (the sources give the single-type proof and describe the two changes separately).
3. All of Section 4: the explicit constants (4.1) to (4.5); the trimmed sets and energies of Section 4.2; the simultaneous induction for blocks and angular sets of both types (Sections 4.4 and 4.5); the gate seam in Step 5 of Section 4.4, including the case in which the two endpoints carry the same label; the downward carry; the multipliers; the range bound (4.9); the Fubini recursion (4.10), (4.11) for the trim with the gate and two types, with the uniform bounds $`4\rho`$ and $`12\rho`$; Remark 4.4 on degenerate triples.
4. The proof of Theorem 5.1 with explicit constants: the Chebyshev step (5.4), the elementary bound for the Gamma function in Step 4, the choice (5.2) of the shell width, and the optimisation in Step 8.
5. Lemma 6.1: the derivation of the operator for the combined profile, including the pattern of types and the case $`d-1=2`$.
6. Table 6.1 and its verification.
7. Lemma 6.4: the initial domination with explicit rational bounds (the sources argue by compactness for this profile).
8. Lemma 7.1: the proof that the partition contains every breakpoint, and Definition 7.2 itself.
9. The paragraph on the partition $`\Pi^{\rm ver}`$ of the stored verifier in Section 7.3 (established by reading the program and by comparing the partitions).
10. Section 8.3: the proof of Corollary 2 for this profile.
11. Remark 8.4: the upper bound for the volumes from the upper half of Proposition 7.4.

**Gaps.** No step of the proofs of Theorem 1, Theorem 1′ and Corollary 2 is marked GAP, and the author of this consolidation knows of no gap in them. Three points are not gaps in the argument but must be stated plainly.

* *Computer assistance.* Propositions 7.3, 7.4 and 7.5 rest on finitely many exact rational inequalities that were verified by programs, not by hand (Section 7.6).
* *Review.* In the frozen packet the certified numbers $`\lambda_0`$ and $`\lambda_1`$ had only checks by their own author. The checker written with version 1 is a second implementation by a different author, and it also rebuilds the partition independently. Version 1 was then read by four separate verifiers (Appendix A.7). The certificate verifier wrote a third, independent exact verifier, whose test is necessary and sufficient on each piece; it confirms Propositions 7.3, 7.4 and 7.5. That verifier also wrote a program by interval enclosures, without polynomial structure, which proves $`\mathcal T\Psi^{(0)}\ge\lambda_0\Psi^{(0)}`$, $`\mathcal T\Psi^{(0)}\ge\lambda_1\Psi^{(0)}`$ and $`\mathcal T\Psi^{(1)}\ge\lambda_1\Psi^{(1)}`$. The upper half of Proposition 7.4 has been checked by the piecewise-quadratic method only. The changes of version 2, listed below, were read by the final referee, and an independent referee has since rechecked Theorem 1.
* *Context.* The attributions, dates and bibliographic data of Section 9 were corrected for version 2 from a bounded check of the public record (see the caution at the head of Section 9). Priority has not been established; the check was repeated on 29 November 2026 (Section 9.4).

**Added or changed in version 2 (read once, by the final referee from the same team).**

12. Remark 0.2, rewritten: parts (a) to (d), including the product argument in (d).
13. Proposition 7.5 and its uses: the alternative proof of Theorem 1′ and Remark 8.2 (Section 8.2), the last paragraph of Section 8.3, and Remark 8.4 (the lower end of the bracket raised from $`\lambda_1`$ to $`\tfrac{5595134843}{10^{10}}`$, and the note on the upper half).
14. Section 9.2, rewritten: the credits, the table of public constants, and the paragraph on public ceilings, with the volume bounds $`|S^i_d|\le\tfrac18`$ for $`d\ge4`$ and the example showing that the blocks are not subsets of the body $`C_d`$.
15. Sections 9.1, 9.4 and 9.5, the caution at the head of Section 9, and the references [8] to [10] and [P1] to [P11].
16. Smaller changes: the status paragraph and the summary of changes at the head; in Section 0, the sentence after Theorem 1′ and the last sentence of "For orientation"; in Section 0.2, the size of the threshold; in Section 4.1, the remark on the unused term of (G3); in Theorem 5.1, the dependence of $`N_0`$ (not on $`M`$), and the side remark on a pigeonhole in Step 2 of its proof; in Section 7.4, the sentence that (7.6) is normative; Sections 7.6 and 7.7 (renumbered from 7.5 and 7.6), with the replays of version 2 and the warning about `-O` (also in A.3); in Section 8.3, the notation $`a_n`$, $`\mathcal P`$ and $`b`$; Appendices A.4 to A.7; Appendix B, items 1, 2, 5 and 6; this appendix.

**Added in version 2.3.** Section 10; Appendix A.8; the paragraph on version 2.3 and the summary of computer assistance at the head; the last sentence of Section 9.4.

---

© 2026 Vynet LLC. This manuscript is licensed under CC BY 4.0, https://creativecommons.org/licenses/by/4.0/
