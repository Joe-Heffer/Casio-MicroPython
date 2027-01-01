# Seeing modular forms

This page explains the pictures drawn by the [modular_forms](../programs/modular_forms/README.md) program.

## What a modular form is

Take a point τ in the upper half-plane, the complex numbers with positive imaginary part. Two moves generate the *modular group*:

* T: τ → τ + 1
* S: τ → −1/τ

A modular form of weight k is a smooth (holomorphic) function f that stays bounded as τ goes to i∞ and obeys

* f(τ + 1) = f(τ)
* f(−1/τ) = τ^k f(τ)

Its values on one small region therefore fix its values everywhere. That region is the *fundamental domain*: the points with real part between −½ and ½ that lie outside the circle of radius 1.

## The functions

Each has a series in q = e^(2πiτ).

| Name | Weight | Series begins | Zeros |
|---|---|---|---|
| Eisenstein E4 | 4 | 1 + 240q + 2160q² + … | At ρ = e^(2πi/3) and its copies |
| Eisenstein E6 | 6 | 1 − 504q − 16632q² − … | At i and its copies |
| Discriminant Δ | 12 | q − 24q² + 252q³ − … | None in the half-plane; it vanishes at i∞ |
| j = E4³/Δ | 0 | 1/q + 744 + 196884q + … | At ρ and its copies |

The function j is unchanged by both moves. It has a pole at i∞, so it is called a modular function rather than a modular form. The coefficients of Δ are Ramanujan’s τ(n). The coefficient 196884 in j is one more than 196883, the dimension of the smallest non-trivial representation of the Monster group, which is where “monstrous moonshine” began.

## The views

### Half-plane

The real axis runs along the bottom and covers −1.5 to 1.5, so you see three copies side by side. Detail piles up towards the real axis without end.

![j on the half-plane](../programs/modular_forms/screenshots/half-plane.png)

### Poincaré disc

The map τ = i(1 + w)/(1 − w) folds the whole half-plane into a disc. The centre is τ = i and the top is i∞. In hyperbolic geometry, all the copies of the fundamental domain are the same size.

![Delta on the disc](../programs/modular_forms/screenshots/disc.png)

### q-disc

Each point of the disc is a value of q. The centre corresponds to i∞ and positive real q points up. The shift τ → τ + 1 is already built in, so one turn round the disc is one period. The edge of the disc is the real axis of τ, and the functions cannot be continued past it.

## The colourings

### Phase

The hue is the angle of the complex number f(τ), with red for positive real values. The brightness jumps each time |f| doubles, which draws contour lines. All the hues meet at a zero or a pole. Going once round a zero of order n passes through the colour wheel n times.

### Invariant height

|f| changes under S, but y^(k/2) |f(τ)| does not, where y is the imaginary part of τ. This style maps the logarithm of that quantity from dark to light. The pattern repeats exactly in every copy of the fundamental domain, and zeros show as dark spots.

![The invariant height of E4](../programs/modular_forms/screenshots/height.png)

### Tiles

The tiles choice draws no function. It cuts each copy of the fundamental domain into its left and right halves, one dark and one light. The tint changes with the number of S moves needed to bring the point home.

![The tiling of the disc](../programs/modular_forms/screenshots/tiles.png)

## How the program computes them

Summing the series near the real axis is hopeless on a calculator, because |q| is close to 1 and thousands of terms are needed. Instead the program:

1. Shifts τ so that its real part lies between −½ and ½.
2. If |τ| < 1, replaces τ with −1/τ, remembers the factor τ^(−k), and returns to step 1.
3. In the fundamental domain, |q| is at most e^(−π√3), about 0.0043, so four or five terms of the series are enough.
4. Applies the remembered factors.

It stores the logarithm of the size and the angle separately. These are all the colours need, and very large or very small values cannot overflow.

All four series have real coefficients, so f at −τ̄ (the mirror image in the imaginary axis) is the complex conjugate of f(τ). The program works out the left half of the screen and mirrors it, which halves the run time.
