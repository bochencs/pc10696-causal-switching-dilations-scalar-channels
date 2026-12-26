# Causal switching dilations of scalar-field channels

Complete solution to PC-10696.

## Results

Use a represented scalar net of von Neumann algebras, a normal probe state, and the switching axioms of the question. In particular, locality applies to every switch, and the full three-term factorization applies with an arbitrary middle switch. A probe is required to obey microcausality. No covariance, spectrum condition, or split condition on the probe is assumed.

1. For the massive vacuum scalar on full Minkowski space of every spatial dimension \(d\ge1\) there are explicit, reversible encodings of *all* finite multipartite channels into localized field channels. Exact realizability of an encoded channel is equivalent to membership in a compact set defined by commuting local completely positive maps. The distance to **all** causal switching dilations in completely bounded norm is exactly the finite-channel distance to this set. The encoding uses six fixed real field smearings per site, independent of every input dimension, output dimension, and channel entry.
2. The finite test is a hierarchy of ordinary semidefinite programs. A negative instance fails at a finite level. Classical inputs and outputs recover commuting correlations, but both the encoding and the converse also preserve off-diagonal matrix elements and ancillary entanglement. Even exact membership for rational classical data is undecidable.
3. For general represented scalar nets, a separate criterion uses finite semidefinite feasibility with integer bounds on normality. It eliminates the unknown probe net and its generators, even without duality or split assumptions. A fixed compact cutoff suffices. If all switches must be preserved unchanged, a separate centrality condition at spacelike infinity characterizes the existence of a probe net for those operators. The bounds are existential and can have uncountably many indices. The general criterion is an exact characterization, with no claim of a terminating algorithm.

The second and third statements serve different purposes. For the concrete encodings there are no unknown switches, probe geometries, or normality bounds to choose in the finite tests. The last statement handles channels outside the encodings as well.

## 1. A finite-channel condition

Use the Heisenberg convention. Let \(\Lambda:\bigotimes_i M_{m_i}\to\bigotimes_i M_{d_i}\) be unital and completely positive (UCP), with finitely many sites. Write \(\mathcal L\) for the following class. On one Hilbert space \(E\) choose a vector state \(\omega\) and pairwise commuting von Neumann algebras \(N_i\). Let
\(\theta_i:M_{m_i}\to M_{d_i}\bar\otimes N_i\)
be UCP. The required formula is
\[
 \Lambda(\bigotimes_i X_i)
    =(\mathrm{id}\otimes\omega)\left(\prod_i\theta_i(X_i)\right).
 \tag{1}
\]
Identities on other matrix factors are implicit. For two sites this is the Heisenberg formulation of the quantum commuting quantum no-signalling correlations of Todorov and Turowska [6, Proposition 4.1 and Definition 4.2], up to transpose conventions for Choi entries. Products of commuting UCP maps on finite matrix factors are UCP, as follows also from their Choi matrices.

Here is a test in terms of \(\Lambda\) alone. Introduce formal scalar-entry letters \(c^i_{a p,b q}\) for the Choi blocks
\[
 C_i=[\theta_i(e_{ab})]_{a,b},\qquad
 c^i_{a p,b q}=(\theta_i(e_{ab}))_{pq},\qquad
 0\le C_i,\quad \sum_a c^i_{a p,a q}=\delta_{pq}1.
\]
Use formal adjoints, the displayed adjoint symmetry of matrix entries, and cross-site commutation including adjoints. Impose the linear constraints
\[
 L(1)=1,\qquad
 L\left(\prod_i c^i_{a_i p_i,b_i q_i}\right)
   =\Lambda(\bigotimes_i e_{a_i b_i})_{\boldsymbol p,\boldsymbol q}.
\]
Start with \(r\ge1\) and \(2r\) at least the number of sites. At level \(r\) retain moments through degree \(2r\), with all relations in all word contexts fitting the degree. Require positivity of the moment matrix \([L(u^*v)]\) and the matrices
\[
 [L(u^* c^i_{\alpha,\beta}v)]_{(u,\alpha),(v,\beta)},\qquad
 [L(u^*(1-c^*c)v)]_{u,v}
\]
for each letter and adjoint \(c\), with words through degrees \(r-1\) in these last two tests. Use degree \(r\) for the moment matrix.

Every actual realization passes. Choi diagonal entries are positive contractions by the sum constraints, so each entry is contractive by block positivity. Conversely, if every level passes, all individual retained moments are bounded by one, using the contraction constraints recursively and Cauchy–Schwarz. A convergent diagonal subsequence gives a positive functional on all words. In its cyclic representation the letters act by contractions. The first family of localizing matrices gives positive Choi matrices on the dense word span and hence everywhere. The relations give commuting algebras and (1). The same compactness proof with a varying target shows that \(\mathcal L\) is closed. It is bounded and finite dimensional as a set of channels, thus compact. The vector representation just constructed is separable.

## 2. Three causal pulses exchange a canonical pair

Use the mass-one Klein–Gordon field on Minkowski space with spatial dimension \(d\ge1\), with global algebra \(B(H)\) in the vacuum representation. Write
\[
 [\phi(h),\phi(k)]=iE(h,k)1,\qquad
 W(h)W(k)=e^{-iE(h,k)/2}W(h+k).
\]
All canonical transformations below mean identities for the corresponding one-parameter Weyl groups.

Choose vertical timelike lines at \(x_i=10i\,\mathbf e_1\), and let \(K_i\) be the closed diamond with tips \((\pm2,x_i)\). Put \(K=\bigcup_i K_i\). These compacts have pairwise spacelike separated open neighborhoods. We first work on one line. In three small disjoint successive time windows choose real smearings \(h_j=b_j(t)\delta_{x_i}\) with
\[
 E(h_1,h_2)=1,\qquad E(h_2,h_3)=-1,\qquad E(h_1,h_3)=0.
 \tag{2}
\]
We use one such triple strictly in \((-1,0)\), and a second strictly in \((0,1)\).

**Line commutator and existence of the triples.** The line smearings are legitimate field observables. Up to a constant the squared one-particle norm is
\[
 \int_{\mathbb R^d} |\widehat b(\sqrt{1+|p|^2})|^2(1+|p|^2)^{-1/2}\,d^dp .
\]
It is finite by rapid decay. Spatial mollification converges in this norm by dominated convergence. The Weyl groups are therefore in the algebra of any open neighborhood of the compact line support.

