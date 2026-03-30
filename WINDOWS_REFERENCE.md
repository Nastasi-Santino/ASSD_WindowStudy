# Window Functions Reference - From Harris (1978) Paper

## Complete Window Guide

This document provides detailed information about each window function implemented in this tool, based on the Harris paper.

### TABLE OF CONTENTS

1. Classic Windows
2. Optimized Windows
3. Specialized Windows
4. Window Selection Guide
5. Mathematical Foundations

---

## 1. CLASSIC WINDOWS

### Rectangle (Dirichlet) Window

**Definition:**
```
w(n) = 1.0,  n = 0, 1, ..., N-1
```

**Characteristics:**
- Highest Sidelobe: -13 dB
- ENBW: 1.00 bins (best)
- Processing Loss: 3.92 dB

**When to Use:**
- Single tone detection when signal aligns with DFT bins
- When frequency resolution is critical
- Energy detection applications

**When NOT to Use:**
- Multi-tone with different amplitudes
- Detecting signals between DFT bins
- General-purpose analysis

**Trade-offs:**
- ✓ Excellent frequency resolution (narrowest main lobe)
- ✓ No processing loss
- ✗ Very high sidelobes (-13 dB) cause spectral leakage
- ✗ Poor at detecting weak signals near strong signals

---

### Triangle (Bartlett) Window

**Definition:**
```
w(n) = 1 - |n| / (N/2),  n = -N/2, ..., N/2
```

**Characteristics:**
- Highest Sidelobe: -27 dB
- ENBW: 1.33 bins
- Processing Loss: 3.07 dB

**When to Use:**
- General-purpose analyses
- When you need somewhat better sidelobe suppression than rectangle
- Moderate spectral resolution needs

**Trade-offs:**
- ✓ Better sidelobe suppression (-27 dB is a big improvement)
- ✓ Still decent frequency resolution
- ✗ Only partial solution to spectral leakage
- ✗ Sidelobe fall-off is still slow (-12 dB/octave)

**Note:** Convolution of two rectangle windows = squared Dirichlet kernel

---

### Hann (Hanning) Window

**Definition:**
```
w(n) = sin²(πn/(N-1)),  n = 0, 1, ..., N-1
OR equivalently:
w(n) = 0.5 - 0.5 cos(2πn/(N-1))
```

**Characteristics:**
- Highest Sidelobe: -32 dB
- ENBW: 1.50 bins
- Processing Loss: 3.18 dB
- **Continuous with continuous 1st derivative**

**When to Use:**
- **HIGHLY RECOMMENDED for most applications**
- General spectral analysis
- Good compromise between resolution and sidelobe suppression
- When you're unsure which window to use

**Trade-offs:**
- ✓ Excellent general-purpose window
- ✓ Smooth tapering reduces spectral leakage significantly
- ✓ Fast sidelobe fall-off (-18 dB/octave)
- ✓ Nearly optimal for general use
- ✗ Main lobe slightly wider than Rectangle

**Harris's View:** "Nearly optimal for general use" - one of his top recommendations

---

### Hamming Window

**Definition:**
```
w(n) = 0.54 - 0.46 cos(2πn/(N-1))
```

**Characteristics:**
- Highest Sidelobe: -43 dB (excellent!)
- ENBW: 1.36 bins
- Processing Loss: 3.10 dB
- **Discontinuous at boundaries**

**When to Use:**
- Multi-tone detection with moderate amplitude differences
- Situations where you specifically need the -43 dB first sidelobe
- When slight discontinuity at boundaries is acceptable

**Advantages over Hann:**
- ✓ Much lower first sidelobe (-43 dB vs -32 dB)
- ✓ Constant-level sidelobe structure (easier analysis)

**Disadvantages vs Hann:**
- ✗ Discontinuity at boundary causes 1/ω fall-off (vs 1/ω³)
- ✗ Overall performance barely better than Hann despite more complexity

**Historical Note:** One of the oldest windowing functions; invented for antenna design ratios, not DFT

---

### Blackman Window

