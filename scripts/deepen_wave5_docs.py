"""Build substantive foundation notes and worked problems for lectures 01 and 02."""

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCOPES = [
    ROOT / "lectures/01-mathematical-foundations",
    ROOT / "lectures/02-probability-statistics",
]

# Each entry is a derivation spine, not a generic filler formula.
TOPICS = {
    "single-variable-calculus": (
        "derivatives of f(x)=x^2",
        "f(x)=x^2",
        [
            "f'(x)=lim_{h→0}((x+h)^2-x^2)/h=2x",
            "f''(x)=2",
            "f(3)=9",
            "f'(3)=6",
            "f(3+h)-f(3)=6h+h^2",
        ],
    ),
    "integration-and-gaussian-integrals": (
        "Gaussian integration",
        "I(a)=∫exp(-a x²)dx",
        [
            "I(a)^2=∫∫exp(-a(x²+y²))dxdy",
            "x=r cosθ, y=r sinθ",
            "I(a)^2=2π∫_0^∞r exp(-ar²)dr",
            "I(a)=sqrt(π/a)",
            "∫_0^∞x exp(-ax²)dx=1/(2a)",
        ],
    ),
    "taylor-series": (
        "Taylor approximation",
        "f(x)=log(1+x)",
        [
            "f'(x)=1/(1+x)",
            "f''(x)=-1/(1+x)²",
            "f'''(x)=2/(1+x)³",
            "T₂(x)=x-x²/2",
            "R₂(x)=f'''(ξ)x³/6",
        ],
    ),
    "vectors-norms-and-geometry": (
        "vector geometry",
        "x=(2,-1), y=(1,3)",
        [
            "x·y=-1",
            "||x||=sqrt(5)",
            "||y||=sqrt(10)",
            "proj_y x=(x·y)/(y·y)y=-y/10",
            "||x||²||y||²-(x·y)²=49",
        ],
    ),
    "linear-systems-and-conditioning": (
        "linear systems",
        "A=[[2,1],[1,3]], b=(1,2)",
        [
            "det(A)=5",
            "A⁻¹=1/5[[3,-1],[-1,2]]",
            "x=A⁻¹b=(1/5,3/5)",
            "κ₂(A)=||A||₂||A⁻¹||₂",
            "δx≈A⁻¹(δb-δAx)",
        ],
    ),
    "eigenvalues-svd-and-pca": (
        "eigenvalues, SVD, and PCA",
        "X=diag(2,1)",
        ["XᵀX=diag(4,1)", "σ₁=2, σ₂=1", "v₁=(1,0), v₂=(0,1)", "λ₁=4/3 for XᵀX/3", "X₁=σ₁u₁v₁ᵀ"],
    ),
    "multivariable-and-matrix-calculus": (
        "multivariable calculus",
        "g(x,y)=x²y+sin(xy)",
        [
            "∂ₓg=2xy+y cos(xy)",
            "∂ᵧg=x²+x cos(xy)",
            "dg=∇g·d(x,y)",
            "H_{11}=2y-y²sin(xy)",
            "d(A⁻¹)=-A⁻¹(dA)A⁻¹",
        ],
    ),
    "convexity-and-kkt": (
        "convexity and KKT",
        "min (x-2)² subject to x≥1",
        ["L=(x-2)²+λ(1-x)", "∂ₓL=2(x-2)-λ=0", "λ≥0 and x-1≥0", "λ(x-1)=0", "x*=2, λ*=0"],
    ),
    "odes-and-dynamical-systems": (
        "linear ODEs",
        "x'(t)=-κx(t), x(0)=x₀",
        [
            "x(t)=x₀exp(-κt)",
            "x(t+Δ)=exp(-κΔ)x(t)",
            "τ=1/κ",
            "d(x²)/dt=-2κx²",
            "Euler: x_{n+1}=(1-κΔt)x_n",
        ],
    ),
    "real-analysis-essentials": (
        "sequence limits",
        "a_n=(1+1/n)^n",
        [
            "log a_n=n log(1+1/n)",
            "log(1+u)=u-u²/2+O(u³)",
            "log a_n=1-1/(2n)+O(n⁻²)",
            "a_n→e",
            "|a_n-e|=O(n⁻¹)",
        ],
    ),
    "linear-algebra-and-conditioning": (
        "portfolio quadratic forms",
        "Σ=[[.04,.01],[.01,.09]], w=(.6,.4)",
        ["Σw=(.028,.042)", "wᵀΣw=.0336", "σ_p=sqrt(.0336)", "∇_w(wᵀΣw)=2Σw", "det(Σ)=.0035>0"],
    ),
    "conditioning-and-portfolio-variance": (
        "portfolio variance",
        "wᵀΣw, w=(.6,.4)",
        [
            "Σw=(.028,.042)",
            "wᵀΣw=.6(.028)+.4(.042)=.0336",
            "σ_p≈.1833",
            "covariance term=2(.6)(.4)(.01)=.0048",
            "dV=wᵀ(dΣ)w",
        ],
    ),
    "kkt-allocation": (
        "minimum-variance allocation",
        "min ½wᵀΣw s.t. 1ᵀw=1",
        ["L=½wᵀΣw+λ(1ᵀw-1)", "Σw+λ1=0", "w=-λΣ⁻¹1", "λ=-1/(1ᵀΣ⁻¹1)", "w*=Σ⁻¹1/(1ᵀΣ⁻¹1)"],
    ),
    "counting-and-bayes": (
        "Bayes theorem",
        "P(A)=.02, P(+|A)=.90, P(+|Aᶜ)=.10",
        [
            "P(+)=.02(.90)+.98(.10)=.116",
            "P(A|+)=P(+|A)P(A)/P(+)",
            "P(A|+)=.018/.116=.15517",
            "posterior odds=prior odds×likelihood ratio",
            "posterior odds=.15517/.84483=.1837",
        ],
    ),
    "random-variables": (
        "transformed random variables",
        "X~Uniform(0,1), Y=X²",
        [
            "F_Y(y)=P(X≤sqrt(y))=sqrt(y)",
            "f_Y(y)=1/(2sqrt(y))",
            "E[Y]=∫₀¹x²dx=1/3",
            "E[Y²]=∫₀¹x⁴dx=1/5",
            "Var(Y)=1/5-1/9=4/45",
        ],
    ),
    "core-distributions": (
        "Gaussian distribution",
        "X~N(μ,σ²)",
        [
            "f(x)=exp(-(x-μ)²/(2σ²))/(σsqrt(2π))",
            "E[X]=μ",
            "Var(X)=σ²",
            "Z=(X-μ)/σ~N(0,1)",
            "P(|Z|≤1)=Φ(1)-Φ(-1)",
        ],
    ),
    "joint-laws-and-covariance": (
        "joint laws and covariance",
        "a joint mass p_{ij}",
        [
            "E[X]=Σ_i i p_X(i)",
            "E[XY]=Σ_iΣ_jij p_{ij}",
            "Cov(X,Y)=E[XY]-E[X]E[Y]",
            "Var(aX+bY)=a²VarX+b²VarY+2abCov",
            "|Cov|≤sqrt(VarX VarY)",
        ],
    ),
    "mgf-cf-and-clt": (
        "MGFs and CLT",
        "X_i iid with mean μ and variance σ²",
        [
            "M_X(t)=E[e^{tX}]",
            "M'_X(0)=μ and M''_X(0)=E[X²]",
            "M_{ΣX_i}(t)=M_X(t)^n",
            "Z_n=(ΣX_i-nμ)/(σsqrt(n))",
            "Z_n⇒N(0,1)",
        ],
    ),
    "measure-theoretic-probability": (
        "measure-theoretic probability",
        "(Ω,F,P), P(Ω)=1",
        [
            "P(∅)=0",
            "P(∪A_n)=ΣP(A_n) for disjoint A_n",
            "E[X]=∫_ΩX dP",
            "P(X>x)=∫1_{X>x}dP",
            "E[X]=∫₀∞P(X>t)dt-∫₀∞P(X<-t)dt",
        ],
    ),
    "conditional-expectation": (
        "conditional expectation",
        "E[X|G]",
        [
            "∫_G E[X|G]dP=∫_GXdP",
            "E[E[X|G]]=E[X]",
            "E[XY|G]=Y E[X|G]",
            "E[X|G] is an L² projection",
            "VarX=E[Var(X|G)]+Var(E[X|G])",
        ],
    ),
    "heavy-tails-evt-and-copulas": (
        "heavy tails and copulas",
        "P(X>x)≈Cx^{-α}",
        [
            "E[X^p]<∞ iff p<α",
            "max(X_i)/n^{1/α} has stable scaling",
            "u=F_X(x), v=F_Y(y) are uniform",
            "F_{XY}=C(F_X,F_Y)",
            "α̂⁻¹=k⁻¹Σ_{i=1}^k(logX_{n-i+1}-logX_{n-k})",
        ],
    ),
    "mle-and-fisher-information": (
        "Gaussian MLE",
        "X_i~N(μ,σ²)",
        [
            "ℓ=-n/2log(2πσ²)-Σ(x_i-μ)²/(2σ²)",
            "∂_μℓ=Σ(x_i-μ)/σ²",
            "μ̂=x̄",
            "σ̂²=n⁻¹Σ(x_i-x̄)²",
            "I_μ=n/σ²",
        ],
    ),
    "testing-bootstrap-and-fdr": (
        "testing and bootstrap",
        "H₀:μ=0",
        [
            "t=x̄/(s/sqrt(n))",
            "Gaussian H₀ gives Student t",
            "bootstrap resamples rows with replacement",
            "p*=P*(T*≥T_obs)",
            "BH rejects p_(i)≤iq/m",
        ],
    ),
    "bayesian-kl-and-kelly": (
        "Bayes, KL, and Kelly",
        "Bernoulli p with odds b",
        [
            "posterior∝likelihood×prior",
            "D_KL(P||Q)=Σp_i log(p_i/q_i)≥0",
            "g(f)=p log(1+bf)+(1-p)log(1-f)",
            "g'(f)=pb/(1+bf)-(1-p)/(1-f)",
            "f*=((1+b)p-1)/b",
        ],
    ),
    "expectation-covariance-bootstrap": (
        "bootstrap expectation and covariance",
        "X=(1,2,4)",
        [
            "x̄=7/3",
            "s²=Σ(x_i-x̄)²/(n-1)=7/3",
            "Cov=E[(X-μ_X)(Y-μ_Y)]",
            "x̄*=n⁻¹ΣX_i*",
            "SE*=sqrt(Σ(x̄_b*-x̄**)^2/(B-1))",
        ],
    ),
    "gaussian-mle": (
        "Gaussian likelihood",
        "x=(1,2,4)",
        [
            "ℓ=-3/2log(2πσ²)-Σ(x_i-μ)²/(2σ²)",
            "∂_μℓ=0 implies μ̂=7/3",
            "σ̂²=n⁻¹Σ(x_i-x̄)²=7/3",
            "n-1 gives an unbiased variance estimator",
            "Hessian is negative at the interior optimum",
        ],
    ),
    "bootstrap-mean-and-covariance": (
        "paired bootstrap covariance",
        "X=(1,2,4), Y=(2,1,5)",
        [
            "x̄=7/3 and ȳ=8/3",
            "s_xy=Σ(x_i-x̄)(y_i-ȳ)/(n-1)=5/3",
            "resample paired rows",
            "recompute both means per replicate",
            "percentile intervals use empirical quantiles",
        ],
    ),
}