By radial integration of the mass-shell pairing, up to the overall sign fixed by \(E\), the line kernel is the odd distribution
\[
 K_d(t)=\frac{|S^{d-1}|}{(2\pi)^d}
       \int_1^\infty (\nu^2-1)^{(d-2)/2}\sin(t\nu)\,d\nu.
\]
The dimension recurrence and initial cases are
\[
 K_{d+2}=\frac{-\partial_t^2-1}{2\pi d}\,K_d,\qquad
 K_1(t)=\tfrac12\operatorname{sgn}(t)J_0(t),\qquad
 K_2(t)=\frac1{2\pi}\operatorname{pv}\frac{\cos t}{t}.
\]
The recurrence follows inside the distributional integral. For the first initial case use the retarded kernel \(\tfrac12{\bf1}_{t>|x|}J_0(\sqrt{t^2-x^2})\), verified in null coordinates by Bessel's equation, and subtract the advanced kernel. Alternatively insert an Abel regulator in the integral. For \(K_2\) take the imaginary part of \(e^{it-\varepsilon}/(\varepsilon-it)\) divided by \(2\pi\) and let \(\varepsilon\downarrow0\).

On \(t>0\) the odd-dimensional solution is
\[
        K_{2n+1}(t)=\tfrac12(-1/(2\pi))^n J_n(t)/t^n,
\]
as follows from \((\partial_t^2+1)(t^{-n}J_n)=(2n+1)t^{-n-1}J_{n+1}\). Its even analytic extension has nonzero constant and quadratic coefficients of opposite signs. In even dimensions the function on \(t>0\) is analytic with a pole of order \(d-1\) at zero, by the recurrence.

Choose two sufficiently close centers in the first two windows. Their separation has nonzero kernel value. The corresponding two translates of the positive-time kernel are linearly independent on the third window. In odd dimensions analytic continuation to the centers gives determinant \(K(0)^2-K(\Delta)^2\ne0\) at small nonzero spacing \(\Delta\), using the even extension. In even dimensions continue from the right to the later center, where only one term has a pole. Thus two evaluation points in the third window give a nonzero determinant. Narrow normalized bumps at all four points preserve the strict inequalities. Rescale the second bump to set \(E_{12}=1\), then solve a two-by-two real linear system for the combination of the final two bumps giving \(h_3\). This proves (2) and gives an effective choice by searching rational centers and widths for strict nonzero determinants. Only smooth kernels on separated intervals enter those tests. Use translations of the same triple for both rounds and all sites in a fixed dimension.

Let \(Q,P\) be an independent Schrödinger pair on \(D=L^2(\mathbb R)\), \([Q,P]=i1\). Set \(F_j=\phi(h_j)\). In chronological order apply
\[
 V_1=e^{-iF_1P},\qquad
 V_2=e^{iF_2Q},\qquad
 V_3=e^{-iF_3P},\qquad V=V_3 V_2 V_1.
\]
Each exponential is defined by the joint spectral calculus of commuting factors. The exchange identities are
\[
 V^* Q V=F_3,\quad V^* P V=F_2,\qquad
 V Q V^*=-F_1,\quad V P V^*=-F_2 .
 \tag{3}
\]
Indeed \(V_3^* Q V_3=Q+F_3\) and \(V_2^*F_3V_2=F_3-Q\). The first pulse leaves \(F_3\) unchanged. For \(P\), the middle pulse gives \(P+F_2\) and the first sends \(F_2\) to \(F_2-P\). In reverse order \(V_1 Q V_1^*=Q-F_1\) and \(V_2F_1 V_2^*=F_1+Q\). The last pulse fixes \(F_1\) and sends \(F_2\) to \(F_2+P\). These calculations follow by conjugating the Weyl groups using the spectral measure of the controlling variable. They require no products of unbounded operators on unspecified domains.

By regularity and the finite-dimensional CCR uniqueness theorem, the two field pairs in (3) generate normal copies of \(B(D)\). In particular these identities transfer arbitrary bounded operators, including all coherences. They apply independently to the two triples. There is no assumption that the two triples commute at the same site.


## 3. Encoding and recovery

Use one pointer \(D_i=D\) per site. Fix identifications
\(D_i\simeq\mathbb C^{d_i}\otimes\ell^2\) for the first round and
\(D_i\simeq\mathbb C^{m_i}\otimes\ell^2\) for the second.
For example, take the Hermite basis and separate its integer index into residue and quotient. Write \(V_-\) and \(V_+\) for the products of the respective triple unitaries over sites. They use the same pointers. Use any fixed product vector state \(\tau\) on these pointers. Define the field channel
\[
 \mathcal I(\Lambda)(A)
 =(\mathrm{id}\otimes\tau)
 \left[V_-^* \,(\mathrm{id}_H\bar\otimes\widehat\Lambda)
 \left(V_+^*(A\otimes1)V_+\right)V_-\right],
 \tag{4}
\]
where \(\widehat\Lambda=\Lambda\bar\otimes\mathrm{id}_{\otimes_i\ell^2}\) maps second-round operators to first-round operators. This normal UCP channel fixes every field algebra spacelike to \(K\), even if \(\Lambda\) is an arbitrary signalling channel. The formula for differences gives
\(\|\mathcal I(\Lambda)-\mathcal I(\Gamma)\|_{\rm cb}\le\|\Lambda-\Gamma\|_{\rm cb}\).

Let \(X_i:M_{d_i}\to B(H)\) denote the embedding via the first two identities in (3) for the first triple, using the input identification. Let \(Y_i:M_{m_i}\to B(H)\) use the last two for the second triple with the output identification. Thus the field observables \(Y_i(B)\) pull back through \(V_+\) to the corresponding pure pointer observables. The \(X_i\) and \(Y_i\) lie in arbitrarily small neighborhoods of their respective triple supports. Products across sites define embeddings \(X,Y\). Equation (3) gives
\[
           \mathcal I(\Lambda)\circ Y=X\circ\Lambda .
 \tag{5}
\]

For any field channel \(\Psi\), recover a finite channel \(\mathcal R(\Psi)\) as follows. Prepare the field in a fixed normal vector state. Add one external input register of size \(d_i\) at each site. Swap these registers with the \(X_i\) factors, then apply the field channel, then read the \(Y_i\) factors. Equivalently feed the answer into fresh output registers of dimensions \(m_i\) by a second set of swaps and discard everything else. Each swap is the unitary \(\sum_{p,q}e_{pq}\otimes X_i(e_{qp})\), or the corresponding expression for \(Y_i\). This defines a completely contractive transformation of channels by fixed pre- and post-processing, including arbitrary additional finite ancillas. Equation (5) implies
\[
             \mathcal R\mathcal I(\Lambda)=\Lambda.
 \tag{6}
\]
In particular (4) preserves every pairwise cb distance.

### Necessity for arbitrary competing dilations

Let \(\mathcal D_K\) be all field channels in the question with a realizing switch supported in \(K\). We claim
\[
                    \mathcal R(\mathcal D_K)\subseteq\mathcal L .
 \tag{7}
\]
Write a realizing switch as the sum of its restrictions \(f_i\) to the separated components, using smooth partitions equal to one on each component. Any component can be placed above the others by a Cauchy surface. For these diamonds one may use a smooth bounded spacelike graph which is constant near each spatial center, with heights just below \(-2\) or just above \(2\) and slope strictly below one. On a diamond the slope bound propagates the strict inequality at its tip. The same construction works with the order reversed. Two-term factorization and \(S[0]=1\) give \(S[f]=\prod_i S[f_i]\) with commuting factors.

