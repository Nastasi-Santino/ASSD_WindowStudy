# Testing & Verification Guide

## Pre-Launch Testing

Run these checks before reporting issues:

### Test 1: Python Environment

```bash
# Check Python version
python --version
# Required: 3.7 or higher

# Check pip
pip --version

# Verify in virtual environment (recommended)
python -m venv test_env
source test_env/bin/activate  # On Windows: test_env\Scripts\activate
```

### Test 2: Dependencies

```bash
# Test each import individually
python -c "import numpy; print(f'numpy: {numpy.__version__}')"
python -c "import scipy; print(f'scipy: {scipy.__version__}')"
python -c "import matplotlib; print(f'matplotlib: {matplotlib.__version__}')"
python -c "import PyQt5; print('PyQt5: OK')"
```

Expected output:
```
numpy: 1.19.0 or higher
scipy: 1.5.0 or higher
matplotlib: 3.3.0 or higher
PyQt5: OK
```

### Test 3: Module Imports

```bash
# Test importing our modules
python -c "from windows_harris import WINDOWS_DB, get_window_function; print(f'Windows: {len(WINDOWS_DB)} available')"
python -c "from analysis import SignalAnalyzer, recommend_window; print('Analysis module: OK')"
```

Expected output:
```
Windows: 20+ available
Analysis module: OK
```

---

## Functionality Testing

### Test 4: Window Functions

```python
# Run this Python script
import numpy as np
from windows_harris import WINDOWS_DB, get_window_function

print("Testing window functions...")

N = 512
for window_name in list(WINDOWS_DB.keys())[:5]:  # Test first 5
    w = get_window_function(window_name, N)
    print(f"  {window_name}: min={np.min(w):.4f}, max={np.max(w):.4f}")

print("✓ All windows work!")
```

### Test 5: Signal Analysis

```python
# Run this Python script
import numpy as np
from analysis import SignalAnalyzer, recommend_window

# Create test signal: 100 Hz + 105 Hz
N = 512
fs = 1000
t = np.arange(N) / fs
signal = np.sin(2*np.pi*100*t) + 0.1*np.sin(2*np.pi*105*t)

# Analyze
analyzer = SignalAnalyzer(signal, fs)
components = [(100, 1.0), (105, 0.1)]

# Recommend
rec = recommend_window(analyzer, components)
print(f"Recommended: {rec['window']}")
print(f"Reason: {rec['reason']}")
print("✓ Analysis works!")
```

### Test 6: GUI Launch

```bash
# Launch main application
python main.py
```

Check for:
- ✓ Window opens without errors
- ✓ All tabs visible
- ✓ Controls responsive to mouse clicks
- ✓ Three plots visible (even if empty)

### Test 7: GUI Interactions

In the running GUI application:

**Test 7a: Add Signal Components**
```
1. Set N = 512
2. Set fs = 1000
3. Enter Frequency: 100
4. Enter Amplitude: 1.0
5. Click "Add" button
→ Should appear in components list
```

**Test 7b: View Plots**
```
1. Click "Original Signal Spectrum" tab
2. Should show frequency content
3. Click "Windowed Spectrum" tab
4. Should show reduced spectrum
5. Click "Window Function (Time Domain)" tab
6. Should show window shape
```

**Test 7c: Change Windows**
```
1. Select "Rectangle" from dropdown
2. Check "Windowed Spectrum" tab
3. Select "Hann" from dropdown
4. Compare spectra - Hann should have lower sidelobes
5. Try 2-3 more windows
```

**Test 7d: Get Recommendation**
```
1. Add at least 2 components
2. Click "Recommend Best Window"
3. Dialog should appear with recommendation
4. Should automatically select recommended window
```

**Test 7e: Parameter Display**
```
1. Select any window
2. Click "Window Parameters" tab
3. Should show table with parameters
4. Should show window description
```

---

## Expected Results

### If Everything Works:

```
[✓] Python 3.7+
[✓] numpy installed
[✓] scipy installed
[✓] matplotlib installed
[✓] PyQt5 installed
[✓] windows_harris module loads
[✓] analysis module loads
[✓] 20+ windows available
[✓] GUI launches
[✓] Plots display
[✓] Windows selectable
[✓] Components addable
[✓] Recommendations work
[✓] Parameters display
```

### Console Output:

