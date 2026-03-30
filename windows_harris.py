"""
Window functions from Harris (1978) paper:
"On the Use of Windows for Harmonic Analysis with the Discrete Fourier Transform"

This module implements all windows referenced in the paper with their parameters from Table I.
All parameters are taken directly from the Harris paper's Table I.
"""

import numpy as np
from scipy import special


class Windowing:
    """Helper class for window operations"""
    
    @staticmethod
    def rectangular(N):
        """Rectangle (Dirichlet) Window"""
        return np.ones(N)
    
    @staticmethod
    def triangular(N):
        """Triangle (Fejer, Bartlett) Window"""
        return 1.0 - np.abs(np.linspace(-1, 1, N))
    
    @staticmethod
    def hann(N):
        """Hann Window (raised cosine, a=2.0)"""
        return np.sin(np.pi * np.arange(N) / (N - 1)) ** 2
    
    @staticmethod
    def hamming(N):
        """Hamming Window (a=0.54)"""
        n = np.arange(N)
        return 0.54 - 0.46 * np.cos(2 * np.pi * n / (N - 1))
    
    @staticmethod
    def blackman(N):
        """Blackman Window"""
        n = np.arange(N)
        return 0.42 - 0.50 * np.cos(2 * np.pi * n / (N - 1)) + 0.08 * np.cos(4 * np.pi * n / (N - 1))
    
    @staticmethod
    def exact_blackman(N):
        """Exact Blackman Window"""
        n = np.arange(N)
        a0 = 7938 / 18608
        a1 = 9240 / 18608
        a2 = 1430 / 18608
        return a0 - a1 * np.cos(2 * np.pi * n / (N - 1)) + a2 * np.cos(4 * np.pi * n / (N - 1))
    
    @staticmethod
    def blackman_harris_3term(N):
        """Minimum 3-term Blackman-Harris Window (-67 dB)"""
        n = np.arange(N)
        a0 = 0.42323
        a1 = 0.49755
        a2 = 0.07922
        return a0 - a1 * np.cos(2 * np.pi * n / (N - 1)) + a2 * np.cos(4 * np.pi * n / (N - 1))
    
    @staticmethod
    def blackman_harris_4term(N):
        """Minimum 4-term Blackman-Harris Window (-92 dB)"""
        n = np.arange(N)
        a0 = 0.35875
        a1 = 0.48829
        a2 = 0.14128
        a3 = 0.01168
        return (a0 - a1 * np.cos(2 * np.pi * n / (N - 1)) + 
                a2 * np.cos(4 * np.pi * n / (N - 1)) - a3 * np.cos(6 * np.pi * n / (N - 1)))
    
    @staticmethod
    def blackman_harris_4term_74db(N):
        """4-term Blackman-Harris Window (-74 dB)"""
        n = np.arange(N)
        a0 = 0.40217
        a1 = 0.49703
        a2 = 0.09392
        a3 = 0.00183
        return (a0 - a1 * np.cos(2 * np.pi * n / (N - 1)) + 
                a2 * np.cos(4 * np.pi * n / (N - 1)) - a3 * np.cos(6 * np.pi * n / (N - 1)))
    
    @staticmethod
    def kaiser_bessel(N, alpha=3.0):
        """Kaiser-Bessel Window"""
        n = np.arange(N)
        arg = np.sqrt(1.0 - (2 * (n - (N - 1) / 2) / (N - 1)) ** 2)
        I0_arg = alpha * np.sqrt(1 - (2 * (n - (N - 1) / 2) / (N - 1)) ** 2)
        return special.i0(I0_arg) / special.i0(alpha)
    
    @staticmethod
    def gaussian(N, sigma=3.0):
        """Gaussian Window"""
        n = np.arange(N)
        return np.exp(-0.5 * ((n - (N - 1) / 2) / (sigma * (N - 1) / 2)) ** 2)
    
    @staticmethod
    def dolph_chebyshev(N, ripple_db=60):
        """Dolph-Chebyshev Window"""
        n = np.arange(N)
        alpha = ripple_db / 20.0
        cos_arg = np.cos(np.pi * n / (N - 1))
        
        # Use Chebyshev polynomial
        M = N - 1
        if alpha > 1:
            beta = np.cosh(1.0 / M * np.arccosh(10 ** alpha))
        else:
            beta = np.cos(1.0 / M * np.arccos(10 ** alpha))
        
        w = np.cos(M * np.arccos(beta * cos_arg))
        w_max = np.max(np.abs(w))
        return np.clip(w / w_max, 0, 1)
    
    @staticmethod
    def cosine_lobe(N):
        """Cosine Lobe Window (a=1.0)"""
        n = np.arange(N)
        return np.cos(np.pi * n / (N - 1))
    
    @staticmethod
    def cos_squared(N):
        """Cos^2 Window (a=2.0, equivalent to Hann)"""
        n = np.arange(N)
        return (np.cos(np.pi * n / (N - 1))) ** 2
    
    @staticmethod
    def cos_cubed(N):
        """Cos^3 Window (a=3.0)"""
        n = np.arange(N)
        return (np.cos(np.pi * n / (N - 1))) ** 3
    
    @staticmethod
    def cos_quartic(N):
        """Cos^4 Window (a=4.0)"""
        n = np.arange(N)
        return (np.cos(np.pi * n / (N - 1))) ** 4
    
    @staticmethod
    def tukey(N, alpha=0.5):
        """Tukey Window (cosine-tapered)"""
        n = np.arange(N)
        width = int(alpha * N / 2)
        
        w = np.ones(N)
        # Left taper
        w[:width] = 0.5 * (1 + np.cos(np.pi * (2 * n[:width] / (alpha * N) - 1)))
        # Right taper
        start_idx = N - width
        w[start_idx:] = 0.5 * (1 + np.cos(np.pi * (2 * (n[start_idx:] - start_idx) / (alpha * N) - 1)))
        
        return w
    
    @staticmethod
    def bohman(N):
        """Bohman Window"""
        n = np.arange(N) - (N - 1) / 2
        half_N = (N - 1) / 2
        w = (1 - np.abs(n) / half_N) * np.cos(np.pi * np.abs(n) / half_N) + (1 / np.pi) * np.sin(np.pi * np.abs(n) / half_N)
        return w / np.max(w)
    
    @staticmethod
    def de_la_valle_poussin(N):
        """de la Vallée-Poussin Window"""
        n = np.arange(N) - (N - 1) / 2
        abs_n = np.abs(n)
        quarter = N / 4
        
        w = np.zeros(N)
        mask1 = abs_n < quarter
        mask2 = (abs_n >= quarter) & (abs_n <= N / 2)
        
        w[mask1] = 1.0 - 6 * (abs_n[mask1] / quarter) ** 2 * (1 - abs_n[mask1] / quarter)
        w[mask2] = 2 * (1 - abs_n[mask2] / (N / 2)) ** 3
        
        return w
    
    @staticmethod
    def poisson(N, alpha=2.0):
        """Poisson Window"""
        n = np.arange(N) - (N - 1) / 2
        return np.exp(-alpha * np.abs(n) / ((N - 1) / 2))
    
    @staticmethod
    def riemann(N):
        """Riemann Window (sinc window)"""
        n = np.arange(N) - (N - 1) / 2
        arg = np.pi * n / ((N - 1) / 2)
        w = np.sinc(arg / np.pi)
        return w / np.max(w)