**Definition:**
```
w(n) = 0.42 - 0.50 cos(2πn/(N-1)) + 0.08 cos(4πn/(N-1))
```

**Characteristics:**
- Highest Sidelobe: -58 dB
- ENBW: 1.73 bins
- Processing Loss: 3.47 dB
- **Continuous with continuous 1st, 2nd, and 3rd derivatives**

**When to Use:**
- Detecting weak signals near strong signals
- Multi-tone detection with very different amplitudes
- When spectral leakage must be minimized
- Applications requiring very low sidelobe levels

**Key Advantage:**
- Exceptional sidelobe suppression: -58 dB!

**Cost:**
- ✗ Widest main lobe among classic windows
- ✗ Highest processing loss
- ✗ Higher ENBW (more noise accumulation)

**Best For:** Multi-tone detection with large amplitude differences (Harris Section VI-A example)

---

## 2. OPTIMIZED WINDOWS (Blackman-Harris Family)

These windows are mathematically optimized for minimum sidelobe levels or other criteria.

### Blackman-Harris 3-term (-67 dB)

**Definition:**
```
w(n) = a₀ - a₁ cos(2πn/(N-1)) + a₂ cos(4πn/(N-1))
where: a₀=0.42323, a₁=0.49755, a₂=0.07922
```

**Characteristics:**
- Highest Sidelobe: -67 dB (extreme!)
- ENBW: 1.71 bins
- 3dB Bandwidth: 1.66 bins
- Processing Loss: 3.45 dB

**When to Use:**
- Ultra-sensitive multi-tone detection
- Detecting signals 60+ dB weaker than nearby strong signals
- High-dynamic-range spectral analysis
- Applications where sidelobe leakage must be absolute minimum

**Optimization:**
- Harris optimized coefficients to place zeros at 3.5 and 4.5 bins
- Result: Even lower sidelobes than -60 dB

**Trade-off:**
- ✗ Significant main lobe broadening
- ✗ Highest processing loss in BH family
- ✓ But exceptional for extreme dynamic range applications

---

### Blackman-Harris 4-term (-92 dB)

**Definition:**
```
w(n) = a₀ - a₁ cos(2πn/(N-1)) + a₂ cos(4πn/(N-1)) - a₃ cos(6πn/(N-1))
where: a₀=0.35875, a₁=0.48829, a₂=0.14128, a₃=0.01168
```

**Characteristics:**
- Highest Sidelobe: **-92 dB** (extreme!)
- ENBW: 2.00 bins
- Processing Loss: 3.85 dB

**When to Use:**
- Extreme dynamic range requirements
- Detecting signals 90+ dB weaker than nearby strong signals
- Critical aerospace/military applications
- When sidelobe leakage is absolutely unacceptable

**Note:** This is the theoretical minimum for 4-term window

**Cost:**
- ✗ Very wide main lobe
- ✗ Very high processing loss (3.85 dB)
- ✗ Only justified for extreme applications

---

### Blackman-Harris 4-term (-74 dB)

**Definition:**
Similar to above but with different coefficients:
```
a₀=0.40217, a₁=0.49703, a₂=0.09392, a₃=0.00183
```

**Characteristics:**
- Highest Sidelobe: -74 dB
- ENBW: 1.79 bins
- Processing Loss: 3.56 dB

**When to Use:**
- **Practical compromise** between -67 dB and -92 dB versions
- Good balance of sidelobe suppression and spectral resolution
- Recommended for most multi-tone applications
- Harris's recommended choice for practical applications

**Why This One?**
- Better spectral resolution than -92 dB version
- Lower ENBW than -92 dB version
- Still exceptional sidelobe suppression
- Only 5 dB worse sidelobes but significantly better resolution

---

## 3. OPTIMIZED WINDOWS (Other Families)

### Kaiser-Bessel Window (α = 2.0, 3.0, 3.5)

**Definition:**
```
w(n) = I₀(α√(1-(2n/(N-1)-1)²)) / I₀(α)
where: I₀ is modified Bessel function of first kind, order zero
```

