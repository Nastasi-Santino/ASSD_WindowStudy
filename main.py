"""
Interactive Window Analysis GUI based on Harris Paper:
"On the Use of Windows for Harmonic Analysis with the Discrete Fourier Transform"

This application allows interactive exploration of different window functions
and their effects on signal spectral analysis.
"""

import sys
import numpy as np
from PyQt5.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout, 
                             QHBoxLayout, QLabel, QComboBox, QSpinBox, QDoubleSpinBox,
                             QPushButton, QTableWidget, QTableWidgetItem, QTabWidget,
                             QListWidget, QListWidgetItem, QSplitter, QMessageBox)
from PyQt5.QtCore import Qt, pyqtSignal
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure
import matplotlib.pyplot as plt

from windows_harris import (WINDOWS_DB, calculate_window_parameters, 
                            get_window_function, Windowing)
from analysis import SignalAnalyzer, recommend_window

class InteractivePlot(FigureCanvas):
    """Matplotlib canvas embedded in PyQt5"""
    clicked = pyqtSignal(tuple)
    
    def __init__(self, parent=None, width=5, height=4, dpi=100):
        self.fig = Figure(figsize=(width, height), dpi=dpi)
        self.ax = self.fig.add_subplot(111)
        super().__init__(self.fig)
        self.setParent(parent)
        self.mpl_connect('button_press_event', self.on_click)
        
    def on_click(self, event):
        if event.inaxes != self.ax:
            return
        self.clicked.emit((event.xdata, event.ydata))
        
    def plot_signal_spectrum(self, signal, fs, title="Signal Spectrum"):
        """Plot the frequency spectrum of a signal"""
        self.ax.clear()
        N = len(signal)
        freqs = np.fft.fftfreq(N, 1/fs)
        spectrum = np.abs(np.fft.fft(signal))
        
        # Plot only positive frequencies
        positive_freq_idx = freqs >= 0
        self.ax.semilogy(freqs[positive_freq_idx], spectrum[positive_freq_idx])
        self.ax.set_xlabel('Frequency (Hz)')
        self.ax.set_ylabel('Magnitude')
        self.ax.set_title(title)
        self.ax.grid(True, alpha=0.3)
        self.fig.tight_layout()
        self.draw()
        
    def plot_windowed_spectrum(self, signal, window_vals, fs, title="Windowed Spectrum"):
        """Plot the windowed frequency spectrum"""
        self.ax.clear()
        N = len(signal)
        freqs = np.fft.fftfreq(N, 1/fs)
        
        # Apply window
        windowed_signal = signal * window_vals
        spectrum = np.abs(np.fft.fft(windowed_signal))
        
        # Plot only positive frequencies
        positive_freq_idx = freqs >= 0
        self.ax.semilogy(freqs[positive_freq_idx], spectrum[positive_freq_idx])
        self.ax.set_xlabel('Frequency (Hz)')
        self.ax.set_ylabel('Magnitude')
        self.ax.set_title(title)
        self.ax.grid(True, alpha=0.3)
        self.fig.tight_layout()
        self.draw()
        
    def plot_window_shape(self, window_vals, N, title="Window Function"):
        """Plot the window shape in time domain"""
        self.ax.clear()
        self.ax.plot(np.arange(N), window_vals, linewidth=1.5)
        self.ax.set_xlabel('Sample')
        self.ax.set_ylabel('Amplitude')
        self.ax.set_title(title)
        self.ax.grid(True, alpha=0.3)
        self.fig.tight_layout()
        self.draw()


class WindowParametersTable(QTableWidget):
    """Table displaying Harris paper parameters for selected window"""
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setColumnCount(2)
        self.setHorizontalHeaderLabels(['Parameter', 'Value'])
        self.setMaximumHeight(400)
        
    def load_parameters(self, window_name):
        """Load and display parameters for a window"""
        if window_name not in WINDOWS_DB:
            return
            
        params = WINDOWS_DB[window_name]['parameters']
        self.setRowCount(len(params))
        
        row = 0
        for param_name, param_value in params.items():
            # Parameter name
            item_name = QTableWidgetItem(param_name)
            item_name.setFlags(item_name.flags() & ~Qt.ItemIsEditable)
            self.setItem(row, 0, item_name)
            
            # Parameter value
            if isinstance(param_value, float):
                value_str = f"{param_value:.4f}"
            else:
                value_str = str(param_value)
            item_value = QTableWidgetItem(value_str)
            item_value.setFlags(item_value.flags() & ~Qt.ItemIsEditable)
            self.setItem(row, 1, item_value)
            
            row += 1
        
        self.resizeColumnsToContents()