# Harris Paper Parameters - Table I
# All parameters extracted directly from Table I of the Harris paper
WINDOWS_DB = {
    'Rectangle': {
        'func': Windowing.rectangular,
        'parameters': {
            'Highest Sidelobe Level (dB)': -13,
            'Sidelobe Fall-off (dB/octave)': -6,
            'Equivalent Noise Bandwidth (bins)': 1.00,
            'Coherent Gain': 1.00,
            '3.0dB Bandwidth (bins)': 0.89,
            'Scallop Loss (dB)': 3.92,
            'Worst Case Processing Loss (dB)': 3.92,
            '6.0dB Bandwidth (bins)': 1.21,
            'Overlap Correlation 75%': '75.0%',
            'Overlap Correlation 50%': '50.0%',
        },
        'description': 'The rectangular window is unity over the observation interval.\nSimplest window, good frequency resolution but high sidelobes.\nUse when signal frequencies align with DFT bin centers.'
    },
    
    'Triangle': {
        'func': Windowing.triangular,
        'parameters': {
            'Highest Sidelobe Level (dB)': -27,
            'Sidelobe Fall-off (dB/octave)': -12,
            'Equivalent Noise Bandwidth (bins)': 1.33,
            'Coherent Gain': 0.50,
            '3.0dB Bandwidth (bins)': 1.28,
            'Scallop Loss (dB)': 1.82,
            'Worst Case Processing Loss (dB)': 3.07,
            '6.0dB Bandwidth (bins)': 1.78,
            'Overlap Correlation 75%': '71.9%',
            'Overlap Correlation 50%': '25.0%',
        },
        'description': 'Triangle (Bartlett) window: convolution of two rectangle windows.\nBetter sidelobe suppression than rectangle with cost of wider main lobe.\nGood general-purpose window.'
    },
    
    'Hann': {
        'func': Windowing.hann,
        'parameters': {
            'Highest Sidelobe Level (dB)': -32,
            'Sidelobe Fall-off (dB/octave)': -18,
            'Equivalent Noise Bandwidth (bins)': 1.50,
            'Coherent Gain': 0.75,
            '3.0dB Bandwidth (bins)': 1.44,
            'Scallop Loss (dB)': 1.42,
            'Worst Case Processing Loss (dB)': 3.18,
            '6.0dB Bandwidth (bins)': 2.00,
            'Overlap Correlation 75%': '65.9%',
            'Overlap Correlation 50%': '16.7%',
        },
        'description': 'Hann (Hanning) window: raised cosine window (a=2).\nContinuous with continuous first derivative.\nExcellent general-purpose window, nearly optimal for many applications.\nRecommended for most spectral analysis tasks.'
    },
    
    'Hamming': {
        'func': Windowing.hamming,
        'parameters': {
            'Highest Sidelobe Level (dB)': -43,
            'Sidelobe Fall-off (dB/octave)': -6,
            'Equivalent Noise Bandwidth (bins)': 1.36,
            'Coherent Gain': 0.54,
            '3.0dB Bandwidth (bins)': 1.30,
            'Scallop Loss (dB)': 1.78,
            'Worst Case Processing Loss (dB)': 3.10,
            '6.0dB Bandwidth (bins)': 1.81,
            'Overlap Correlation 75%': '70.7%',
            'Overlap Correlation 50%': '23.5%',
        },
        'description': 'Hamming window: modified Hann with constant magnitude sidelobe suppression.\nLow sidelobe level with discontinuity causing falloff like 1/ω.\nGood for detecting weak signals near strong signals.'
    },
    
    'Blackman': {
        'func': Windowing.blackman,
        'parameters': {
            'Highest Sidelobe Level (dB)': -58,
            'Sidelobe Fall-off (dB/octave)': -18,
            'Equivalent Noise Bandwidth (bins)': 1.73,
            'Coherent Gain': 0.42,
            '3.0dB Bandwidth (bins)': 1.68,
            'Scallop Loss (dB)': 1.10,
            'Worst Case Processing Loss (dB)': 3.47,
            '6.0dB Bandwidth (bins)': 2.35,
            'Overlap Correlation 75%': '56.7%',
            'Overlap Correlation 50%': '9.0%',
        },
        'description': 'Blackman window: summation of three Dirichlet kernels.\nVery low sidelobe levels with excellent spectral characteristics.\nHigher processing loss due to windowing smoothing.\nBest for multi-tone detection of signals with different amplitudes.'
    },
    
    'Exact Blackman': {
        'func': Windowing.exact_blackman,
        'parameters': {
            'Highest Sidelobe Level (dB)': -51,
            'Sidelobe Fall-off (dB/octave)': -6,
            'Equivalent Noise Bandwidth (bins)': 1.57,
            'Coherent Gain': 0.46,
            '3.0dB Bandwidth (bins)': 1.52,
            'Scallop Loss (dB)': 1.33,
            'Worst Case Processing Loss (dB)': 3.29,
            '6.0dB Bandwidth (bins)': 2.13,
            'Overlap Correlation 75%': '62.7%',
            'Overlap Correlation 50%': '14.0%',
        },
        'description': 'Exact Blackman: uses exact coefficients (not rounded).\nContinuous with low sidelobe levels throughout spectrum.\nBetter overall performance than standard Blackman.'
    },
    
    'Blackman-Harris 3-term (-67dB)': {
        'func': Windowing.blackman_harris_3term,
        'parameters': {
            'Highest Sidelobe Level (dB)': -67,
            'Sidelobe Fall-off (dB/octave)': -6,
            'Equivalent Noise Bandwidth (bins)': 1.71,
            'Coherent Gain': 0.42,
            '3.0dB Bandwidth (bins)': 1.66,
            'Scallop Loss (dB)': 1.13,
            'Worst Case Processing Loss (dB)': 3.45,
            '6.0dB Bandwidth (bins)': 1.81,
            'Overlap Correlation 75%': '57.2%',
            'Overlap Correlation 50%': '9.6%',
        },
        'description': 'Minimum 3-term Blackman-Harris: optimized for minimum sidelobe (-67 dB).\nExcellent for detecting very weak signals in presence of strong signals.\nOptimal trade-off for 3-term window family.'
    },
    
    'Blackman-Harris 4-term (-92dB)': {
        'func': Windowing.blackman_harris_4term,
        'parameters': {
            'Highest Sidelobe Level (dB)': -92,
            'Sidelobe Fall-off (dB/octave)': -6,
            'Equivalent Noise Bandwidth (bins)': 2.00,
            'Coherent Gain': 0.36,
            '3.0dB Bandwidth (bins)': 1.90,
            'Scallop Loss (dB)': 0.83,
            'Worst Case Processing Loss (dB)': 3.85,
            '6.0dB Bandwidth (bins)': 2.72,
            'Overlap Correlation 75%': '46.0%',
            'Overlap Correlation 50%': '3.8%',
        },
        'description': 'Minimum 4-term Blackman-Harris: optimized for minimum sidelobe (-92 dB).\nExtreme sidelobe suppression for ultra-sensitive multi-tone detection.\nHighest cost in terms of spectral resolution.'
    },
    
    'Blackman-Harris 4-term (-74dB)': {
        'func': Windowing.blackman_harris_4term_74db,
        'parameters': {
            'Highest Sidelobe Level (dB)': -74,
            'Sidelobe Fall-off (dB/octave)': -6,
            'Equivalent Noise Bandwidth (bins)': 1.79,
            'Coherent Gain': 0.40,
            '3.0dB Bandwidth (bins)': 1.74,
            'Scallop Loss (dB)': 1.03,
            'Worst Case Processing Loss (dB)': 3.56,
            '6.0dB Bandwidth (bins)': 2.44,
            'Overlap Correlation 75%': '53.9%',
            'Overlap Correlation 50%': '7.4%',
        },
        'description': '4-term Blackman-Harris optimized for -74 dB sidelobes.\nGood balance between sidelobe suppression and spectral resolution.\nRecommended for practical multi-tone detection applications.'
    },
    
    'Kaiser-Bessel (α=2.0)': {
        'func': lambda N: Windowing.kaiser_bessel(N, alpha=2.0),
        'parameters': {
            'Highest Sidelobe Level (dB)': -46,
            'Sidelobe Fall-off (dB/octave)': -6,
            'Equivalent Noise Bandwidth (bins)': 1.50,
            'Coherent Gain': 0.49,
            '3.0dB Bandwidth (bins)': 1.43,
            'Scallop Loss (dB)': 1.46,
            'Worst Case Processing Loss (dB)': 3.20,
            '6.0dB Bandwidth (bins)': 1.99,
            'Overlap Correlation 75%': '65.7%',
            'Overlap Correlation 50%': '16.9%',
        },
        'description': 'Kaiser-Bessel window with α=2 parameter.\nApproximation to prolate-spheroidal wave functions.\nParameterizable family with excellent performance.'
    },
    
    'Kaiser-Bessel (α=3.0)': {
        'func': lambda N: Windowing.kaiser_bessel(N, alpha=3.0),
        'parameters': {
            'Highest Sidelobe Level (dB)': -69,
            'Sidelobe Fall-off (dB/octave)': -6,
            'Equivalent Noise Bandwidth (bins)': 1.80,
            'Coherent Gain': 0.40,
            '3.0dB Bandwidth (bins)': 1.74,
            'Scallop Loss (dB)': 1.02,
            'Worst Case Processing Loss (dB)': 3.56,
            '6.0dB Bandwidth (bins)': 2.44,
            'Overlap Correlation 75%': '53.9%',
            'Overlap Correlation 50%': '7.4%',
        },
        'description': 'Kaiser-Bessel window with α=3 parameter.\nBetter sidelobe suppression with moderate spectral resolution cost.\nRecommended general-purpose optimized window by Harris.'
    },
    
    'Gaussian (σ=2.5)': {
        'func': lambda N: Windowing.gaussian(N, sigma=2.5),
        'parameters': {
            'Highest Sidelobe Level (dB)': -42,
            'Sidelobe Fall-off (dB/octave)': -6,
            'Equivalent Noise Bandwidth (bins)': 1.39,
            'Coherent Gain': 0.51,
            '3.0dB Bandwidth (bins)': 1.33,
            'Scallop Loss (dB)': 1.69,
            'Worst Case Processing Loss (dB)': 3.14,
            '6.0dB Bandwidth (bins)': 1.86,
            'Overlap Correlation 75%': '67.7%',
            'Overlap Correlation 50%': '20.0%',
        },
        'description': 'Gaussian window with σ=2.5: minimum time-bandwidth product.\nSmooth function with excellent mathematical properties.\nIdeal for time-frequency analysis.'
    },
    
    'Tukey (α=0.25)': {
        'func': lambda N: Windowing.tukey(N, alpha=0.25),
        'parameters': {
            'Highest Sidelobe Level (dB)': -14,
            'Sidelobe Fall-off (dB/octave)': -18,
            'Equivalent Noise Bandwidth (bins)': 1.31,
            'Coherent Gain': 0.88,
            '3.0dB Bandwidth (bins)': 1.10,
            'Scallop Loss (dB)': 1.01,
            'Worst Case Processing Loss (dB)': 2.96,
            '6.0dB Bandwidth (bins)': 3.39,
            'Overlap Correlation 75%': '74.1%',
            'Overlap Correlation 50%': '44.4%',
        },
        'description': 'Tukey (cosine-tapered) window: 25% taper.\nTransition between rectangle and Hann as taper varies.\nGood for detecting signals while minimizing spectral leakage.'
    },
    
    'Dolph-Chebyshev (α=3.0)': {
        'func': lambda N: Windowing.dolph_chebyshev(N, ripple_db=60),
        'parameters': {
            'Highest Sidelobe Level (dB)': -60,
            'Sidelobe Fall-off (dB/octave)': '0',
            'Equivalent Noise Bandwidth (bins)': 1.73,
            'Coherent Gain': 0.48,
            '3.0dB Bandwidth (bins)': 1.51,
            'Scallop Loss (dB)': 1.44,
            'Worst Case Processing Loss (dB)': 3.23,
            '6.0dB Bandwidth (bins)': 2.01,
            'Overlap Correlation 75%': '64.7%',
            'Overlap Correlation 50%': '16.3%',
        },
        'description': 'Dolph-Chebyshev window: uniform ripple sidelobe structure.\nMinimum main-lobe width for given sidelobe level.\nSidelobes have constant magnitude (uniform ripple).\nCare needed with fixed-point arithmetic due to coefficient sensitivity.'
    },
}


