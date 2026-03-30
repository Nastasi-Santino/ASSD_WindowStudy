#!/usr/bin/env python
"""
Example usage of the Harris Window Analysis modules
This script demonstrates how to use the windows and analysis classes programmatically
"""

import numpy as np
import matplotlib.pyplot as plt
from windows_harris import WINDOWS_DB, get_window_function, list_windows
from analysis import SignalAnalyzer, recommend_window


def example_1_window_comparison():
    """
    Example 1: Compare different windows for a simple signal
    """
    print("\n" + "="*60)
    print("EXAMPLE 1: Window Comparison")
    print("="*60)
    
    # Create a test signal: 100 Hz and 105 Hz components
    N = 512
    fs = 1000
    t = np.arange(N) / fs
    
    # Signal with two close frequencies (in frequency-adjacent DFT bins)
    signal = np.sin(2 * np.pi * 100 * t) + 0.1 * np.sin(2 * np.pi * 105 * t)
    
    print(f"\nSignal: {N} samples at {fs} Hz sampling frequency")
    print(f"Components: 100 Hz (amplitude=1.0) and 105 Hz (amplitude=0.1)")
    
    # Compute FFT without window
    fft_no_window = np.abs(np.fft.fft(signal))
    
    # Compare windows
    windows_to_compare = ['Rectangle', 'Hann', 'Blackman', 'Kaiser-Bessel (α=3.0)']
    
    print(f"\nComparison of {len(windows_to_compare)} windows:")
    print(f"{'Window':<30} {'Side-lobe (dB)':<20} {'ENBW (bins)':<15}")
    print("-" * 65)
    
    for window_name in windows_to_compare:
        params = WINDOWS_DB[window_name]['parameters']
        sidelobe = params['Highest Sidelobe Level (dB)']
        enbw = params['Equivalent Noise Bandwidth (bins)']
        print(f"{window_name:<30} {sidelobe:<20} {enbw:<15}")


def example_2_signal_analysis():
    """
    Example 2: Analyze a signal and get window recommendation
    """
    print("\n" + "="*60)
    print("EXAMPLE 2: Signal Analysis and Recommendation")
    print("="*60)
    
    # Create multi-tone signal with different amplitudes
    N = 1024
    fs = 2000
    t = np.arange(N) / fs
    
    components = [
        (100, 1.0),    # Strong tone at 100 Hz
        (200, 0.5),    # Medium tone at 200 Hz
        (150, 0.05),   # Weak tone at 150 Hz (hard to detect)
    ]
    
    signal = np.zeros(N)
    for freq, ampl in components:
        signal += ampl * np.sin(2 * np.pi * freq * t)
    
    print(f"\nSignal: {N} samples at {fs} Hz sampling frequency")
    print(f"Components:")
    for i, (freq, ampl) in enumerate(components, 1):
        print(f"  {i}. {freq} Hz, Amplitude: {ampl}")
    
    # Analyze signal
    analyzer = SignalAnalyzer(signal, fs)
    
    print(f"\nSignal Analysis:")
    print(f"  Frequency range: {analyzer.get_frequency_range()}")
    print(f"  Amplitude ratio: {analyzer.get_amplitude_ratio():.2f}")
    print(f"  Complexity: {analyzer.get_signal_complexity()}")
    
    # Get recommendation
    recommendation = recommend_window(analyzer, components)
    
    print(f"\n✓ Recommended Window: {recommendation['window']}")
    print(f"  Reason: {recommendation['reason']}")
    print(f"  Advantage: {recommendation['advantage']}")
    print(f"\n  Window Parameters:")
    print(f"    Sidelobe level: {recommendation['sidelobe_db']} dB")
    print(f"    ENBW: {recommendation['enbw']} bins")
    print(f"    Scallop loss: {recommendation['scallop_loss']} dB")