```
$ python main.py
Qt platform plugin found
Initializing GUI...
Loading windows database...
[GUI Window Opens]
```

---

## Troubleshooting Tests

### Issue: "ModuleNotFoundError"

**Test Command:**
```bash
pip list | grep -E "numpy|scipy|matplotlib|PyQt5"
```

**Fix if missing:**
```bash
pip install -r requirements.txt --upgrade
```

**Verify fix:**
```bash
python -c "import PyQt5; print('OK')"
```

---

### Issue: Plots not showing

**Test:**
```bash
python -c "import matplotlib.pyplot as plt; print(plt.get_backend())"
```

Expected: Qt5Agg or TkAgg (not Agg)

**Fix if wrong:**
```bash
pip install matplotlib --upgrade
python -c "import matplotlib; matplotlib.use('Qt5Agg')"
```

---

### Issue: GUI window won't open

**Test:**
```bash
python -c "from PyQt5.QtWidgets import QApplication; print('PyQt5 OK')"
```

**On Linux, if fails:**
```bash
pip install PyQt5 --upgrade
# May need system dependencies: sudo apt-get install libxkbcommon-x11-0
```

**On Mac, if fails:**
```bash
pip install PyQt5 --upgrade --force-reinstall
```

---

### Issue: Slow performance

**Test:**
```bash
# Time the analysis
import time
from analysis import SignalAnalyzer
import numpy as np

start = time.time()
signal = np.random.randn(4096)
analyzer = SignalAnalyzer(signal, 1000)
end = time.time()
print(f"Analysis time: {end-start:.3f}s")
```

Expected: < 0.1 seconds

**If slow:**
- Reduce N value in GUI
- Close other applications
- Update numpy/scipy packages

---

## Advanced Verification

### Test 8: Verify Harris Parameters

```python
# Compare with Table I of Harris paper
from windows_harris import WINDOWS_DB

windows_to_check = {
    'Rectangle': {
        'sidelobe': -13,
        'enbw': 1.00,
        'loss': 3.92
    },
    'Hann': {
        'sidelobe': -32,
        'enbw': 1.50,
        'loss': 3.18
    },
    'Blackman': {
        'sidelobe': -58,
        'enbw': 1.73,
        'loss': 3.47
    }
}

for window, expected in windows_to_check.items():
    params = WINDOWS_DB[window]['parameters']
    actual_sidelobe = params['Highest Sidelobe Level (dB)']
    actual_enbw = params['Equivalent Noise Bandwidth (bins)']
    actual_loss = params['Worst Case Processing Loss (dB)']
    
    match_sidelobe = actual_sidelobe == expected['sidelobe']
    match_enbw = abs(actual_enbw - expected['enbw']) < 0.01
    match_loss = abs(actual_loss - expected['loss']) < 0.01
    
    status = "✓" if (match_sidelobe and match_enbw and match_loss) else "✗"
    print(f"{status} {window}")
```

### Test 9: Spectral Analysis Correctness

```python
# Verify FFT calculation is correct
import numpy as np
from windows_harris import get_window_function

# Generate known signal
N = 512
fs = 1000
t = np.arange(N) / fs
freq = 100  # 100 Hz tone

signal = np.sin(2*np.pi*freq*t)
window = get_window_function('Hann', N)

# Apply window
windowed = signal * window

# FFT
fft_result = np.abs(np.fft.fft(windowed))
freqs = np.fft.fftfreq(N, 1/fs)

# Find peak
peak_idx = np.argmax(fft_result[:N//2])
peak_freq = freqs[peak_idx]

print(f"Input frequency: {freq} Hz")
print(f"Detected frequency: {peak_freq:.1f} Hz")
print(f"Error: {abs(peak_freq - freq):.1f} Hz")
```

Expected: Peak within 2 Hz of 100 Hz

---

## Performance Benchmarks

### Expected Performance Times:

| Operation | Time | Platform |
|-----------|------|----------|
| Load GUI | <2.0 sec | All |
| Calculate window (N=1024) | <10 ms | All |
| FFT analysis (N=512) | <50 ms | All |
| Recommendation algorithm | <100 ms | All |
| Update all plots | <200 ms | All |
| Switch windows | <100 ms | All |

### Slower on:
- Old computers (>2× times)
- High N values (N=4096)
- VMs or remote connections

---

## Common Test Scenarios

### Scenario 1: Basic Functionality