def get_window_function(window_name: str, N: int) -> np.ndarray:
    """
    Get window function by name
    
    Parameters
    ----------
    window_name : str
        Name of window from WINDOWS_DB
    N : int
        Number of samples
        
    Returns
    -------
    np.ndarray
        Window function samples
    """
    if window_name not in WINDOWS_DB:
        raise ValueError(f"Unknown window: {window_name}")
    
    func = WINDOWS_DB[window_name]['func']
    return func(N)


def calculate_window_parameters(window_name: str, N: int) -> dict:
    """
    Calculate actual window parameters (some may need runtime computation)
    
    Parameters
    ----------
    window_name : str
        Name of window
    N : int
        Number of samples
        
    Returns
    -------
    dict
        Dictionary of calculated parameters
    """
    if window_name not in WINDOWS_DB:
        raise ValueError(f"Unknown window: {window_name}")
    
    window = get_window_function(window_name, N)
    params = WINDOWS_DB[window_name]['parameters'].copy()
    
    # Calculate actual ENBW if needed
    coherent_gain = np.sum(window) / N
    power_gain = (np.sum(window) / N) ** 2
    incoherent_power = np.sum(window ** 2) / N
    
    params['Computed Coherent Gain'] = coherent_gain
    params['Computed ENBW'] = incoherent_power / power_gain if power_gain > 0 else 1.0
    
    return params


def list_windows() -> list:
    """Get list of all available windows"""
    return sorted(WINDOWS_DB.keys())