**Characteristics (α = 3.0):**
- Highest Sidelobe: -69 dB
- ENBW: 1.80 bins
- Processing Loss: 3.56 dB
- **Continuously adjustable via α parameter**

**Advantages:**
- ✓ Parametrizable control of sidelobe level
- ✓ Derived from prolate-spheroidal wave functions (theoretical optimality)
- ✓ Excellent performance characteristics
- ✓ Harris's PRIMARY RECOMMENDATION

**Use Cases:**
- When you need trade-off control between resolution and sidelobes
- Designing custom spectral analysis systems
- Avoiding fixed window choices

**Harris's Recommendation:** "My preference is the Kaiser-Bessel window"

**Why Kaiser-Bessel over Dolph-Chebyshev:**
- Smooth interpolation between parameters (not quantized)
- Coefficient errors don't catastrophically affect performance
- Better for fixed-point arithmetic implementations

---

### Dolph-Chebyshev Window (α = 2.5, 3.0, 3.5, 4.0)

**Definition:**
```
Uses Chebyshev polynomials to achieve uniform ripple
Mathematical form: Inverse DFT of sampled Chebyshev response
```

**Characteristics (α = 3.0, -60 dB):**
- Highest Sidelobe: -60 dB
- Sidelobe Fall-off: 0 dB/octave (constant magnitude!)
- ENBW: 1.73 bins
- Processing Loss: 3.23 dB

**Key Feature:**
- ✓ ALL sidelobes have UNIFORM magnitude (ripple structure)
- ✓ Minimum main-lobe width for given sidelobe level

**Disadvantages:**
- ✗ Uniform ripple sidelobes can reinforce via coherent addition
- ✗ Extremely sensitive to coefficient errors
- ✗ Fixed-point arithmetic can cause failure
- ✗ Sharp response makes frequency measurement less intuitive

**Harris's Note:** "While appearing theoretically optimal, coherent addition of constant sidelobes detracts from practical performance"

**Verdict:** Kaiser-Bessel generally better for practical use

---

### Gaussian Window (σ = 2.5, 3.0, 3.5)

**Definition:**
```
w(n) = exp(-0.5((n-(N-1)/2)/(σ(N-1)/2))²)
```

**Characteristics (σ = 3.0):**
- Highest Sidelobe: -55 dB
- ENBW: 1.64 bins
- Processing Loss: 3.40 dB

**Special Property:**
- **Minimum uncertainty principle:** Narrowest time-bandwidth product

**When to Use:**
- Time-frequency analysis (spectrograms)
- Wavelet analysis applications
- When smooth time and frequency localization needed
- Mathematical/theoretical applications

**Advantage:**
- ✓ Optimal for joint time-frequency analysis
- ✓ Smooth Gaussian profile

**Disadvantage:**
- ✗ Tails are infinite (must truncate)
- ✗ Not specifically optimized for spectral analysis

---

## 4. SPECIALIZED WINDOWS

### Tukey (Cosine-Tapered) Window

**Definition:**
```
Convolution of cosine lobe with rectangle
Parameter α controls transition region (0 to 1)
```

**Characteristics (α = 0.25):**
- Highest Sidelobe: -14 dB
- ENBW: 1.31 bins
- Continuous transition from Rectangle (α=0) to Hann (α=1)

**Use Cases:**
- Smooth transition from strong signal emphasis to spectral spreading
- Applications where partial tapering is beneficial
- Adjustable trade-off between processing gain and sidelobe control

---

### Poisson Window

**Definition:**
```
w(n) = exp(-α|n| / (N/2))
Parameter α controls decay rate
```

**Characteristics (α = 2.0):**
- Highest Sidelobe: -19 dB
- Sidelobe Fall-off: -6 dB/octave
- ENBW: 1.30 bins

**Note:** Theoretically interesting but not recommended for practical spectral analysis

---

### de la Vallée-Poussin Window

**Definition:**
```
Piecewise cubic polynomial (convolution of two triangles)
Or: self-convolution of 4 rectangles
```

**Characteristics:**
- Highest Sidelobe: -53 dB
- Sidelobe Fall-off: -24 dB/octave (excellent!)
- Very smooth function
- Continuous up to 3rd derivative

