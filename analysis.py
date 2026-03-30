"""
Signal analysis and window recommendation module

Analyzes input signals and recommends the best window based on Harris paper criteria
"""

import numpy as np
from windows_harris import WINDOWS_DB, get_window_function


class SignalAnalyzer:
    """Analyze signal characteristics to recommend windows"""
    
    def __init__(self, signal: np.ndarray, fs: float):
        """
        Initialize analyzer
        
        Parameters
        ----------
        signal : np.ndarray
            Input signal samples
        fs : float
            Sampling frequency (Hz)
        """
        self.signal = signal
        self.fs = fs
        self.N = len(signal)
        self.compute_spectrum()
        
    def compute_spectrum(self):
        """Compute frequency spectrum"""
        self.fft = np.fft.fft(self.signal)
        self.freqs = np.fft.fftfreq(self.N, 1/self.fs)
        self.magnitude_spectrum = np.abs(self.fft)
        
    def find_peaks(self, threshold_db=20) -> list:
        """Find major frequency peaks in signal"""
        # Normalize spectrum
        mag_db = 20 * np.log10(self.magnitude_spectrum + 1e-10)
        max_db = np.max(mag_db)
        
        # Find peaks above threshold
        peaks = []
        for i in range(1, len(mag_db) - 1):
            if (mag_db[i] > mag_db[i-1] and mag_db[i] > mag_db[i+1] and 
                mag_db[i] > max_db - threshold_db):
                peaks.append({
                    'frequency': self.freqs[i],
                    'magnitude': self.magnitude_spectrum[i],
                    'magnitude_db': mag_db[i]
                })
        
        return sorted(peaks, key=lambda x: x['magnitude'], reverse=True)
    
    def get_frequency_range(self) -> tuple:
        """Get frequency range of signal content"""
        peaks = self.find_peaks()
        if len(peaks) == 0:
            return (0, self.fs/2)
        
        freqs = [p['frequency'] for p in peaks]
        return (min(freqs), max(freqs))
    
    def get_amplitude_ratio(self) -> float:
        """Get ratio between largest and smallest significant components"""
        peaks = self.find_peaks(threshold_db=30)
        if len(peaks) < 2:
            return 1.0
        
        magnitudes = [p['magnitude'] for p in peaks]
        return max(magnitudes) / min(magnitudes)
    
    def get_signal_complexity(self) -> str:
        """Classify signal complexity"""
        peaks = self.find_peaks()
        n_peaks = len(peaks)
        
        if n_peaks == 0:
            return "Empty"
        elif n_peaks == 1:
            return "Simple (Single tone)"
        elif n_peaks <= 3:
            return "Low (2-3 tones)"
        elif n_peaks <= 10:
            return "Medium (4-10 tones)"
        else:
            return "Complex (10+ tones)"


def recommend_window(analyzer: SignalAnalyzer, components: list) -> dict:
    """
    Recommend best window based on signal analysis
    
    Parameters
    ----------
    analyzer : SignalAnalyzer
        Signal analyzer object
    components : list
        List of (frequency, amplitude) tuples
        
    Returns
    -------
    dict
        Dictionary with recommendation and details
    """
    
    # Analyze signal characteristics
    amp_ratio = analyzer.get_amplitude_ratio()
    complexity = analyzer.get_signal_complexity()
    n_components = len(components)
    
    # Scoring system based on Harris paper's recommendations
    scores = {}
    
    for window_name, window_info in WINDOWS_DB.items():
        params = window_info['parameters']
        score = 0
        reasons = []
        
        # Check for single tone (no interference)
        if n_components <= 1:
            # For single tone: priority is low processing loss
            worst_case_loss = params.get('Worst Case Processing Loss (dB)', 0)
            score -= worst_case_loss * 2  # Weight heavily
            reasons.append(f"Single tone detection (loss: {worst_case_loss})")
        
        # Check for multi-tone with significant amplitude difference
        elif amp_ratio > 20:  # > 20dB difference
            # Need very low sidelobe levels
            sidelobe = abs(params.get('Highest Sidelobe Level (dB)', 0))
            score += sidelobe * 2  # Higher is better (more negative = lower sidelobes)
            reasons.append(f"Multi-tone with large amplitude ratio ({amp_ratio:.1f})")
            reasons.append(f"Requires low sidelobe levels ({sidelobe}dB)")
        
        # Check for multi-tone with similar amplitudes
        elif n_components > 1:
            # Need good resolution
            bandwidth_3db = params.get('3.0dB Bandwidth (bins)', 0)
            score -= bandwidth_3db * 1.5  # Narrower is better
            reasons.append(f"Multi-tone detection (similar amplitudes)")
            reasons.append(f"Good resolution needed (BW: {bandwidth_3db} bins)")
        
        # General criteria
        enbw = params.get('Equivalent Noise Bandwidth (bins)', 0)
        scallop = params.get('Scallop Loss (dB)', 0)
        
        # Favor windows with good overall performance
        score += (10**(-enbw) * 5)  # Favor narrow ENBW
        score -= scallop  # Penalize high scallop loss
        
        scores[window_name] = {
            'score': score,
            'reasons': reasons,
            'sidelobe': params.get('Highest Sidelobe Level (dB)', 0),
            'enbw': enbw,
            'scallop': scallop,
            'worst_case_loss': params.get('Worst Case Processing Loss (dB)', 0)
        }
    
    # Find best window
    best_window = max(scores.items(), key=lambda x: x[1]['score'])
    window_name = best_window[0]
    score_data = best_window[1]
    
    # Determine advantage
    advantage = ""
    if n_components <= 1:
        advantage = f"Best processing gain for single tone"
    elif amp_ratio > 20:
        advantage = f"Excellent sidelobe suppression for detecting weak signals"
    else:
        advantage = f"Good balance of resolution and spectral characteristics"
    
    return {
        'window': window_name,
        'score': score_data['score'],
        'reason': ' | '.join(score_data['reasons']) if score_data['reasons'] else "Optimal choice",
        'advantage': advantage,
        'sidelobe_db': score_data['sidelobe'],
        'enbw': score_data['enbw'],
        'scallop_loss': score_data['scallop'],
        'worst_case_loss': score_data['worst_case_loss'],
    }


def compare_windows(components: list) -> list:
    """
    Compare all windows for given signal components
    
    Parameters
    ----------
    components : list
        List of (frequency, amplitude) tuples
        
    Returns
    -------
    list
        Sorted list of windows with scores
    """
    # Create dummy signal for analysis
    if not components:
        return []
    
    N = 1024
    fs = max([f * 2 for f, _ in components]) * 1.5  # Ensure Nyquist is satisfied
    t = np.arange(N) / fs
    signal = np.zeros(N)
    for freq, ampl in components:
        signal += ampl * np.sin(2 * np.pi * freq * t)
    
    analyzer = SignalAnalyzer(signal, fs)
    recommendation = recommend_window(analyzer, components)
    
    # Get all window scores
    scores = {}
    for window_name, window_info in WINDOWS_DB.items():
        params = window_info['parameters']
        
        # Composite score (lower is better for sidelobe, ENBW, scallop)
        sidelobe = abs(params.get('Highest Sidelobe Level (dB)', 0))
        enbw = params.get('Equivalent Noise Bandwidth (bins)', 1)
        scallop = params.get('Scallop Loss (dB)', 0)
        
        composite_score = sidelobe + enbw*10 + scallop
        scores[window_name] = composite_score
    
    sorted_windows = sorted(scores.items(), key=lambda x: x[1], reverse=True)
    return [(name, score) for name, score in sorted_windows]