Purify the probe state by multiplicity if needed. Write the total recovered circuit as a product of the unitaries
\[
           T_i=(\text{output swap at }i)\ S[f_i]\
                         (\text{input swap at }i).
\]
Different sites commute, including adjoints. This follows from the stated switching locality for system observables, from spacelike commutation of the swaps, and from the preceding factorization. Each \(T_i\) acts only on its two external registers and a common Hilbert space consisting of the entire initial field and probe. Therefore *all* matrix entries of \(T_i\) on its external registers commute with those of \(T_j\) and their adjoints for \(j\ne i\). To see this, expand both products in the independent matrix units on the two sets of registers.

Take \(N_i\) to be the von Neumann algebra of these entries. Conjugate a final output matrix by \(T_i\) in Heisenberg order, and compress its output register to the fixed initial vector. The result is a UCP map into \(M_{d_i}\bar\otimes N_i\). The partial compressions factor across the different external registers. Taking the fixed initial vector state of field and probe gives (1), proving (7). This argument uses neither a split nor a duality hypothesis on the given dilating net. It allows the competing dilation to use the whole prescribed \(K\).

## 4. Sufficiency and a switch family for every smooth function

We show \(\mathcal I(\mathcal L)\subseteq\mathcal D_K\).

**The operation on a pointer.** Each local UCP map of (1) can be implemented by a unitary on the pointer and additional local quantum registers, with entries in \(N_i\). Here are details including unequal matrix sizes. Suppress \(i\), and factor \(C=B^*B\) using \(B=C^{1/2}\in M_{md}(N)\). Then
\[
       V_{(a,r),p}=B_{r,(a,p)},\qquad 1\le r\le md
\]
gives an isometry from \(\mathbb C^d\otimes E\) to \(\mathbb C^m\otimes\mathbb C^{md}\otimes E\), with \(V^*(A\otimes1)V=\theta(A)\). Tensor it with the identity on the unused \(\ell^2\) coordinate and use the pointer identifications. It is now an isometry \(J:D\otimes E\to D\otimes\mathbb C^{md}\otimes E\). With an additional register \(\mathbb C\oplus\mathbb C^{md}\) initially in the first summand, the self-adjoint unitary
\[
       U=\begin{pmatrix}0&J^*\\J&1-JJ^*\end{pmatrix}
 \tag{8}
\]
realizes the desired map by compression. The local algebra \(\widetilde N_i\) consists of the pointer and its additional register, together with \(N_i\). The \(\widetilde N_i\) commute across sites. Compression of the product of (8) to the fresh registers followed by \(\omega\) realizes \(\widehat\Lambda\), first on product matrices and then on all bounded operators by normality. The field factor may be carried through as an identity amplification.

**The probe.** Assign to an open region the von Neumann algebra generated by the \(\widetilde N_i\) whose lines it meets. The net is isotone and microcausal because a timelike line cannot meet spacelike separated regions. A line meeting the domain of dependence of a region meets the region itself. Thus this particular probe also has the time-slice property. Its initial state is the normal product of \(\tau,\omega\), and the fresh register states. Operations occur only in the specified compact time windows even though the probe lines extend for all time.

**Switched pulses.** Choose a real distribution \(K_d^+\) supported in \([0,\infty)\) agreeing at positive times with the kernel in Section 2, with the sign of \(E\). For \(d=1\) extend the positive-time function by zero. For \(d=2\) fix a smooth compactly supported \(\chi=1\) near zero and, in the displayed kernel convention, set
\[
 \langle K_2^+,\varphi\rangle
    =\frac1{2\pi}\int_0^\infty\frac{\cos t}{t}
               (\varphi(t)-\chi(t)\varphi(0))\,dt .
\]
Apply the dimension recurrence to these one-sided seeds. For smooth compactly supported real time density \(k\) put
\[
 q(k)=-\tfrac12\left\langle K_d^+(t),
                   \int_{\mathbb R}k(s+t)k(s)\,ds\right\rangle .
\]
This is a continuous real quadratic form. In particular in \(d=3\) the positive-time kernel is \(-J_1(t)/(4\pi t)\) in this convention. The derivative of the delta distribution from the one-sided recurrence gives zero against the even autocorrelation.

For a smooth real compactly supported \(g\), replace each pulse \(h=b(t)\delta_{x_i}\) by \(h_g=b(t)g(t,x_i)\delta_{x_i}\). Write \(R=-P\) or \(Q\) so the desired pulse is \(e^{i\phi(h)R}\). At spectral value \(r\) of \(R\) use
\[
   B_h[g](r)
     = e^{\,i r^2 [\,q(h_g)-q(h)\,\ell_h(g)\,]}\,W(rh_g).
 \tag{9}
\]
Here \(\ell_h(g)\) is a real linear average of \(g\) on that pulse with total weight one. For example use the weight \(b^2/\int b^2\). The linear correction is a probe-only term. It arranges that a switch equal to one on the pulse gives exactly the specified unitary. At zero the unitary is the identity.

To verify the three-term identity for one pulse take \(u\) to the future and \(v\) to the past of the separating surface. The line supports of \(h_u,h_v\) are strictly ordered and disjoint. The phase \(q\) satisfies
\[
 q(h_{u+g+v})-q(h_{u+g})-q(h_{g+v})+q(h_g)
                       =-\tfrac12 E(h_u,h_v).
\]
Indeed only the mixed term of the two separated perturbations survives. Any ambiguity from distributions supported at zero drops out of this mixed term. The linear term cancels from the same difference. The Weyl identity gives
\[
 W(rh_{u+g})W(-rh_g)W(rh_{g+v})
       =e^{-i r^2 E(h_u,h_v)/2}\, W(rh_{u+g+v}).
\]
These formulas prove the desired switching identity after integration over the spectral measure. All time densities here are smooth, including in the middle switch. One never cuts a field smearing sharply in time.

Insert (8) at a time \(t=0\) between the triples by using
\[
            B_0[g]=\exp\!\left(i\,g(0,x_i)\,\pi(1-U)/2\right).
 \tag{10}
\]
This is the identity at zero and equals \(U\) at one. Use chronological products of (9), (10), (9) for the two triples and middle operation on each line. Use the product over sites for \(S[g]\). All active line segments at distinct sites are spacelike and the corresponding probe algebras commute. A Cauchy surface cuts each inextendible line once. At most one of its disjoint pulse windows or the middle point can meet the cut. On that line write the product as \(L[g]M[g]R[g]\), with all later factors in \(L\), all earlier ones in \(R\), and at most one remaining factor in \(M\). The preceding calculation gives the switching identity for \(M\), with the identity operator allowed for an empty middle. At the middle point (10) also obeys the identity since at least one perturbation vanishes there. Then \(L[g+v]=L[g]\) and \(R[u+g]=R[g]\). In \(S[u+g]S[g]^*S[g+v]\) the adjacent early factors cancel first, as do the adjacent late factors. The middle three reduce to \(M[u+g+v]\). This proves the full identity on each line and hence on their commuting product. Different pointer controls on the same line need not commute.