Time: 5 minutes

```bash
1. python setup.py           # Install
2. python main.py            # Launch
3. Add 100 Hz component     # Add to signal
4. Select Hann              # Try window
5. Click Recommend          # Get advice
6. Close application        # Exit
```

✓ All steps work? Basic functionality OK

---

### Scenario 2: Advanced Functionality

Time: 10 minutes

```bash
1. python main.py
2. Add 3-4 components with different amplitudes
3. Try 5-10 different windows
4. Compare their parameters
5. Read descriptions in "Window Parameters" tab
6. Get recommendations multiple times
```

✓ Everything responsive? Advanced features OK

---

### Scenario 3: Error Recovery

Time: 5 minutes

Test error handling:

```bash
1. Set N to 64 (minimum)
2. Set N to 4096 (maximum)
3. Add component at 499 Hz (fs=1000)
4. Try adding at 501 Hz (beyond Nyquist) - should be limited
5. Remove all components
6. Try getting recommendation (should warn)
```

✓ Graceful error handling works? Error handling OK

---

## Final Checklist

Before declaring setup complete:

```
□ Python 3.7+ installed
□ All 4 packages installed (numpy, scipy, matplotlib, PyQt5)
□ windows_harris.py loads without errors
□ analysis.py loads without errors  
□ main.py launches GUI
□ GUI is responsive
□ Can add signal components
□ Can select windows
□ Plots update correctly
□ Parameters table populates
□ Recommendation works
□ No Python errors in console
□ No warnings about missing modules
□ Example script runs (python examples.py)
```

**If ALL boxes checked:** ✓ **Installation successful!**

**If ANY box unchecked:** See troubleshooting section

---

## Testing Script

Save as `test_all.py`:

```python
#!/usr/bin/env python
"""Quick test of all functionality"""

import sys
import traceback

def test_imports():
    print("Testing imports...", end=" ")
    try:
        import numpy
        import scipy
        import matplotlib
        import PyQt5
        from windows_harris import WINDOWS_DB, get_window_function
        from analysis import SignalAnalyzer, recommend_window
        print("✓")
        return True
    except Exception as e:
        print(f"✗\n  Error: {e}")
        traceback.print_exc()
        return False

def test_windows():
    print("Testing windows...", end=" ")
    try:
        from windows_harris import list_windows, get_window_function
        import numpy as np
        
        windows = list_windows()
        N = 512
        for w in windows:
            window = get_window_function(w, N)
            assert len(window) == N
            assert np.min(window) >= 0
            assert np.max(window) <= 1.1
        
        print(f"✓ ({len(windows)} windows)")
        return True
    except Exception as e:
        print(f"✗\n  Error: {e}")
        return False

def test_analysis():
    print("Testing analysis...", end=" ")
    try:
        from analysis import SignalAnalyzer, recommend_window
        import numpy as np
        
        N = 512
        fs = 1000
        t = np.arange(N) / fs
        signal = np.sin(2*np.pi*100*t)
        
        analyzer = SignalAnalyzer(signal, fs)
        components = [(100, 1.0)]
        rec = recommend_window(analyzer, components)
        
        assert 'window' in rec
        assert 'score' in rec
        print("✓")
        return True
    except Exception as e:
        print(f"✗\n  Error: {e}")
        return False

def main():
    print("Running comprehensive tests...\n")
    
    results = []
    results.append(("Imports", test_imports()))
    results.append(("Windows", test_windows()))
    results.append(("Analysis", test_analysis()))
    
    print("\n" + "="*50)
    passed = sum(1 for _, r in results if r)
    total = len(results)
    
    print(f"Results: {passed}/{total} tests passed")
    
    if passed == total:
        print("✓ All tests passed! Ready to run main.py")
        return 0
    else:
        print("✗ Some tests failed. Check errors above.")
        return 1

if __name__ == '__main__':
    sys.exit(main())
```

Run with:
```bash
python test_all.py
```

---

## Support

If tests fail:

1. **Check error message** - first line usually indicates problem
2. **Search this guide** - likely covered in troubleshooting
3. **Check PACKAGE_INFO.md** - overview and requirements
4. **Reinstall:** `pip install -r requirements.txt --force-reinstall`
5. **Try examples:** `python examples.py` (simpler than GUI)

---

**When all tests pass, you're ready!**

`python main.py` → Enjoy! 🎉