class SignalComponentsList(QListWidget):
    """List of signal components (frequency + amplitude pairs)"""
    
    components_changed = pyqtSignal(list)
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self.components = []  # List of (frequency, amplitude) tuples
        self.itemDoubleClicked.connect(self.edit_component)
        self.setMaximumHeight(200)
        
    def add_component(self, freq, ampl):
        """Add a frequency component"""
        self.components.append((freq, ampl))
        self.update_display()
        self.components_changed.emit(self.components)
        
    def remove_selected(self):
        """Remove selected component"""
        for item in self.selectedItems():
            idx = self.row(item)
            if 0 <= idx < len(self.components):
                del self.components[idx]
        self.update_display()
        self.components_changed.emit(self.components)
        
    def update_display(self):
        """Update list display"""
        self.clear()
        for i, (freq, ampl) in enumerate(self.components):
            item_text = f"Component {i+1}: {freq:.2f} Hz, Amplitude: {ampl:.4f}"
            self.addItem(item_text)
            
    def edit_component(self, item):
        """Edit selected component (future enhancement)"""
        pass
    
    def get_components(self):
        """Get current components"""
        return self.components.copy()


class MainWindow(QMainWindow):
    """Main application window"""
    
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Harris Window Analysis - Interactive Signal Processing Tool")
        self.setGeometry(100, 100, 1600, 1000)
        
        # Initialize signal parameters
        self.N = 512  # Number of samples
        self.fs = 1000  # Sampling frequency (Hz)
        self.signal = None
        self.current_window = None
        self.window_params = {}
        
        # Initialize UI
        self.init_ui()
        self.generate_test_signal()
        
    def init_ui(self):
        """Initialize the user interface"""
        # Main widget and layout
        main_widget = QWidget()
        self.setCentralWidget(main_widget)
        main_layout = QHBoxLayout(main_widget)
        
        # ===== LEFT PANEL: CONTROLS =====
        left_panel = QWidget()
        left_layout = QVBoxLayout(left_panel)
        left_panel.setMaximumWidth(350)
        
        # --- Signal Parameters ---
        left_layout.addWidget(QLabel("<b>Signal Parameters</b>"))
        
        # Number of samples
        layout_N = QHBoxLayout()
        layout_N.addWidget(QLabel("Number of Samples (N):"))
        self.spinbox_N = QSpinBox()
        self.spinbox_N.setRange(64, 4096)
        self.spinbox_N.setValue(self.N)
        self.spinbox_N.setSingleStep(64)
        self.spinbox_N.valueChanged.connect(self.on_N_changed)
        layout_N.addWidget(self.spinbox_N)
        left_layout.addLayout(layout_N)
        
        # Sampling frequency
        layout_fs = QHBoxLayout()
        layout_fs.addWidget(QLabel("Sampling Freq (Hz):"))
        self.spinbox_fs = QSpinBox()
        self.spinbox_fs.setRange(1, 10000)
        self.spinbox_fs.setValue(int(self.fs))
        self.spinbox_fs.valueChanged.connect(self.on_fs_changed)
        layout_fs.addWidget(self.spinbox_fs)
        left_layout.addLayout(layout_fs)
        
        # --- Signal Components ---
        left_layout.addWidget(QLabel("<b>Signal Components</b>"))
        left_layout.addWidget(QLabel("Click on spectrum to add, double-click list to edit:"))
        
        self.components_list = SignalComponentsList()
        self.components_list.components_changed.connect(self.on_components_changed)
        left_layout.addWidget(self.components_list)
        
        # Component input
        layout_add = QHBoxLayout()
        layout_add.addWidget(QLabel("Freq (Hz):"))
        self.spinbox_freq = QDoubleSpinBox()
        self.spinbox_freq.setRange(0, 5000)
        self.spinbox_freq.setValue(100)
        layout_add.addWidget(self.spinbox_freq)
        
        layout_add.addWidget(QLabel("Ampl:"))
        self.spinbox_ampl = QDoubleSpinBox()
        self.spinbox_ampl.setRange(0.001, 10)
        self.spinbox_ampl.setValue(1.0)
        self.spinbox_ampl.setSingleStep(0.1)
        layout_add.addWidget(self.spinbox_ampl)
        left_layout.addLayout(layout_add)
        
        # Buttons
        layout_buttons = QHBoxLayout()
        btn_add = QPushButton("Add")
        btn_add.clicked.connect(self.add_component)
        layout_buttons.addWidget(btn_add)
        
        btn_remove = QPushButton("Remove")
        btn_remove.clicked.connect(self.components_list.remove_selected)
        layout_buttons.addWidget(btn_remove)
        
        btn_clear = QPushButton("Clear All")
        btn_clear.clicked.connect(self.clear_components)
        layout_buttons.addWidget(btn_clear)
        left_layout.addLayout(layout_buttons)
        
        # --- Window Selection ---
        left_layout.addWidget(QLabel("<b>Window Selection</b>"))
        left_layout.addWidget(QLabel("Choose window from Harris paper:"))
        
        self.combo_window = QComboBox()
        window_names = sorted(WINDOWS_DB.keys())
        self.combo_window.addItems(window_names)
        self.combo_window.currentTextChanged.connect(self.on_window_changed)
        left_layout.addWidget(self.combo_window)
        
        # Recommendation button
        btn_recommend = QPushButton("Recommend Best Window")
        btn_recommend.clicked.connect(self.recommend_window_for_signal)
        left_layout.addWidget(btn_recommend)
        
        # Update button
        btn_update = QPushButton("Update Plots")
        btn_update.clicked.connect(self.update_plots)
        left_layout.addWidget(btn_update)
        
        left_layout.addStretch()
        
        # ===== CENTER/RIGHT PANEL: TABS =====
        right_widget = QTabWidget()
        
        # --- Tab 1: Signal Spectrum ---
        tab_spectrum = QWidget()
        tab_spectrum_layout = QVBoxLayout(tab_spectrum)
        
        spectrum_info = QLabel("Click on the plot to add frequency components:")
        tab_spectrum_layout.addWidget(spectrum_info)
        
        self.canvas_spectrum = InteractivePlot(tab_spectrum, width=6, height=5)
        self.canvas_spectrum.clicked.connect(self.on_spectrum_clicked)
        tab_spectrum_layout.addWidget(self.canvas_spectrum)
        
        right_widget.addTab(tab_spectrum, "Original Signal Spectrum")
        
        # --- Tab 2: Windowed Spectrum ---
        tab_windowed = QWidget()
        tab_windowed_layout = QVBoxLayout(tab_windowed)
        
        self.canvas_windowed = InteractivePlot(tab_windowed, width=6, height=5)
        tab_windowed_layout.addWidget(self.canvas_windowed)
        
        right_widget.addTab(tab_windowed, "Windowed Spectrum")
        
        # --- Tab 3: Window Shape ---
        tab_window_shape = QWidget()
        tab_window_shape_layout = QVBoxLayout(tab_window_shape)
        
        self.canvas_window = InteractivePlot(tab_window_shape, width=6, height=5)
        tab_window_shape_layout.addWidget(self.canvas_window)
        
        right_widget.addTab(tab_window_shape, "Window Function (Time Domain)")
        
        # --- Tab 4: Window Parameters ---
        tab_params = QWidget()
        tab_params_layout = QVBoxLayout(tab_params)
        
        tab_params_layout.addWidget(QLabel("Harris Paper Parameters:"))
        self.params_table = WindowParametersTable()
        tab_params_layout.addWidget(self.params_table)
        
        tab_params_layout.addWidget(QLabel("Details:"))
        self.details_text = QLabel()
        self.details_text.setWordWrap(True)
        tab_params_layout.addWidget(self.details_text)
        
        tab_params_layout.addStretch()
        right_widget.addTab(tab_params, "Window Parameters")
        
        # Add to main layout
        main_layout.addWidget(left_panel)
        main_layout.addWidget(right_widget, 1)
        
    def generate_test_signal(self):
        """Generate initial test signal"""
        t = np.arange(self.N) / self.fs
        # Start with 100 Hz component
        self.signal = np.sin(2 * np.pi * 100 * t)
        self.components_list.add_component(100, 1.0)
        self.update_plots()
        
    def on_N_changed(self, value):
        """Handle change in number of samples"""
        self.N = value
        self.generate_signal_from_components()
        
    def on_fs_changed(self, value):
        """Handle change in sampling frequency"""
        self.fs = value
        self.spinbox_freq.setMaximum(self.fs / 2)
        self.generate_signal_from_components()
        
    def add_component(self):
        """Add a new frequency component manually"""
        freq = self.spinbox_freq.value()
        ampl = self.spinbox_ampl.value()
        self.components_list.add_component(freq, ampl)
        self.generate_signal_from_components()
        
    def clear_components(self):
        """Clear all components"""
        self.components_list.components = []
        self.components_list.update_display()
        self.signal = np.zeros(self.N)
        self.update_plots()
        
    def on_components_changed(self, components):
        """Handle change in signal components"""
        self.generate_signal_from_components()
        
    def generate_signal_from_components(self):
        """Generate signal from component list"""
        t = np.arange(self.N) / self.fs
        self.signal = np.zeros(self.N)
        
        for freq, ampl in self.components_list.get_components():
            self.signal += ampl * np.sin(2 * np.pi * freq * t)
        
        self.update_plots()
        
    def on_spectrum_clicked(self, coords):
        """Handle click on spectrum plot to add component"""
        if coords[0] is None or coords[0] < 0:
            return
        freq = coords[0]
        self.spinbox_freq.setValue(freq)
        
    def on_window_changed(self, window_name):
        """Handle window selection change"""
        self.current_window = window_name
        if window_name in WINDOWS_DB:
            self.window_params = WINDOWS_DB[window_name]['parameters'].copy()
            self.params_table.load_parameters(window_name)
            
            # Update details
            details = WINDOWS_DB[window_name].get('description', '')
            self.details_text.setText(details)
            
        self.update_plots()
        
    def update_plots(self):
        """Update all plots"""
        if self.signal is None or len(self.signal) == 0:
            return
        
        # Plot original spectrum
        self.canvas_spectrum.plot_signal_spectrum(
            self.signal, self.fs, 
            title="Original Signal Spectrum"
        )
        
        # Plot windowed spectrum if window selected
        if self.current_window:
            window_vals = get_window_function(self.current_window, self.N)
            self.canvas_windowed.plot_windowed_spectrum(
                self.signal, window_vals, self.fs,
                title=f"Windowed Spectrum ({self.current_window})"
            )
            
            # Plot window shape
            self.canvas_window.plot_window_shape(
                window_vals, self.N,
                title=f"Window Function: {self.current_window}"
            )
            
    def recommend_window_for_signal(self):
        """Recommend the best window for current signal"""
        if not self.components_list.get_components():
            QMessageBox.warning(self, "Warning", "Please add at least one component first!")
            return
        
        # Analyze signal
        analyzer = SignalAnalyzer(self.signal, self.fs)
        recommendation = recommend_window(analyzer, self.components_list.get_components())
        
        msg = f"Recommended Window: <b>{recommendation['window']}</b>\n\n"
        msg += f"Reason: {recommendation['reason']}\n\n"
        msg += f"Score: {recommendation['score']:.4f}\n\n"
        msg += f"Key advantage: {recommendation['advantage']}"
        
        QMessageBox.information(self, "Window Recommendation", msg)
        
        # Select the recommended window
        self.combo_window.setCurrentText(recommendation['window'])


def main():
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())


if __name__ == '__main__':
    main()