Spacelike localization holds for every switch. For each compactly supported field test in the spacelike region choose a neighborhood of the switched line support still spacelike to that test. The corresponding Weyl operators commute. Taking the generated von Neumann algebra proves field locality even when the entire open region approaches a light cone. A probe-only phase can be nontrivial only on a line meeting the switch support. A region spacelike to that support cannot meet this line. The same argument applies to (10). All factors commute with the joint spacelike algebra. The spectral formulas give strong continuity under smooth compactly supported changes of \(g\) by dominated convergence. A single smooth switch supported inside \(K\) and equal to one near all six pulses and middle points now gives exactly (4).

Combining (6), (7), and sufficiency gives the identities
\[
 \boxed{\ \mathcal R(\mathcal D_K)=\mathcal L,\qquad
   \mathcal I(\Lambda)\in\mathcal D_K\ \Longleftrightarrow\ \Lambda\in\mathcal L,\qquad
   \mathrm{dist}_{\rm cb}(\mathcal I(\Lambda),\mathcal D_K)
                 =\min_{\Gamma\in\mathcal L}\|\Lambda-\Gamma\|_{\rm cb} .\ }
 \tag{11}
\]
For the distance lower bound apply the contraction \(\mathcal R\) to *any* competing dilation. For the upper bound encode a minimizer, which exists by compactness. Hence approximate realizability in cb norm also implies exact realizability on this class.


### Causality of the encoded negative instances

All fully nonsignalling finite channels yield field channels obeying past-support non-increasing causality, even if the test in (11) fails. Specifically write \(K^\pm=M_{\rm spacetime}\setminus J^\mp(K)\). For causally convex regions \(R_\pm\subset K^\pm\) with \(\overline{R_+}\subset D(R_-)\), where \(D\) denotes causal development, we have
\[
             \mathcal I(\Lambda)(\mathcal A(R_+))\subset\mathcal A(R_-).
\]

First, a fully nonsignalling channel is a real affine combination of product UCP maps. Here this means that for each \(i\), observables with the identity at output site \(i\) are sent to observables with the identity at input site \(i\). In the real vector space of Hermiticity-preserving maps at site \(i\) let \(V_i\) be the subspace of maps sending \(1\) to a scalar multiple of \(1\). The condition for site \(i\) puts the channel in \(V_i\) tensored with the other unrestricted map spaces, by taking the kernel of evaluation at \(1\) modulo scalars. Intersecting these subspaces gives \(\bigotimes_i V_i\) by choosing adapted bases. Each \(V_i\) is spanned by UCP maps. Subtract a multiple of the depolarizing map to get a map annihilating \(1\), then perturb the depolarizing map by a sufficiently small multiple of this remainder. Its Choi matrix stays positive since the original is positive definite. The resulting expansion has coefficients summing to one by unitality.

It therefore suffices to prove the inclusion for the product implementations above, since (4) is linear in the finite map. Take a Weyl observable with compact field support \(H_+\subset R_+\). On each line let \(F_i\subset K_i\) be the union of the compact pulse supports and the middle point. Its points causally related to \(H_+\) must be in \(J^-(H_+)\) by the definition of \(K^+\). Each such point \(p\) lies in \(D(R_-)\). Indeed take a causal segment from \(p\) to a point of \(H_+\), prepend an arbitrary past-inextendible curve at \(p\) and extend to the future. It must meet \(R_-\), and no meeting can be at or later than \(p\) since \(R_-\) avoids \(J^+(K)\).

If there is no contact the line unitary commutes with the observable. Otherwise let \(t_*\) be the latest contact time. All earlier points of \(F_i\) are also in \(J^-(H_+)\). By compactness and openness of \(D(R_-)\), the active points up to a slightly later time \(t_*+\delta\) still lie in \(D(R_-)\). Split the chosen smooth switch as \(u+g+v\) by a smooth time partition whose transition lies strictly inside \((t_*,t_*+\delta)\), with separated future and past supports for \(u,v\). Thus \(u+g\) and \(g\) vanish up to \(t_*\), and \(g+v\) vanishes from \(t_*+\delta\) on. The identity
\[
 S_i[f]=S_i[u+g]S_i[g]^*S_i[g+v]
\]
on this line removes the first two factors in Heisenberg conjugation, since they commute with the observable. The remaining factor belongs to \(\mathcal A(D(R_-))\bar\otimes N\) by the localization of the smooth switched pulses. Lines commute across sites, so these reductions can all be made at once. The undressed observable is itself localized in \(D(R_-)\). Slicing the probe, using the Klein–Gordon time-slice property and taking normal closure prove the inclusion. For the undeformed Minkowski space here, openness of the development of an open set also follows by the limit-curve argument. A sequence of inextendible causal curves through converging points and missing the set has a locally uniformly convergent subsequence by their spatial Lipschitz bound one in the time coordinate, and its limit still misses that open set.

**Converse and distance to causal channels.** Let \(\mathcal P_K\) be localized field channels with this support property for all such regions, allowing several components as in [3, Eq. (8)]. Let \(\mathrm{NS}\) be all fully nonsignalling finite channels. Then
\[
 \mathcal R(\mathcal P_K)=\mathrm{NS},\qquad
 \mathrm{dist}_{\rm cb}(\mathcal I(\Lambda),\mathcal P_K)
    =\min_{\Gamma\in\mathrm{NS}}\|\Lambda-\Gamma\|_{\rm cb}.
\]
To see this, fix an excluded site \(j\) and put \(r(x)=|x-x_j|\), \(T=2.1\), \(\epsilon=0.02\), \(L=20+\max_i|x_i-x_j|\). Take
\[
 \begin{split}
 R_+&=\{|t-T|<\epsilon,\quad 7+|t-T|<r(x)<L-|t-T|\},\\
 R_-&=\{|t+T|<\epsilon,\quad 2.5+|t+T|<r(x)<L+5-|t+T|\}.
 \end{split}
\]
Both are bounded and causally convex by the Lipschitz bound one for the radial coordinate along causal curves parametrized by time. They are respectively later and earlier than all of \(K\). Every past-inextendible causal curve from \(\overline{R_+}\) crosses \(t=-T\) with radial change at most \(4.22\). Thus \(\overline{R_+}\subset D(R_-)\), since \(7-4.22>2.5\) and \(4.22<5\).

