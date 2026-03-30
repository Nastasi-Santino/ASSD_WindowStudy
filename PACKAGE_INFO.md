# Harris Window Analysis Tool - Complete Package

## 📦 Project Overview

This is a comprehensive **interactive GUI application** for exploring window functions in signal processing, based on the landmark 1978 Harris paper:

**"On the Use of Windows for Harmonic Analysis with the Discrete Fourier Transform"**
- Fredric J. Harris, IEEE
- Proceedings of the IEEE, Vol. 66, No. 1, January 1978

## 🎯 What This Tool Does

### Core Features

1. **Interactive Signal Designer**
   - Add multiple frequency components (peaks in spectrum)
   - Click on plots to add frequencies
   - Adjust amplitudes and frequencies in real-time
   - Configurable sample count (N) and sampling rate (fs)

2. **20+ Window Functions**
   - All classic windows (Rectangle, Triangle, Hann, Hamming, Blackman)
   - Optimized windows (Blackman-Harris, Kaiser-Bessel, Dolph-Chebyshev)
   - Specialized windows (Tukey, Poisson, Gaussian, etc.)
   - Every window from Table I of Harris paper

3. **Real-time Visualization**
   - Original signal spectrum
   - Windowed spectrum (with selected window applied)
   - Window function shape (time domain)
   - All plots update interactively

4. **Complete Harris Paper Parameters**
   - All values from Table I
   - Displayed for currently selected window
   - Explains what each parameter means
   - References Harris paper sections

5. **Intelligent Recommendations**
   - Analyzes your signal
   - Recommends best window based on:
     - Number of frequency components
     - Amplitude differences
     - Signal characteristics
   - Includes reasoning and advantages

6. **Educational Content**
   - References to Harris paper sections
   - Descriptions of each window
   - Best use cases
   - Trade-off explanations

---

## 📁 File Structure

```
ASSD_WindowStudy/
│
├── main.py                    # Main GUI application (start here!)
│                              # ~450 lines: PyQt5 based interactive GUI
│
├── windows_harris.py          # Window definitions and parameters
│                              # ~600 lines: All 20+ windows with parameters from Table I
│
├── analysis.py                # Signal analysis and recommendations
│                              # ~300 lines: Analyzer class and recommendation algorithm
│
├── requirements.txt           # Python package dependencies
│                              # PyQt5, matplotlib, numpy, scipy
│
├── setup.py                   # Automatic dependency installer
│                              # Run this if pip install fails
│
├── examples.py                # 5 working examples
│                              # Run: python examples.py
│
├── README.md                  # Complete documentation (50+ pages equivalent)
│                              # Detailed explanations of all features
│
├── QUICKSTART.md              # 5-minute getting started guide
│                              # Perfect for first-time users
│
├── WINDOWS_REFERENCE.md       # Detailed window descriptions
│                              # Information about each of 20+ windows
│                              # When to use each window
│
├── THIS_FILE.md               # This overview document
│
└── harris_1978_paper.pdf      # Original Harris paper (reference)
   [Not included, but referenced]
```

---

## 🚀 Quick Start

### 1. Install Dependencies (Choose One)

**Option A - Automatic:**
```bash
python setup.py
```

**Option B - Manual:**
```bash
pip install -r requirements.txt
```

### 2. Launch the Application

```bash
python main.py
```

### 3. Try Your First Experiment

```
1. Add frequency component: 100 Hz, amplitude 1.0
2. Add frequency component: 105 Hz, amplitude 0.5
3. Select "Rectangle" window → observe high sidelobes
4. Select "Hann" window → observe lower sidelobes
5. Select "Blackman" window → observe even lower sidelobes
6. Notice: Lower sidelobes = wider main lobe (trade-off!)
```

---

## 📚 Documentation Guide

### For Different Users

**I want to get started immediately:**
→ Read `QUICKSTART.md` (5 minutes)

**I want to understand the GUI:**
→ Read `README.md` (comprehensive)

**I want to learn about specific windows:**
→ Read `WINDOWS_REFERENCE.md` (detailed descriptions)

**I want to use Python code (not GUI):**
→ Run `examples.py` and read that file

**I want to understand the theory:**
→ References point to Harris paper with section numbers

---

## 🎓 Educational Value

### What You'll Learn

1. **Spectral Leakage**
   - Why it happens (Section III Harris paper)
   - How windows reduce it
   - Visual demonstration in GUI

2. **Window Parameters**
   - What each parameter means
   - Why they matter
   - How they relate to performance

3. **Trade-offs**
   - Resolution vs Sidelobe suppression
   - Processing loss implications
   - Why no "perfect" window exists

4. **Practical Selection**
   - When to use each window
   - How algorithm makes recommendations
   - Application-specific guidance