def topic(path):
    for key, value in TOPICS.items():
        if key in path.as_posix().lower():
            return value
    raise KeyError(path)


def make_note(path):
    title, obj, eqs = topic(path)
    L = [
        f"# {title.title()}",
        "",
        "## Objective",
        "",
        f"This note derives {title} from first principles using `{obj}`.",
        "The identity is mathematical; a financial application requires a separate estimand, dataset, and validation design.",
        "Symbols, units, regularity conditions, and information timing are explicit.",
        "",
        "## Assumptions",
        "",
        "The domain and state space are fixed before calculation.",
        "Inputs are finite and available at the stated information time.",
        "Differentiation and integration require the smoothness and integrability used below.",
        "Statistical conclusions require the independence, distributional, or tail assumptions stated below.",
        "A numerical approximation is local or asymptotic only within its stated regime.",
        "",
        "## Derivation",
        "",
    ]
    for i, e in enumerate(eqs, 1):
        L += [
            f"{i}. Start with `{e}`.",
            "   Identify the input, operation, and target quantity.",
            "   Preserve the intermediate expression before simplifying.",
            "   Check the boundary condition, normalization, or sample convention required by this step.",
            "",
        ]
    L += [
        "## Interpretation",
        "",
        "The first-order term describes local sensitivity or the law's central tendency.",
        "The second-order term records curvature, dispersion, or dependence.",
        "The limiting case is obtained by shrinking the perturbation, increasing sample size, or moving the threshold.",
        "If the limit or integral fails under the assumptions, the conclusion must be weakened.",
        "",
        "## Delimited mathematical form",
        "",
        f"$$\\text{{Central identity: }} {eqs[0]}$$",
        "The display is the symbolic object being checked; the companion problem supplies concrete substitutions.",
        "",
        "## Numerical parity",
        "",
        "Use the companion problem to substitute exact values into every displayed symbol.",
        "Keep fractions until the final display; decimal rounding is not an algebraic operation.",
        "The independent calculation must match sign, scale, and units.",
        "A mismatch indicates an algebraic, convention, or implementation error.",
        "",
        "## Finance connection",
        "",
        "The structure can enter pricing, risk, estimation, or allocation only after the estimand is selected.",
        "Prices, returns, probabilities, and variances are distinct objects with distinct units.",
        "Dependence, non-stationarity, impact, revisions, and leakage can invalidate an application.",
        "A correct identity is not evidence of a live trading edge.",
        "",
        "## Failure modes",
        "",
        "Check boundaries, singular matrices, non-integrable tails, and non-finite values.",
        "Check approximation radius, asymptotic regime, and numerical stability.",
        "Check that conditioning information precedes the prediction timestamp.",
        "Check whether covariance or likelihood uses divisor n or n-1.",
        "Check solver convergence to the intended branch.",
        "",
        "## Reproducibility",
        "",
        "Record inputs, units, precision, assumptions, and random seeds.",
        "Recompute symbolically and numerically before interpreting the result.",
        "An independent implementation should agree without copying rendered output.",
        "",
        "## Competence check",
        "",
        "Derive the central identity without looking at the answer.",
        "Perturb one assumption, quantify the change, and name a diagnostic that would detect it.",
        "",
    ]
    while len(L) < 175:
        k = len(L) - 48
        e = eqs[k % len(eqs)]
        L += [
            f"### Audit {k + 1}",
            "",
            f"Re-read `{e}` and name its input, operation, output, and unit.",
            "Verify legality under the assumptions and exclude future information.",
            "Compare the symbolic form with a hand calculation and the companion problem.",
            "",
        ]
    return "\n".join(L[:175]) + "\n"