Every positive-time triple at \(i\ne j\) lies inside \(D(R_+)\). Each causal crossing of \(t=T\) from it is at least \(10-T>7\) from \(x_j\) and less than \(L\). Thus \(Y_i(M_{m_i})\subset\mathcal A(R_+)\). Also \(R_-\) is spacelike to the negative-time triple at \(j\), since \(T+\epsilon<2.5\). For \(\Psi\in\mathcal P_K\) and \(Z\) with identity at \(j\), it follows that \(\Psi(Y(Z))\in\mathcal A(R_-)\) commutes with \(X_j(M_{d_j})\). Consequently the input swap at \(j\) cancels from the recovery circuit. This proves that \(\mathcal R(\Psi)(Z)\) has identity at that input. Vary \(j\) to obtain full nonsignalling. The opposite inclusion and the distance formula follow by the same contractions used for (11). Compactness of \(\mathrm{NS}\) follows from the linear nonsignalling constraints and compactness of the finite-dimensional channel set.

## 5. Classical examples, decidability, and a quantum example

For a conditional probability table \(P(\boldsymbol a\mid\boldsymbol x)\), define
\[
 \Lambda_P(Z)=\sum_{\boldsymbol x,\boldsymbol a}
     P(\boldsymbol a\mid\boldsymbol x)
       Z_{\boldsymbol a,\boldsymbol a} e_{\boldsymbol x,\boldsymbol x}.
\]
This channel belongs to \(\mathcal L\) exactly when \(P\) is a commuting-operator correlation. Given (1), use its local POVMs
\(\theta_i(e_{aa})_{xx}\). Conversely choose \(\theta_i\) diagonal in \(x\), using the POVM at \(x\) on the diagonal entries of \(Z_i\). Local input and output dephasing preserve \(\mathcal L\). Moreover the cb norm of the difference of two such channels is the largest row \(\ell^1\) difference. The triangle inequality on amplified diagonal blocks gives the upper bound, and taking signs on a maximizing row attains it. Consequently
\[
 \mathrm{dist}_{\rm cb}(\mathcal I(\Lambda_P),\mathcal D_K)
     =\min_{P'\in C_{\rm qc}}
       \max_{\boldsymbol x}\sum_{\boldsymbol a}
        |P(\boldsymbol a\mid\boldsymbol x)-P'(\boldsymbol a\mid\boldsymbol x)|.
 \tag{12}
\]
**A single finite SDP for arbitrary unbiased binary tables.** Suppose there are two sites, \(n,m\) settings and binary outputs with
\(P(a,b\mid x,y)=(1+abC_{xy})/4\), \(a,b\in\{\pm1\}\). Then (12) is exactly
\[
     \min_{\substack{G\in\mathbb R^{(n+m)\times(n+m)},\,G\succeq0\\
                                   G_{jj}=1}}
               \max_{x,y}|C_{xy}-G_{x,n+y}|.
\]
Indeed average a competing table with its simultaneous output flip. This preserves commutation, cannot increase the maximum row distance and makes both one-site marginals fair. The row distance is then the absolute correlator difference. For a commuting realization the correlators are the real inner products of \(A_x\xi,B_y\xi\) for self-adjoint contractions given by the differences of the two effects. Complete these to real unit vectors by adjoining a distinct orthogonal coordinate to each vector without changing cross inner products.

Conversely, realize the real Gram vectors \(u_x,v_y\) by anticommuting, traceless, self-adjoint Clifford generators \(D_j\) with \(D_j^2=1\), for example \(Z^{\otimes(j-1)}\otimes X\otimes 1^{\otimes(n+m-j)}\) using Pauli matrices. On a maximally entangled pair use the observables \(\sum u_{xj}D_j\) and \(\sum v_{yj} D_j^{\mathsf T}\). Both square to the identity. The normalized trace pairing gives the desired inner products and both means vanish. This is the usual vector characterization of binary quantum correlators [7, Theorem 4]. Here it computes distance to *all* field dilations. Rational or algebraic input in this family is decidable exactly by the real closed field decision theorem.

For example the two-input two-output PR correlation has distance \(1-1/\sqrt2\). Indeed the commuting CHSH expression is bounded by \(2\sqrt2\) by Cauchy–Schwarz on the two pairs of vectors \(A_x\xi\) and \((B_0\pm B_1)\xi\), with \(A_x,B_y\) self-adjoint contractions. Thus on some row the loss probability is at least \((1-1/\sqrt2)/2\). Equality on every row follows from the two-qubit maximally entangled state and Pauli measurements \(Z,X\) versus \((Z\pm X)/\sqrt2\), which have uniform marginals.

For clarity, exact decision is impossible even when a channel is specified by the fixed formula (4) and a rational nonsignalling table. We include the details to specify the required input promise. The undecidability claim concerns a uniform algorithm in the finite data for two fixed sites, allowing input sizes to grow.

By Slofstra's Corollary 3.3 and the binary linear system correspondence of Cleve, Liu and Slofstra, it is undecidable whether a system of row constraints
\[
 X_j=X_j^*=X_j^{-1},\qquad [X_j,X_k]=0\quad(j,k\in r),\qquad
          \prod_{j\in r}X_j=\epsilon_r1,\quad\epsilon_r=\pm1
 \tag{13}
\]
has a representation on a nonzero Hilbert space. Rows are sets of columns. Empty rows and unused columns can be handled separately. If using integer row coefficients with the convention that all variables occurring in the row commute, a positive even coefficient can be replaced by two equal variables linked by their own equality row. A positive odd coefficient requires only one copy.

Make five shares of each column. In every original row impose pairwise commutation of its shares by adding positive-parity triples \((s_p,s_q,h_{pq})\), one per distinct unordered pair, sharing the same \(h_{pq}\) wherever the pair occurs. List the \(L=5|r|\) shares of row \(r\) in five successive rounds, each in the same order of original columns, as \(c_0,\ldots,c_{L-1}\). Add triples
\((z_{r,l},c_l,z_{r,l+1\bmod L})\)
using fresh \(z\)'s private to the row. Each sign is positive except the closing sign \(\epsilon_r\). A solution recovers (13) by multiplying each block of five shares, since substitution around the cycle gives its ordered product constraint.

In the finite table Alice gets a triple and answers a uniform satisfying assignment, with four possibilities. Bob gets a column and returns the matching sign on incidence, and an independent fair sign otherwise. This gives a specific rational nonsignalling table. Any commuting realization is a perfect strategy for the triple system, hence gives a solution of (13).

For the converse, a solution of (13) yields a tracial solution. In the abstract group with these involution and commutation relations, replace the negative scalar by a central involution \(J\). A solution sends \(J\) to \(-1\), so the regular trace on the nonzero central corner \((1-J)/2\), normalized there, supplies the trace. Adjoin independent uniform signs \(u_{j,k}\) for \(k=1,\ldots,4\) and \(v_r\), using a finite commutative tensor factor. Put
\[
 s_{j,k}=u_{j,k}1\ (k<5),\quad
 s_{j,5}=(\prod_{k<5}u_{j,k}) X_j,\qquad
 h_{pq}=s_p s_q,\qquad z_{r,l}=v_r\prod_{t<l} c_t.
\]
The triples hold. Each column carries a nontrivial sign character, distinct from all the others. Indeed the symmetric difference between distinct supports of single shares and pair products involves one to four shares. Cancellation within any block requires all five. Two prefixes in a single row differ by a nonempty proper interval of the list of rounds. The counts per original column differ by at most one, so they cannot all be zero or five. The private signs distinguish all other prefix comparisons.

Use left and right multiplication on the trace Hilbert space and the unit vector represented by \(1\). Every column mean vanishes, and the pair moments are exactly Kronecker deltas by the characters. A satisfying triple assignment \((a_1,a_2,a_3)\) has spectral projector \((1+\sum_{i=1}^3 a_i S_i)/4\) for its three involutions. Its trace against Bob's sign projector is precisely the prescribed probability, including at nonincidences. This proves the reduction. In view of Section 1, infeasibility is witnessed at a finite level for these rational inputs, but there is no uniform algorithm deciding all inputs.

A continuous family with a closed-form decision rule is \(P_v=v P_{\rm PR}+(1-v)P_{\rm white}\), \(0\le v\le1\), where the second table is uniform. It is realizable exactly for \(v\le1/\sqrt2\), with distance \(\max(0,v-1/\sqrt2)\). The preceding strategy attains the threshold table. Convex mixing with independent uniform outputs gives all smaller parameters. For larger parameters CHSH bounds the maximum change in a row from below by \(v-1/\sqrt2\), and the threshold table attains it.

For an explicitly quantum class, suppose \(\Lambda\) is conjugation by a unitary with matching local input and output sizes. It passes the test exactly when the unitary is a product up to a scalar. Indeed (1) maps each local output matrix into its own input matrix algebra. Unitary conjugation then restricts to an automorphism on that finite factor, implemented by a local unitary. Removing these local implementers leaves a unitary commuting with the full matrix algebra. The converse follows from (1). This example tests the action on all coherences.


## 6. General channels on a represented scalar net

This section gives a separate necessary and sufficient test, including channels which have no prescribed encoding. We give the assumptions explicitly because they affect the size of the test.

Let \(M\subset B(H)\) be the represented global von Neumann algebra. First suppose \(H\) is separable, with fixed orthonormal basis \((e_j)_{j\ge0}\). Interpret joint unitaries as elements of \(M\bar\otimes N\), where \(N\) is generated by the bounded-region probe algebras. Use spatial tensor products. The switch labels are all real smooth compactly supported functions. No continuity of a candidate dilation is needed for this test. The criterion for existence in the question uses only Sections 6.1 and 6.2. Two further statements concern the stronger requirement of retaining the reconstructed switches unchanged. Section 6.3 gives an additive probe for systems with split, dual double cones. Section 6.4 treats arbitrary represented systems under just microcausality and isotony of the probe.

### 6.1 Common finite constraints

Choose a switch \(f\) supported in \(K\). The following tests use scalar moments on words. All the symbols other than the switches are fixed system data. Use a unit, letters \(p_{ij}\) for the system matrix units, and one letter \(s_g\) per switch. Also use letters \(a_X\) for the following *given* system contractions \(X\).

1. Take a strong-star dense set in the unit ball of \(M\), to test the channel.
2. For each switch \(g\), take such a set for the von Neumann algebra generated by the local system algebras of regions spacelike to \(\mathrm{supp}(g)\).
3. Take such a set for \(M'\), the commutant in \(B(H)\).

Each individual list may be countable by separability. Different occurrences of the same \(X\) can use the same letter. Include formal adjoints throughout. Let \(L\) denote scalar word variables and impose the following constraints.

* Require \(L(1)=L(p_{00})=1\), positivity of all finite matrices \([L(u^*v)]_{u,v}\), and positivity of \([L(u^*(1-c^*c)v)]_{u,v}\) for every letter and adjoint \(c\).
* Impose each algebraic identity \(D=0\) by \(L(u^*Dv)=0\) for every pair of words. Use the matrix unit relations, and
\[
 p_{ij}a_Xp_{kl}=\langle e_j,Xe_k\rangle p_{il}.
\]
Use \(s_g^*s_g=s_gs_g^*=1\), \(s_0=1\), and
\[
 s_{u+g+v}=s_{u+g}s_g^*s_{g+v}
\]
for each prescribed future/past separation of \(u,v\). Impose \([s_g,a_X]=0\) for lists 2 and 3 above, using the list corresponding to \(g\) in case 2.
* For each \(X\) in list 1 impose
\[
 L(p_{0i}s_f^*a_Xs_fp_{j0})=\langle e_i,\Phi(X)e_j\rangle
                                  \quad\text{for every } i,j.
 \tag{14}
\]
* For each word \(w\) and integer \(k\ge1\) choose a finite basis cutoff \(b(w,k)\) and impose
\[
 L\left(w^*(1-\sum_{j=0}^{b(w,k)}p_{jj})w\right)\le 2^{-k}.
 \tag{15}
\]
There are no probe letters.

**The test.** There must exist \(f\) and integer cutoffs in (15) such that **every finite collection of the resulting constraints is feasible**. Include \(|L(w)|\le1\) on every retained moment and the adjoint relation \(L(w^*)=\overline{L(w)}\). The disk bound is a \(2\times2\) matrix inequality. For fixed choices these are finite semidefinite feasibility problems with scalar coefficients specified by the system and channel. The choices must be made consistently before taking all finite subproblems. Allowing the cutoffs to vary afresh in each subproblem would lose the normality argument.

### 6.2 Recovery of the normal spatial system and the channel

The closed unit disk for each moment gives a compact product, even for the full switch alphabet. All the constraints after fixing the integer data are closed cylinder conditions. Finite feasibility therefore supplies a single positive word functional. The localizing inequalities for contractions give bounded operators in its cyclic representation, and the algebraic relations hold there since all word contexts were used. Let \(\Omega\) be the cyclic vector and write the represented letters without extra notation. By (15) the sum of the diagonal matrix units converges strongly to the identity on word vectors and then on the whole representation space.

Let \(E=p_{00}\mathcal H\) in this representation. The map \(e_i\otimes\xi\mapsto p_{i0}\xi\) is unitary from \(H\otimes E\) onto \(\mathcal H\) by the matrix unit relations and this strong convergence. It identifies \(p_{ij}\) with the given matrix units tensored by \(1\), and \(a_X\) with \(X\otimes1\) by their sandwich relations. Also \(\Omega=e_0\otimes\zeta\) for a unit vector \(\zeta\). The operators \(s_g\) are unitary, obey the full switching relations and commute with all prescribed spacelike system observables. They belong to \(M\bar\otimes B(E)\) by list 3. Equation (14) gives the required channel on list 1 using the vector state of \(\zeta\). Normality extends the identities to all of \(M\). The only remaining issue is the local probe net.

Conversely, any actual dilation gives the common constraints. Represent the normal probe state by a vector after a multiplicity amplification, which preserves all local commutations. Take the moments in the vector \(e_0\otimes\zeta\). The matrix units on the first factor converge as required, giving all the cutoffs (15). This explains why the unknown bounds concern normality even though the individual switched unitaries are already contractions.

**Removal of the probe variables.** Take any nonzero compactly supported smooth real \(\kappa\) equal to one near \(\mathrm{supp}(f)\), and set
\[
        \widetilde S[g]=s_{\kappa g},\qquad
        N(O)=
        \begin{cases}
          B(E)&\mathrm{supp}(\kappa)\subset D(O),\\
          \mathbb C1&\text{otherwise},
        \end{cases}
\]
where \(D(O)\) denotes causal development. This net is isotone and has the time-slice property. Spacelike separated regions have spacelike separated developments, because an inextendible causal curve through causally related points there would meet both regions. Thus at most one of two spacelike separated regions has a nonscalar algebra. A bounded diamond containing \(\mathrm{supp}(\kappa)\) already carries the global algebra \(B(E)\).

Multiplication by \(\kappa\) is linear and only shrinks supports, so \(\widetilde S\) obeys the full switching identity and the system locality condition. If \(O\) is spacelike to \(\mathrm{supp}(g)\) then \(D(O)\) is also spacelike to that support by the same causal-curve argument. Hence either \(N(O)\) is scalar or \(\kappa g=0\), proving joint locality. Finally \(\widetilde S[f]=s_f\), so the prescribed channel is unchanged. This proves sufficiency for the question. Many local probe algebras here are scalar. Additivity on arbitrary covers is not part of the stated problem.

When \(K\) is open, the choice of \(f\) can even be restricted to a preassigned countable list. Take a compact exhaustion inside \(K\) and a smooth switch \(f_n\) supported in \(K\) equal to one on its \(n\)th compact. For any original realizing switch \(f\) choose \(n\) with \(\mathrm{supp}(f)\) in that compact. The family \(g\mapsto S[fg]\) realizes the target at \(f_n\) and still satisfies all axioms. For arbitrary bounded \(K\) keep the original quantifier on \(f\).

### 6.3 Preserving the switches on a split, dual system

For this stronger conclusion assume Haag duality on double cones and the split property for strict inclusions of their closures into larger double cones. No split property of the probe is assumed. Every representation of the common tests also satisfies
\[
 [p_{0i}s_gp_{j0},\,p_{0k}s_hp_{l0}]=0
 \tag{16}
\]
for spacelike separated switch supports, all indices, and either entry replaced by its adjoint or both.

For a unitary \(S[g]\) write \(S[g]_{ij}\) for a system matrix entry acting on the probe. Relation (16) says precisely that entries at spacelike separated supports commute, also with adjoints. If it holds, assign to \(O\) the von Neumann algebra
\[
             N(O)=\{S[g]_{ij}:\mathrm{supp}(g)\subset O,\ i,j\ge0\}'' ,
 \tag{17}
\]
where the generated algebra includes adjoints. This net is isotone and microcausal. Each \(S[g]\) lies in \(M\bar\otimes N\) by its entries and the commutant characterization of the spatial tensor product. Its entries commute with every probe algebra spacelike to its support. This proves sufficiency, with a normal probe state by restriction.

To prove (16), work with the reconstructed system-local unitaries. First suppose \(g,h\) are supported in sufficiently small double cones with spacelike separated closures. By system locality and duality their unitaries belong on the system side to those cones. They commute by factorization in both orders. For cones with spacelike separated closures, the split property supplies a representation in which the first cone acts on one tensor factor and the second on another. Indeed insert a type I factor between the first cone and a slightly larger cone still spacelike to the second. In this representation the first switch acts only on the first system factor and probe, the second only on the second system factor and probe. Expanding as in Section 3 gives commutation of all system slices with each other and their adjoints. The conclusion is independent of the system basis by normal slicing.

For completeness, the argument for *arbitrary* spacelike separated compact supports does not require enclosing the two full supports in disjoint double cones. Factor each switch into small switches and inverses as follows. Choose a basis of future timelike linear time coordinates, for example \(t,t+\alpha x_j\) over all spatial coordinates with \(0<\alpha<1\). In one such coordinate use smooth real weights that sum to one. The future and past weights vanish respectively below and above two separated thresholds, with the middle weight supported near the cut. Split \(g=u+v+w\) with the future, middle, and past weights. The identity \(S[g]=S[u+v]S[v]^*S[v+w]\) replaces this support by its upper part, a central strip, and its lower part. At the midpoint of the current coordinate range use a transition strip of at most half that range, with the future and past weights vanishing on a smaller central strip. Each new support then has at most three quarters the old width in this coordinate. No other width increases. Finite iteration in all coordinates gives arbitrarily small supports, each contained in the original support. Perform the same procedure for \(h\). Compact spacelike separation now permits small surrounding cones with spacelike separated closures for every cross pair. The two orders of separation needed for each pair can already be obtained by spacelike affine planes after taking the neighborhoods sufficiently small, since every pair of original points is spacelike with a uniform compact margin.

Each entry of a product belongs to the von Neumann algebra generated by the entries of its factors, by matrix compression and strong convergence. Thus the small-switch result proves (16) for the original switches. The same fragmentation proves additivity of (17) under open covers. For a switch compactly supported in the union, use a Lebesgue number for that compact to make each factor supported in a single member of the cover.


### 6.4 Preserving the switches for general systems

Fix an exhaustion by nested bounded open diamonds \(D_r\), \(r=1,2,\dots\), with common center, every compact set lying in some \(D_r\). In any representation of the common tests let
\[
 W=\{S[g]_{ij}:g,i,j\}'',\qquad
 W_r=\{S[h]_{ij}:\mathrm{supp}(h)\perp D_r,\ i,j\}'',\qquad
 W_\infty=\bigcap_r W_r,
\]
where each generated algebra includes adjoints. All act on the multiplicity space \(E\). The following condition is necessary and sufficient for existence of a probe net for these operators
\[
                         W_\infty\subset Z(W).
 \tag{18}
\]
Necessity follows in any actual dilation because \(W_r\subset N(D_r)'\) by the spacelike switching condition. Thus \(W_\infty\subset N'\), and \(W\subset N\) by global membership.

For sufficiency put
\[
      N(O)=\bigvee_{\{r:\ \overline{D_r}\subset D(O)\}} W_r',
 \tag{19}
\]
using the scalars for an empty join and writing \(D(O)\) for causal development. This net is isotone. Spacelike separated regions have spacelike separated developments, since an inextendible causal curve through causally related points there would meet both regions. The diamonds have a common center, so at most one of two spacelike separated regions has any assigned generators. This proves microcausality. A switch spacelike to \(O\) is also spacelike to its development by the same curve argument. Its entries belong to each corresponding \(W_r\), giving precisely the required probe commutation. Every \(W_r'\) occurs in some bounded region, so the global algebra is
\[
             N=\bigvee_r W_r'=W_\infty'.
\]
Condition (18) gives \(W\subset N\), hence \(S[g]\in M\bar\otimes N\) for every switch. The state is the vector state from Section 6.2 restricted to \(N\). This construction respects equality of algebras for equal developments. It may have many scalar local algebras, which explains the importance of the stated microcausality hypothesis.

**Finite tests for (18).** Write \(a=p_{0i}s_gp_{j0}\) or its adjoint, a corner operator with unit \(p=p_{00}\). For each such \(a\), each pair of words \(u,v\), and each positive integer \(k\), choose an integer radius \(r(a,u,v,k)\). The meaning of the choice is that
\[
 \sup_{Y\in W_r,\ \|Y\|\le1}
     |\langle p u\Omega,[a,Y]\, p v\Omega\rangle|\le 2^{-k}
 \tag{20}
\]
on the corner space. If (18) holds, the suprema decrease to zero because the unit balls are nested ultraweakly compact sets and each displayed functional is ultraweakly continuous. This argument works in the given actual representation before taking moments. Conversely, in the cyclic representation of the tests, \(pu\Omega\) span a dense subspace of the corner. Thus (20) at the selected radii forces all elements of \(W_\infty\) to commute with all entries and their adjoints, giving (18).

To write (20) solely as finite constraints, use every noncommutative polynomial \(P\) with complex rational coefficients in the corner entries for \(h\) spacelike to \(D_r\) and their adjoints, with constant term a multiple of \(p\). Let \(B\) be the sum of the absolute real and imaginary parts of the coefficients, and set
\[
 \lambda=(1+B^2)^{-1},\quad \rho=1-\lambda,\qquad
 P_n=2\lambda P\sum_{j=0}^n[p-\lambda(p+P^*P)]^j .
\]
All the powers here use the corner unit. For each \(n\ge0\) impose
\[
                |L(u^*[a,P_n]v)|\le 2^{-k}+2\rho^{n+1}.
 \tag{21}
\]
These are scalar linear disk constraints on retained moments. Only the strengthened problem of keeping the given operators at all switches needs this additional test.

Indeed \(F(P)=2P(p+P^*P)^{-1}\) is a contraction by the scalar singular-value formula, and \(\|P_n-F(P)\|\le\rho^{n+1}\) by the geometric series. Thus (20) implies (21), since word vectors have norm at most one. Conversely (21) implies the corresponding bound \(2^{-k}\) for \(F(P)\) by taking \(n\) to infinity. These contractions are strong-star dense in the unit ball of \(W_r\). To see this, for a contraction \(Y\) in that ball put \(T=Y(p+\sqrt{p-Y^*Y})^{-1}\). Then \(\|T\|\le1\) and \(F(T)=Y\) by functional calculus. Kaplansky density and norm approximation by rational polynomials approximate \(T\) strong-star by uniformly bounded polynomials. The map \(F\) is strong-star continuous on bounded sets, for example by uniform polynomial approximation to the inverse on the relevant compact spectral interval. This proves (20) and completes the finite-constraint characterization without any extra algebra generators.

If \(H\) is nonseparable, replace the cutoffs in (15) by finite subsets of a given orthonormal basis and use dense lists of the required cardinality. The same compactness and matrix unit proof works, with finite-subset nets for strong limits. The construction does not impose a separate separability hypothesis on a hypothetical probe. If one requires a separable probe and \(H\) is separable, preselect a countable family of words and, for each word \(w\) and \(k\ge1\), a finite complex rational linear combination \(P(w,k)\) of those selected words. Add the linear inequalities \(L((w-P(w,k))^*(w-P(w,k)))\le 2^{-k}\). Make these choices before asking for every finite subsystem. They are necessary by separability of the actual cyclic subspace, using a countable multiplicity amplification for a normal state. They are sufficient because the resulting cyclic representation is separable and so is its corner \(E\). If joint unitaries are only required to act on the tensor-product Hilbert space, with no membership in the system global algebra, omit list 3. If no membership in a generated global probe algebra is required either, the common tests alone suffice in that weaker convention, using scalar local probe algebras.

## Scope and relation to earlier work

Simmons, Papageorgiou, Christodoulou and Brukner [1] discuss the causal switching axiom and causal Stinespring dilation. We use their smooth three-term identity (36). Their stronger requirement (38) also allows nonsmooth switches cut at the separating surface. The classical Bell obstruction to realizability in the related Fewster–Verch setting appears in Mandrysch, Simmons and Navascués [2]. The earlier PC-010696 contribution #3044 already gave a moment reformulation with unknown probe generators, tightness and global approximation constraints, as well as a PR bound. The general compactness argument in Section 6 uses that basic approach. The cutoff construction removes the independent probe alphabet and its approximation conditions. If every switch must remain fixed, (16) gives an additive construction for split, dual systems and (18) gives the general test. On the class (4), feasibility in Sections 6.1–6.2 is equivalent to passing every level of the much smaller hierarchy in Section 1, by (11). Section 5 gives direct decisions including a single finite SDP for the entire unbiased binary family. The general criterion has no claimed effective stopping rule. The principal explicit result is the reversible encoding (11) for arbitrary finite quantum channels, with a probe-free hierarchy for its image. It uses the full Minkowski field and one prescribed bounded region, with no requirement to construct an interacting Fewster–Verch net.

The extension from one to arbitrary spatial dimension and the converse for past-support non-increase in Sections 2 and 4 were obtained in the independent review of this construction. The commuting-correlation reduction in Section 5 is included to delimit algorithms. The two finite-register swaps in the proof of (7) are mathematical pre- and post-processing used to test an arbitrary implementation. They are not assumed to be allowed switches. The physical switching construction instead uses the field pulses (9) and local operation (10).

## References

1. R. Simmons, M. Papageorgiou, M. Christodoulou and Č. Brukner, *Factorisation conditions and causality for local measurements in QFT*, arXiv:2511.21644, especially Sections III, VI and VII.
2. J. Mandrysch, R. Simmons and M. Navascués, *Causality and realizability of local operations in quantum field theory*, arXiv:2607.12976.
3. I. Jubb, *Causal state updates in real scalar quantum field theory*, arXiv:2106.09027.
4. W. Slofstra, *Tsirelson's problem and an embedding theorem for groups arising from non-local games*, arXiv:1606.03140, Corollary 3.3.
5. R. Cleve, L. Liu and W. Slofstra, *Perfect commuting-operator strategies for linear system games*, arXiv:1606.02278, Theorem 4.
6. I. G. Todorov and L. Turowska, *Quantum no-signalling correlations and non-local games*, arXiv:2009.07016, Section 4.1.
7. R. Cleve, P. Høyer, B. Toner and J. Watrous, *Consequences and limits of nonlocal strategies*, arXiv:quant-ph/0404076, Theorem 4.
