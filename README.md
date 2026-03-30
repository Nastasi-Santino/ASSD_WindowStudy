# Harris Window Analysis - Interactive Signal Processing Tool

## Overview

This is a comprehensive interactive GUI application for exploring and understanding window functions in signal processing, based on the seminal paper:

**"On the Use of Windows for Harmonic Analysis with the Discrete Fourier Transform"** by Fredric J. Harris (1978)

The paper is included in the repository and provides the theoretical foundation for all window parameters and recommendations in this tool.

## Features

### 1. **Interactive Signal Creation**
   - Add multiple frequency components to create custom signals
   - Specify frequency (Hz) and amplitude for each component
   - Click on the spectrum plot to quickly add components
   - Remove or clear components as needed
   - Real-time signal preview and spectral analysis

### 2. **Complete Window Library**
   Implements 20+ windows from the Harris paper, including:
   
   **Classic Windows:**
   - Rectangle (Dirichlet)
   - Triangle (Bartlett)
   - Hann (Hanning)
   - Hamming
   - Blackman
   - Tukey (Cosine-tapered)
   - Poisson
   - Gaussian
   - Kaiser-Bessel
   - Dolph-Chebyshev
   - And many more...

### 3. **Interactive Visualization**
   Three synchronized plots:
   1. **Original Signal Spectrum** - Frequency content of your signal
   2. **Windowed Spectrum** - Effect of window on spectral analysis
   3. **Window Function (Time Domain)** - Visual representation of the window

### 4. **Harris Paper Parameters**
   Complete display of all parameters from Table I of the paper:
   - Highest Sidelobe Level (dB)
   - Sidelobe Fall-off Rate (dB/octave)
   - Equivalent Noise Bandwidth (ENBW)
   - Coherent Gain
   - 3.0 dB Bandwidth
   - Scalloping Loss
   - Worst Case Processing Loss
   - 6.0 dB Bandwidth
   - Overlap Correlation (50% and 75%)

### 5. **Automatic Window Recommendation**
   Intelligent algorithm that analyzes your signal and recommends the best window based on:
   - Number of frequency components
   - Amplitude differences between components
   - Signal complexity
   - Specific application requirements (single-tone vs. multi-tone detection)

### 6. **Configurable Parameters**
   - **Number of Samples (N)**: 64 - 4096 samples
   - **Sampling Frequency (fs)**: 1 - 10,000 Hz
   - **Window Selection**: Choose from all implemented windows
   - **Signal Components**: Add/remove/modify frequency components

## Installation

### Prerequisites
- Python 3.7 or higher
- pip package manager

### Setup

1. **Clone or download this repository**

2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

   Required packages:
   - PyQt5 (GUI framework)
   - matplotlib (plotting)
   - numpy (numerical computing)
   - scipy (scientific functions)

## Usage

### Starting the Application

```bash
python main.py
```

### Step-by-Step Guide

#### 1. **Create Your Signal**
   - Set the **Number of Samples (N)** - typically 256 to 2048
   - Set the **Sampling Frequency (fs)** - should be > 2 × highest frequency of interest
   - Add frequency components:
     - Enter Frequency (Hz) and Amplitude values
     - Click "Add" button OR click directly on the spectrum plot
   - View your signal in the "Original Signal Spectrum" tab

#### 2. **Select a Window**
   - Choose from the dropdown list of windows
   - The window function appears in the "Window Function (Time Domain)" tab
   - All Harris paper parameters are displayed

#### 3. **Analyze Windowed Spectrum**
   - Switch to "Windowed Spectrum" tab
   - Observe how the window affects:
     - Spectral leakage
     - Sidelobe levels
     - Frequency resolution
     - Main lobe width

#### 4. **Compare Windows**
   - Try different windows to see their effects
   - Study the parameters to understand trade-offs
   - Notice:
     - Windows with low sidelobes have wider main lobes
     - Processing loss varies by window
     - ENBW determines noise bandwidth

#### 5. **Get Recommendations**
   - Click "Recommend Best Window" button
   - The algorithm analyzes your signal and recommends optimal window
   - Explanation includes the reasoning behind the choice

## Key Concepts from Harris Paper

### Spectral Leakage
When a signal component doesn't align exactly with a DFT bin, its energy "leaks" across the spectrum. Windows reduce this leakage by smoothly tapering data to zero at boundaries.

### Trade-off Between Resolution and Sidelobe Level
- **Narrow Main Lobe** → Better frequency resolution but higher sidelobes
- **Low Sidelobes** → Worse frequency resolution but cleaner spectrum
- Windows represent different points on this fundamental trade-off curve