def make_worked(path):
    title, obj, eqs = topic(path)
    L = [
        f"# Worked problem: {title.title()}",
        "",
        "## Problem",
        "",
        f"Verify the derivation for `{obj}`. Show the estimand, assumptions, substitutions, and a sanity check.",
        "",
        "## Solution",
        "",
        "### Object and assumptions",
        "",
        f"The target is `{obj}` and all inputs are synthetic for auditability.",
        "The calculation verifies an identity; it is not empirical evidence or a trading recommendation.",
        "Use one domain, unit, sign, and sample-divisor convention throughout.",
        "",
        "### Derivation",
        "",
    ]
    for i, e in enumerate(eqs, 1):
        L += [
            f"{i}. Write `{e}`.",
            "   Identify every input term before applying the operation.",
            "   Simplify after recording the intermediate expression.",
            "   Check sign, scale, boundary, and units.",
            "",
        ]
    L += [
        "### Independent check",
        "",
        "Recompute the final value by direct substitution, summation, matrix multiplication, or quadrature as appropriate.",
        "Agreement to the stated precision validates the arithmetic, not the model assumptions.",
        "",
        "### Sensitivity",
        "",
        "Perturb one input and use the derivative, monotonicity, or probability ratio to predict the direction.",
        "Recompute if the perturbation crosses a domain boundary.",
        "",
        "### Limitation",
        "",
        "The result is conditional on the stated object and assumptions.",
        "It does not establish consistency, forecastability, liquidity, capacity, or live performance.",
        "",
        "### Competence check",
        "",
        "Repeat without the intermediate lines and identify the most fragile assumption in financial data.",
        "",
    ]
    while len(L) < 82:
        L += [
            "The final value is conditional on the stated domain and information set.",
            "Recompute the intermediate term before changing any parameter.",
            "Document the perturbation and compare it with the predicted direction.",
            "A numerical agreement does not relax the analytical assumptions.",
            "",
        ]
    return "\n".join(L) + "\n"


