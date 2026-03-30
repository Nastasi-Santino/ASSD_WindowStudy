# Quick Start Guide

## 5-Minute Setup

### 1. Install Python Dependencies

```bash
# Run the setup helper
python setup.py

# OR manually install
pip install -r requirements.txt
```

### 2. Launch the Application

```bash
python main.py
```

## First Steps

### Create Your First Signal

1. **Set Parameters:**
   - Number of Samples (N): Keep at 512 (default)
   - Sampling Frequency (fs): Keep at 1000 Hz

2. **Add Components:**
   - Add Frequency: 100 Hz, Amplitude: 1.0
   - Click "Add" button
   - Add Frequency: 110 Hz, Amplitude: 0.5
   - Click "Add" button

3. **View Results:**
   - Click on "Original Signal Spectrum" tab
   - See the two frequency peaks at 100 Hz and 110 Hz

### Select Different Windows

1. **Try Rectangle Window:**
   - Select "Rectangle" from dropdown
   - Look at "Windowed Spectrum" tab
   - Note the high sidelobes

2. **Try Hann Window:**
   - Select "Hann" from dropdown
   - Compare with Rectangle
   - Notice much lower sidelobes but wider main lobe

3. **Try Blackman Window:**
   - Select "Blackman" from dropdown
   - Even lower sidelobes than Hann
   - But widest main lobe

### Compare Parameters

1. Click on "Window Parameters" tab
2. You'll see all Harris paper parameters:
   ```
   Highest Sidelobe Level (dB): -32        [How many dB down from peak]
   Sidelobe Fall-off (dB/octave): -18      [How fast sidelobes decrease]
   Equivalent Noise Bandwidth: 1.50         [Noise accumulation factor]
   3.0dB Bandwidth: 1.44                    [Main lobe width]
   Worst Case Processing Loss: 3.18         [Signal loss at worst position]
   ```

### Get a Window Recommendation

1. Click "Recommend Best Window" button
2. Algorithm analyzes your signal
3. Recommends optimal window based on:
   - Number of components
   - Amplitude differences
   - Signal characteristics

## Understanding What You're Seeing

### Graph 1: Original Signal Spectrum
- Shows your raw signal
- Peaks indicate frequency components you added
- No window applied yet

### Graph 2: Windowed Spectrum
- Same signal but with window applied
- Window reduces leakage
- Sidelobe levels depend on which window you chose

### Graph 3: Window Function
- Shows what the window looks like in time domain
- Rectangular: sharp edges (high sidelobes)
- Hann: smooth rounded edges (low sidelobes)
- Different shapes = different spectral characteristics

## Classic Experiments

### Experiment 1: Sidelobe Effect
```
1. Add component at 100 Hz
2. Switch between Rectangle and Hann
3. Notice how Rectangle shows much more "noise" around peaks
4. This noise comes from sidelobes (Harris paper Figure 10)
```

### Experiment 2: Resolution Trade-off
```
1. Add components at 100 Hz and 105 Hz (close together)
2. Try Rectangle window - good resolution
3. Try Blackman window - worse resolution but cleaner
4. This demonstrates the fundamental trade-off
```

### Experiment 3: Amplitude Sensitivity
```
1. Add 100 Hz (amplitude 1.0) - strong signal
2. Add 150 Hz (amplitude 0.01) - weak signal
3. Try Rectangle - weak signal hidden by sidelobes
4. Try Blackman - weak signal now visible
5. This is the main advantage discussed in Harris paper Section VI
```

## Key Concepts

### Spectral Leakage (Harris Paper Section III)
When your frequency doesn't match a DFT bin, energy spreads across spectrum
→ **Window solution:** Taper data to smooth out the discontinuity

### Processing Loss (Harris Paper Section IV-B)
All windows reduce detected signal amplitude
→ **Trade-off:** Lower sidelobes require more smoothing = more loss

### Equivalent Noise Bandwidth (Harris Paper Section IV-A)
Indicates how much noise power the window accumulates
→ **Lower ENBW is better** for detecting signals in noise

### Resolution (Harris Paper Section IV-G)
Main lobe width determines if two close frequencies can be separated
→ **3dB Bandwidth column** in parameters table shows this

## Common Tasks

### Task 1: Find window for noisy measurements
1. Add multiple components across frequency range
2. Vary amplitudes randomly
3. Click "Recommend Best Window"
→ Usually recommends Hann or Blackman

### Task 2: Detect weak signal hidden by strong signal
1. Add strong component (e.g., 100 Hz, amplitude 1.0)
2. Add weak component (e.g., 95 Hz, amplitude 0.01)
3. Try Rectangle - weak signal disappears
4. Try Blackman-Harris - weak signal becomes visible
→ Demonstrates Section VI-A of Harris paper

### Task 3: Compare all windows side-by-side
1. Keep same signal configuration
2. Cycle through all windows
3. Watch how parameters change in table
4. Observe spectral plot changes
→ Builds intuition about parameter meaning

## Understanding Harris Paper Table I

The "Window Parameters" tab shows Table I from the paper.

**Key columns explained:**

| Parameter | Meaning | Lower/Higher |
|-----------|---------|--------------|
| Highest Sidelobe | First sidelobe magnitude in dB | **Lower is better** |
| ENBW | Noise bandwidth in bins | **Lower is better** |
| 3.0dB BW | Main lobe width | **Lower = better resolution** |
| Scallop Loss | Loss when tone between bins | **Lower is better** |
| Worst Case Loss | Maximum signal detection loss | **Lower is better** |

## Troubleshooting

**Q: Application won't start**
```bash
# Try updating packages
pip install -r requirements.txt --upgrade
python main.py
```

**Q: Plots not appearing**
```bash
# Update matplotlib
pip install matplotlib --upgrade
```

**Q: Can't add components**
```
Make sure: Set N > 64, fs > 100
Then try Add or click spectrum
```

**Q: What frequencies can I add?**
```
Max frequency = fs / 2 (Nyquist limit)
For fs=1000 Hz, max is 500 Hz
Set higher fs for higher frequencies
```

## Next Steps

1. **Run Examples**: `python examples.py` for programmatic usage
2. **Read Full README**: `README.md` for comprehensive documentation
3. **Study Harris Paper**: Included in repository PDF
4. **Experiment Freely**: Try different signal combinations
5. **Create Your Own**: Modify examples.py for custom analysis

## References

**Harris, F. J. (1978)**. "On the Use of Windows for Harmonic Analysis with the Discrete Fourier Transform." 
Proceedings of the IEEE, 66(1), 51-83.

This paper is the foundation for everything in this tool. Key sections:
- **Section III**: Spectral Leakage (why windows are needed)
- **Section IV**: Figures of Merit (what parameters mean)
- **Section V**: Classic Windows (all window definitions)
- **Section VI**: Harmonic Analysis (practical examples)

---

**Ready to explore? Run: `python main.py`**