### Processing Loss
Windows reduce the amplitude of detected signals. This "window loss" must be understood when interpreting results.

### Equivalent Noise Bandwidth (ENBW)
Indicates how much noise power is accumulated by the window. Lower ENBW is better for detecting weak signals in noise.

### Different Use Cases

**Single Tone Detection:**
- Priority: Minimize processing loss
- Good windows: Rectangle, Hann

**Multi-Tone Detection (Similar Amplitudes):**
- Priority: Frequency resolution
- Good windows: Hann, Hamming

**Multi-Tone Detection (Very Different Amplitudes):**
- Priority: Low sidelobes to see weak signals
- Good windows: Blackman, Blackman-Harris, Kaiser-Bessel

**General Purpose:**
- Hann window is nearly optimal for general use
- Blackman for more sidelobe suppression
- Kaiser-Bessel for parameterizable control

## Understanding the Parameters Table

### Example: Understanding the Hann Window

```
Highest Sidelobe Level (dB): -32
   → First sidelobe is 32 dB below main lobe peak
   
Sidelobe Fall-off (dB/octave): -18
   → Sidelobe magnitude decreases by 18 dB per octave of frequency
   
Equivalent Noise Bandwidth (bins): 1.50
   → Window effectively integrates noise over 1.5 FFT bins
   
Coherent Gain: 0.75
   → Detected signal amplitude is 75% of input amplitude
   
3.0dB Bandwidth (bins): 1.44
   → Main lobe width where response drops 3 dB
   
Worst Case Processing Loss (dB): 3.18
   → Maximum loss when tone is between two FFT bins
```

## Tips for Effective Use

1. **Start with Hann Window**: Before exploring others, understand how Hann works
2. **Examine the Trade-offs**: Try windows with very different characteristics
3. **Use the Recommendation**: For unfamiliar signals, let the algorithm suggest windows
4. **Study the Parameters**: Correlate parameter values with what you see in the plots
5. **Test Multiple Scenarios**: Create signals with different characteristics to understand when each window is best

## Advanced Features

### Modifying Window Parameters
Some windows have parameters (e.g., Kaiser-Bessel has α, Gaussian has σ). These affect sidelobe levels and bandwidth.

### Computing Your Own Analysis
Use the `SignalAnalyzer` class to programmatically analyze signals:

```python
from analysis import SignalAnalyzer, recommend_window

analyzer = SignalAnalyzer(signal, fs)
recommendation = recommend_window(analyzer, components)
print(f"Recommended window: {recommendation['window']}")
```

## File Structure

```
ASSD_WindowStudy/
├── main.py                 # Main GUI application
├── windows_harris.py       # Window definitions and Database
├── analysis.py             # Signal analysis and recommendations
├── requirements.txt        # Python dependencies
└── README.md              # This file
```

## Reference

### Primary Source
Harris, F. J. (1978). On the use of windows for harmonic analysis with the 
discrete Fourier transform. Proceedings of the IEEE, 66(1), 51-83.

### The Paper (Included)
The complete paper is provided in this repository. Key sections:
- Table I: Comprehensive window comparison
- Section IV: Figures of merit and performance metrics
- Section V: Classic and specialized windows
- Section VI: Practical harmonic analysis examples

## Applications

This tool is useful for:
- Learning about window functions
- Understanding spectral analysis fundamentals
- Optimizing signal processing pipelines
- Teaching signal processing concepts
- Comparing window performance empirically

## Troubleshooting

### "ModuleNotFoundError: No module named 'PyQt5'"
```bash
pip install PyQt5
```

### Application crashes on startup
Ensure all dependencies are installed:
```bash
pip install -r requirements.txt --upgrade
```

### Plots not showing
Try updating matplotlib:
```bash
pip install matplotlib --upgrade
```

## Contributing

Feel free to extend this application with:
- Additional windows from literature
- More advanced analysis features
- Export functionality (save plots, data)
- Signal import/export features
- Custom window design tools

## License

This educational tool implements concepts from the Harris (1978) paper.

## Author Notes

This application was created to make the powerful concepts from Harris's seminal 1978 paper accessible and interactive. The paper remains relevant and essential for anyone working in digital signal processing, spectral analysis, or signal detection.

The interactive nature of this tool allows intuitive understanding of concepts that are often difficult to grasp from theory alone. By experimenting with different signals and windows, users can develop intuition about the fundamental trade-offs in spectral analysis.

---

**Enjoy exploring windows in signal processing!**