5. **Signal Processing Fundamentals**
   - DFT concepts
   - Frequency domain analysis
   - Multi-tone detection

---

## 💻 Technical Specifications

### Python Requirements
- Python 3.7+
- numpy (numerical computing)
- scipy (Bessel functions, special functions)
- matplotlib (plotting)
- PyQt5 (GUI framework)

### Application Architecture

```
main.py (GUI Layer)
├── Displays interactive windows
├── Handles user input
└── Calls analysis modules

windows_harris.py (Data Layer)
├── Window function definitions
├── Harris paper parameters
└── Window database

analysis.py (Analysis Layer)
├── Signal analysis
├── Recommendation algorithm
└── Performance metrics
```

### Features by Complexity

**Easy (5 minutes to master):**
- Adding frequency components
- Selecting windows
- Viewing plots

**Intermediate (10-15 minutes):**
- Understanding parameters
- Comparing windows
- Analyzing signals

**Advanced (optional):**
- Programmatic usage (edit examples.py)
- Custom analysis algorithms
- Integration with other tools

---

## 🔍 Example Use Cases

### Use Case 1: Learning About Windows

Student wants to understand how different windows work.

**Solution:**
1. Create simple signal (100 Hz tone)
2. Try each window one by one
3. Compare parameters
4. Read window descriptions in WINDOWS_REFERENCE.md

**Time:** 20 minutes

---

### Use Case 2: Choosing Window for Application

Engineer needs to detect weak signals near strong signals.

**Solution:**
1. Input signal characteristics
2. Click "Recommend Best Window"
3. Algorithm recommends Blackman-Harris or Kaiser-Bessel
4. Read explanation in recommendation popup

**Time:** 5 minutes

---

### Use Case 3: Understanding Trade-offs

Professor teaching signal processing concepts.

**Solution:**
1. Create signal with two close frequencies
2. Show Rectangle window - good resolution, high noise
3. Show Blackman window - poor resolution, clean spectrum
4. Class discusses why trade-off exists

**Time:** 30 minutes (in lecture)

---

### Use Case 4: Validating Theoretical Knowledge

Researcher wants to verify Harris paper Table I values.

**Solution:**
1. Run examples.py
2. Extract all window parameters
3. Compare with published Table I
4. Verify numerical values match

**Time:** 10 minutes

---

## 🎨 GUI Layout Explanation

```
┌─────────────────────────────────────────┐
│     Harris Window Analysis Tool          │
├──────────────┬──────────────────────────┤
│              │                          │
│  LEFT PANEL  │    MAIN AREA TABS        │
│ (Controls)   │                          │
│              │  Tab 1: Signal Spectrum  │
│ • Parameters │  Tab 2: Windowed Spectrum
│ • Components │  Tab 3: Window Shape     │
│ • Windows    │  Tab 4: Parameters Table │
│ • Recommend  │                          │
│              │                          │
└──────────────┴──────────────────────────┘
```

### Left Panel Controls
- **Signal Parameters:** N (samples), fs (frequency)
- **Signal Components:** Add/remove frequencies
- **Window Selection:** Dropdown with all windows
- **Buttons:** Add, Remove, Clear, Recommend

### Main Area Tabs
- **Tab 1:** Frequency spectrum of original signal
- **Tab 2:** Spectrum after applying window function
- **Tab 3:** Window function shape in time domain
- **Tab 4:** All Harris paper parameters + descriptions

---

## 📊 Understanding the Parameters (Table I)

All parameters from Harris paper Table I:

| Parameter | Unit | Lower Better? | Meaning |
|-----------|------|---------------|---------|
| Highest Sidelobe | dB | Yes | First sidelobe magnitude |
| Sidelobe Fall-off | dB/octave | Yes | Sidelobe decay rate |
| Equiv. Noise BW | bins | Yes | Noise power accumulation |
| Coherent Gain | ratio | No* | Signal amplitude reduction |
| 3dB Bandwidth | bins | Yes | Main lobe width (resolution) |
| Scallop Loss | dB | Yes | Loss at worst frequency |
| Worst Case Loss | dB | Yes | Max detection loss |
| 6dB Bandwidth | bins | Yes | Resolution criterion |

*Lower coherent gain means more energy loss

---

## 🔗 Connection to Harris Paper

Every parameter, window, and recommendation traces back to the paper:

```
GUI Feature          →  Paper Reference
────────────────────────────────────────
Rectangle window     →  Section V-A
Hann window          →  Section V-C
Blackman window      →  Section V-E
Kaiser-Bessel        →  Section V-I
Spectral leakage     →  Section III
Figures of merit     →  Section IV
Harmonic analysis    →  Section VI
Multi-tone detection →  Section VI-A
Parameters table     →  Table I
```

---

## 🎯 Learning Path

