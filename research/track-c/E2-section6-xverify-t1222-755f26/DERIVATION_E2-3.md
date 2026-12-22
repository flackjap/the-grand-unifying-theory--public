# Independent V2 and V3

**MODEL_ASSUMPTION** — Read executable statements of sim/e2_poisson_causal_network.cpp:229–257,267–276 as continuous iid draws, ignoring generator quantization. With $\rho=1$, $N=576$, $L=24$, $e=.08$, use positive depths $a=-u,b=-v$ uniform on the square, apex zero. Thus $(t,x)=-(a+b,a-b)/\sqrt2$. The comment's mass .25 is superseded by .12 in code. The boosted field changes phase on the same square.

**DERIVATION V2** — By line 245, conditional on one depth pair each other point counts iff its two depths are smaller. Thus $p=ab/L^2$, $n\sim{\rm Bin}(M=N-1,p)$. For fixed n, independently marking intervening points with probability e gives probabilities of 0,1,2 marks weighted by $(1,-2,1)$ equal in sum to lines 248–250
$$
(1-e)^n[1-2ne/(1-e)+n(n-1)e^2/(2(1-e)^2)].
$$
Each other point is both inside and marked with probability ep independently. The same weighted probabilities therefore average to
$$
H=q^M-2Mep\,q^{M-1}+\tfrac12 M(M-1)(ep)^2 q^{M-2},\quad q=1-ep .
$$
By linearity (no independence of summands required), lines 241,253,257 give
$$
E B=4e\rho[-\phi(0)/2+e(N/L^2)\int_0^L\int_0^L H\phi(t,x)\,da\,db].
$$
On unit depths the integral gains $L^2$, yielding the factor N used by tensor Simpson. The MC instead uses the fixed-n kernel (M=n,p=1) after sorting and counting strict predecessors in depth.

**DERIVATION V3** — With signature $(-,+)$, $\Box=-\partial_t^2+\partial_x^2$. The quadratic $ab=(t^2-x^2)/2$ gives $-1-1=-2$. For $\cos(At-Bx)$ the apex value after differentiation is $A^2-B^2$. Thus (.20,.20) gives zero, (.12,0) gives .0144 and $(.12\gamma,.12\gamma\beta)$ gives $.0144\gamma^2(1-\beta^2)=.0144$ for $\beta=.8$. The last cosine is even in $.12(a/3+3b)/\sqrt2$. All four match the requested tuple.