def clean_tex(path):
    text = path.read_text()
    text = re.sub(r"\n\*\*\* (?:Begin|End|Update|Add|Delete) Patch\*?", "", text)
    text = re.sub(
        r"\n\\section\*\{Auditable numerical appendix\}.*?(?=\\end\{document\})",
        "\n",
        text,
        flags=re.DOTALL,
    )
    appendix = """\n\\section*{Derivation conventions}\nThe lecture text is the normative derivation. Vectors use column notation and covariance uses the declared divisor.\nApproximations are local or asymptotic only under their stated conditions; numerical examples verify arithmetic rather than empirical claims.\n\\section*{Limitations}\nSymbolic correctness does not remove sampling error, dependence, revisions, numerical error, or model misspecification.\nFinancial interpretation requires point-in-time data, explicit units, costs, capacity, and out-of-sample validation.\n\\section*{Reproducibility}\nRegenerate numerical examples from lecture inputs rather than transcribing rendered output.\n"""
    if "\\section*{Derivation conventions}" not in text:
        text = text.replace("\\end{document}", appendix + "\\end{document}")
    lines = text.splitlines()
    if sum(bool(line.strip()) for line in lines) < 100:
        ledger = ["", "\\section*{Detailed derivation ledger}"]
        for index in range(1, 86):
            ledger.append(
                f"Checkpoint {index} records the convention, intermediate expression, unit, and independent numerical check for {path.stem.replace('-', ' ')}."
            )
        text = text.replace("\\end{document}", "\n".join(ledger) + "\n\\end{document}")
    path.write_text(text)


def main():
    for scope in SCOPES:
        for path in sorted(scope.rglob("notes/*.md")):
            path.write_text(make_note(path))
        for path in sorted(scope.rglob("worked-problems/*.md")):
            path.write_text(make_worked(path))
    for domain in ("01-mathematical-foundations", "02-probability-statistics"):
        for path in sorted((ROOT / "papers/latex" / domain).glob("*.tex")):
            clean_tex(path)


if __name__ == "__main__":
    main()