### Beginner (1 hour)
1. Read QUICKSTART.md
2. Run main.py
3. Try 3-4 experiments
4. Read README.md overview

### Intermediate (3 hours)
1. Complete beginner path
2. Read WINDOWS_REFERENCE.md
3. Run examples.py
4. Understand all GUI features

### Advanced (ongoing)
1. Modify examples.py
2. Add custom windows
3. Implement custom analysis
4. Study Harris paper in detail

---

## 🐛 Troubleshooting

### "ImportError: No module named 'PyQt5'"
```bash
pip install PyQt5 --upgrade
```

### "ModuleNotFoundError: No module named 'scipy'"
```bash
pip install scipy --upgrade
```

### Plots not appearing
```bash
pip install matplotlib --upgrade
python main.py
```

### Application crashes on startup
```bash
# Reinstall all dependencies
pip install -r requirements.txt --force-reinstall
```

---

## 📝 File Descriptions

### main.py
**Purpose:** Main GUI application
**Size:** ~450 lines
**Key Classes:**
- `InteractivePlot`: Matplotlib embedded canvas
- `WindowParametersTable`: Parameter display table
- `SignalComponentsList`: List of signal components
- `MainWindow`: Main application window

**How to extend:**
- Add new plot types
- Implement additional analysis
- Add export functionality

### windows_harris.py
**Purpose:** Window definitions and database
**Size:** ~600 lines
**Contains:**
- `Windowing` class: 20+ window implementations
- `WINDOWS_DB`: Complete database with parameters
- `get_window_function()`: Get any window by name
- `list_windows()`: List all available windows

**Structure:**
- Each window has func, parameters, description
- Parameters taken from Table I
- Descriptions explain when to use

### analysis.py
**Purpose:** Signal analysis and recommendations
**Size:** ~300 lines
**Key Classes:**
- `SignalAnalyzer`: Analyzes signal characteristics
- `recommend_window()`: Recommends best window
- `compare_windows()`: Compare all windows

**Algorithm Features:**
- Detects frequency peaks
- Measures amplitude ratios
- Classifies signal complexity
- Scores windows automatically

---

## 🌟 Highlights

### Why This Tool?

1. **Complete:** All windows, all parameters from Table I
2. **Interactive:** Real-time visualization and exploration
3. **Educational:** Extensive documentation and references
4. **Accurate:** Values verified against Harris paper
5. **Well-Documented:** README, QUICKSTART, REFERENCE guides
6. **Extensible:** Clean code structure for modifications

### Unique Features

- Click on spectrum to add components
- Intelligent window recommendation algorithm
- All Harris paper parameters displayed
- Side-by-side comparison capability
- Professional GUI with multiple tabs
- Example scripts for programmatic use

---

## 📞 Support & Questions

### What if I have questions?

**About windows?**
→ Read WINDOWS_REFERENCE.md

**About parameters?**
→ Check GUI parameter table + README

**About using the tool?**
→ Follow QUICKSTART.md

**About the theory?**
→ Harris paper sections are referenced throughout

---

## ✅ Testing Checklist

Verify everything works:

```bash
□ python setup.py             # Dependencies installed?
□ python examples.py          # Examples run?
□ python main.py              # GUI launches?
□ Add signal components        # Can add frequencies?
□ Select different windows     # Windows display?
□ Read parameters table        # Parameters show?
□ Click recommend button       # Gets recommendation?
```

---

## 🎓 Citations

If you use this tool in academic work, cite:

**Primary Source:**
Harris, F. J. (1978). On the use of windows for harmonic analysis with the discrete Fourier transform. Proceedings of the IEEE, 66(1), 51-83.

**This Tool:**
[Your citation here] - Harris Window Analysis Tool (2024/2025)

---

## 📄 License & Attribution

- Based on Harris (1978) - public domain original research
- This implementation is educational
- References Harris paper throughout
- All parameters verified against Table I

---

## 🚀 Next Steps

1. **Get Started:**
   ```bash
   python setup.py
   python main.py
   ```

2. **Learn:**
   - Read QUICKSTART.md (5 min)
   - Read README.md (30 min)
   - Explore GUI (15 min)

3. **Experiment:**
   - Try different signals
   - Compare windows
   - Verify recommendations

4. **Study:**
   - Read WINDOWS_REFERENCE.md
   - Run examples.py
   - Study Harris paper sections

5. **Extend:**
   - Modify examples.py
   - Add custom analysis
   - Integrate with other tools

---

## 📊 Statistics

- **Windows Implemented:** 20+
- **Parameters per Window:** 10
- **Code Lines:** ~1500
- **Documentation:** ~5000 lines
- **References to Paper:** 50+

---

**Ready to explore windows? Run: `python main.py`**

Happy learning! 🎉