def example_3_window_parameters():
    """
    Example 3: Display all windows and their key parameters
    """
    print("\n" + "="*60)
    print("EXAMPLE 3: All Windows and Their Parameters")
    print("="*60)
    
    windows = list_windows()
    
    print(f"\nTotal windows available: {len(windows)}")
    print(f"\n{'Window Name':<40} {'Sidelobe (dB)':<18} {'ENBW (bins)':<15}")
    print("-" * 73)
    
    for window in windows:
        params = WINDOWS_DB[window]['parameters']
        sidelobe = params['Highest Sidelobe Level (dB)']
        enbw = params['Equivalent Noise Bandwidth (bins)']
        print(f"{window:<40} {sidelobe:<18} {enbw:<15}")


def example_4_window_spectral_response():
    """
    Example 4: Examine spectral response of different windows
    """
    print("\n" + "="*60)
    print("EXAMPLE 4: Window Spectral Responses")
    print("="*60)
    
    N = 512
    
    # Get various windows
    windows_to_examine = {
        'Rectangle': 'No tapering, high sidelobes',
        'Hann': 'Smooth taper, moderate sidelobes',
        'Blackman': 'Very smooth, low sidelobes',
        'Kaiser-Bessel (α=3.0)': 'Parameterizable, excellent performance',
    }
    
    print(f"\nExamining {len(windows_to_examine)} windows with N={N} samples:")
    print()
    
    for window_name, description in windows_to_examine.items():
        window = get_window_function(window_name, N)
        params = WINDOWS_DB[window_name]['parameters']
        
        print(f"  {window_name}")
        print(f"    Description: {description}")
        print(f"    Peak value: {np.max(window):.6f}")
        print(f"    Sum (Coherent gain): {np.sum(window):.2f}")
        print(f"    Energy (Power gain): {np.sum(window**2):.2f}")
        print()


def example_5_recommended_windows_by_application():
    """
    Example 5: Display recommended windows for different applications
    """
    print("\n" + "="*60)
    print("EXAMPLE 5: Recommended Windows by Application")
    print("="*60)
    
    recommendations = {
        'Single Tone Detection': {
            'window': 'Rectangle or Hann',
            'reason': 'Minimize processing loss',
            'priority': 'Low worst-case loss',
        },
        'Multi-tone (Similar Amplitudes)': {
            'window': 'Hann or Hamming',
            'reason': 'Maximize resolution while maintaining reasonable sidelobes',
            'priority': 'Narrow 3dB bandwidth',
        },
        'Multi-tone (Very Different Amplitudes)': {
            'window': 'Blackman-Harris or Kaiser-Bessel',
            'reason': 'Detect weak signals in presence of strong signals',
            'priority': 'Very low sidelobes (<-60 dB)',
        },
        'General Purpose / Unknown Signal': {
            'window': 'Hann (Nearly optimal)',
            'reason': 'Best compromise for most applications',
            'priority': 'Balanced performance across metrics',
        },
        'Noise Analysis': {
            'window': 'Hann',
            'reason': 'UnderestimAte noise due to its design',
            'priority': 'Accurate broadband measurements',
        },
    }
    
    for application, rec in recommendations.items():
        print(f"\n{application}:")
        print(f"  Recommended: {rec['window']}")
        print(f"  Reason: {rec['reason']}")
        print(f"  Priority: {rec['priority']}")


def main():
    """Run all examples"""
    print("\n" + "="*60)
    print("HARRIS WINDOW ANALYSIS - PROGRAMMING EXAMPLES")
    print("="*60)
    
    try:
        example_1_window_comparison()
        example_2_signal_analysis()
        example_3_window_parameters()
        example_4_window_spectral_response()
        example_5_recommended_windows_by_application()
        
        print("\n" + "="*60)
        print("All examples completed successfully!")
        print("="*60)
        
        print("\nNext steps:")
        print("  1. Run the GUI: python main.py")
        print("  2. Read the README.md for detailed documentation")
        print("  3. Explore different signal configurations")
        print("  4. Study how window parameters affect spectral analysis")
        
    except Exception as e:
        print(f"\n❌ Error running examples: {e}")
        import traceback
        traceback.print_exc()


if __name__ == '__main__':
    main()