**Property:** Non-negative (guaranteed no zeros)

**Best For:** When you need guaranteed non-negativity

---

## 5. WINDOW SELECTION GUIDE

### Decision Tree

```
START
  |
  +-- Is signal a single tone?
  |     YES → Rectangle or Hann
  |            (Minimize processing loss)
  |
  +-- Are components similar amplitude?
  |     YES → Hann or Hamming
  |            (Priority: frequency resolution)
  |
  +-- Are components very different amplitude?
        YES → Is amplitude ratio > 60 dB?
        |      YES → Blackman-Harris 4-term or Kaiser-Bessel
        |             (Extreme sidelobe suppression needed)
        |      
        |      NO → Blackman or Blackman-Harris 3-term
        |             (Good sidelobe suppression)
        |
        +-- Unsure?
               → Use Hann (nearly universal choice)
```

### Performance Comparison Matrix

| Window | Resolution | Sidelobes | Processing Loss | Complexity | Recommended For |
|--------|-----------|-----------|-----------------|------------|-----------------|
| Rectangle | A+ | F | Minimal | Simple | Single tone only |
| Triangle | B | D | Low | Simple | Basic analysis |
| Hann | B+ | B+ | Low | Simple | **General use** |
| Hamming | B | A- | Low | Simple | Multi-tone |
| Blackman | B- | A+ | Moderate | Moderate | Weak signal detection |
| BH 3-term | C+ | A+ | Moderate | Moderate | High dynamic range |
| Kaiser-Bessel | B | A+ | Low | Complex | **Harris's choice** |
| Dolph-Cheby | B | A | Low | Complex | Theoretical studies |
| Gaussian | B- | B+ | Low | Complex | Time-frequency |

Note: A=Excellent, F=Poor

### Application Guide

**AUDIO/MUSIC PROCESSING**
→ Hann or Kaiser-Bessel (α=3)
- Need good frequency resolution
- Large amplitude variations are normal

**SEISMIC DATA**
→ Blackman-Harris or Kaiser-Bessel
- Very large amplitude ratios common
- Need to detect small events near large events

**VIBRATION MONITORING**
→ Blackman or Kaiser-Bessel
- Multiple non-harmonic components
- Need balanced performance

**RADAR/SONAR**
→ Dolph-Chebyshev or Kaiser-Bessel
- Extreme dynamic range
- Critical false detection rates

**POWER SYSTEMS**
→ Hann or Rectangular
- 50/60 Hz fundamental and harmonics
- Components generally harmonically related

**GENERAL SCIENTIFIC ANALYSIS**
→ **Hann** (if unsure)
- Best compromise
- Proven performance
- Widely supported

---

## 6. MATHEMATICAL FOUNDATIONS

### Harris Paper Key Equations

**Spectral Window-Signal Convolution:**
```
Fₓ(ω) = ∫ F(x) W(ω - x) dx / 2π
       = F(ω) * W(ω)
```

Means: Observed spectrum = actual spectrum convolved with window transform

**Equivalent Noise Bandwidth:**
```
ENBW = (∑ w²(n)) / (∑ w(n))²
```

Indicates noise power accumulation factor

**Coherent Gain:**
```
Gain = (∑ w(n)) / N
```

Signal amplitude reduction factor

**Processing Gain:**
```
PG = (∑ w(n))² / (∑ w²(n))
   = 1 / ENBW  (normalized)
```

---

## 7. REFERENCES

All information from Harris, F.J. (1978):
"On the Use of Windows for Harmonic Analysis with the Discrete Fourier  Transform"
Proceedings of the IEEE, vol. 66, no. 1, pp. 51-83

### Key Paper Sections

- **Section III**: Spectral leakage theory
- **Section IV**: Figures of merit definitions
- **Table I**: Complete window comparison
- **Section V**: Window definitions and properties
- **Section VI**: Practical harmonic analysis examples

---

**Last Updated:** Based on Harris (1978) paper
**Window Count:** 20+ classic and optimized windows
**Status:** All parameters verified against Table I
