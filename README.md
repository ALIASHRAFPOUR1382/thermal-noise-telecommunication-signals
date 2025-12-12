# The Effect of Thermal Noise on Signals in Telecommunication Systems

A Python simulation project that demonstrates and visualizes the impact of thermal noise on communication signals. This project implements the theoretical foundations of thermal noise in telecommunication systems using the Boltzmann constant and provides practical visualization tools.

## 📋 Table of Contents

- [Overview](#overview)
- [Features](#features)
- [Theory](#theory)
- [Requirements](#requirements)
- [Installation](#installation)
- [Usage](#usage)
- [Project Structure](#project-structure)
- [Functions Documentation](#functions-documentation)
- [Examples](#examples)
- [Results](#results)
- [Contributing](#contributing)
- [License](#license)

## 🎯 Overview

Thermal noise, also known as Johnson-Nyquist noise, is a fundamental limitation in telecommunication systems. It arises from the random motion of charge carriers in conductors and is present in all electronic systems. This project simulates how thermal noise affects signal quality in communication channels, providing both theoretical calculations and visual representations.

The simulation generates clean sine wave signals and then adds thermal noise based on physical parameters such as channel bandwidth and system temperature, allowing users to observe the degradation of signal quality.

## ✨ Features

- **Signal Generation**: Create sine wave signals with customizable frequency, amplitude, duration, and sampling rate
- **Thermal Noise Calculation**: Compute thermal noise power using the Boltzmann formula
- **Noise Application**: Add realistic thermal noise to signals based on physical parameters
- **Visualization**: Compare original and noisy signals with side-by-side plots
- **Educational**: Understand the fundamental principles of thermal noise in telecommunication systems

## 📚 Theory

### Thermal Noise Power

Thermal noise power is calculated using the following formula:

```
P_noise = k × T × B
```

Where:
- `k` = Boltzmann constant (1.38 × 10⁻²³ J/K)
- `T` = System temperature in Kelvin
- `B` = Channel bandwidth in Hertz

### Signal-to-Noise Ratio (SNR)

The quality of a signal in the presence of noise is often measured by the Signal-to-Noise Ratio:

```
SNR = P_signal / P_noise
```

Higher SNR values indicate better signal quality, while lower values indicate more significant noise interference.

## 🔧 Requirements

- Python 3.6 or higher
- NumPy (for numerical computations)
- Matplotlib (for visualization)

## 📦 Installation

1. Clone this repository:
```bash
git clone https://github.com/yourusername/The_effect_of_thermal_noise_on_signals_in_telecommunication_systems.git
cd The_effect_of_thermal_noise_on_signals_in_telecommunication_systems
```

2. Install required packages:
```bash
pip install numpy matplotlib
```

Or create a `requirements.txt` file and install:
```bash
pip install -r requirements.txt
```

## 🚀 Usage

### Basic Usage

Run the main script to visualize the effect of thermal noise:

```bash
python The_effect_of_thermal_noise_on_signals_in_telecommunication_systems.py
```

This will generate two plots:
1. **Original Signal (Clean)**: The pure sine wave without noise
2. **Signal with Added Thermal Noise**: The same signal corrupted by thermal noise

### Custom Parameters

You can modify the parameters in the `visualize_effect_of_thermal_noise()` function:

```python
signal_frequency = 5          # Hz - Frequency of the sine wave
signal_amplitude = 1          # Unit - Amplitude of the signal
signal_duration = 1           # Second - Duration of the signal
sampling_rate = 1000          # Hz - Sampling rate
communication_bandwidth = 10000  # Hz - Channel bandwidth
system_temperature = 300      # Kelvin - System temperature (room temp ≈ 300K)
```

### Using Functions Individually

You can also use the functions independently in your own code:

```python
from The_effect_of_thermal_noise_on_signals_in_telecommunication_systems import (
    create_sine_wave,
    compute_thermal_noise_power,
    apply_thermal_noise
)

# Create a signal
signal = create_sine_wave(freq_hz=10, amp=2, duration_sec=2, sample_rate_hz=1000)

# Calculate thermal noise power
noise_power = compute_thermal_noise_power(
    channel_bandwidth_hz=5000,
    temperature_kelvin=300
)

# Add noise to signal
noisy_signal = apply_thermal_noise(
    signal=signal,
    channel_bandwidth_hz=5000,
    temperature_kelvin=300,
    sample_rate_hz=1000
)
```

## 📁 Project Structure

```
The_effect_of_thermal_noise_on_signals_in_telecommunication_systems/
│
├── The_effect_of_thermal_noise_on_signals_in_telecommunication_systems.py
│   └── Main simulation script with all functions
│
├── README.md
│   └── This file - project documentation
│
└── requirements.txt (optional)
    └── Python package dependencies
```

## 📖 Functions Documentation

### `create_sine_wave(freq_hz, amp, duration_sec, sample_rate_hz)`

Generates a sine wave signal based on specified parameters.

**Parameters:**
- `freq_hz` (float): Frequency of the sine wave in Hertz
- `amp` (float): Amplitude of the sine wave
- `duration_sec` (float): Duration of the sine wave in seconds
- `sample_rate_hz` (float): Sampling rate in Hertz

**Returns:**
- `numpy.ndarray`: Array representing the sine wave signal

### `compute_thermal_noise_power(channel_bandwidth_hz, temperature_kelvin)`

Computes the thermal noise power using the Boltzmann formula.

**Parameters:**
- `channel_bandwidth_hz` (float): Bandwidth of the communication channel in Hertz
- `temperature_kelvin` (float): System temperature in Kelvin

**Returns:**
- `float`: Thermal noise power in Watts

### `apply_thermal_noise(signal, channel_bandwidth_hz, temperature_kelvin, sample_rate_hz)`

Adds simulated thermal noise to a given signal.

**Parameters:**
- `signal` (numpy.ndarray): Original signal
- `channel_bandwidth_hz` (float): Bandwidth of the communication channel in Hertz
- `temperature_kelvin` (float): System temperature in Kelvin
- `sample_rate_hz` (float): Sampling rate in Hertz

**Returns:**
- `numpy.ndarray`: Signal with thermal noise added

### `visualize_effect_of_thermal_noise()`

Simulates and visualizes the impact of thermal noise on a sine wave signal. This function generates plots comparing the original clean signal with the noisy version.

## 💡 Examples

### Example 1: High Temperature Effect

To see the effect of higher system temperature:

```python
system_temperature = 500  # Higher temperature = more noise
```

### Example 2: Different Bandwidths

To observe how bandwidth affects noise:

```python
communication_bandwidth = 20000  # Wider bandwidth = more noise
```

### Example 3: Multiple Signals

You can create and compare multiple signals:

```python
signal1 = create_sine_wave(5, 1, 1, 1000)
signal2 = create_sine_wave(10, 1, 1, 1000)

noisy1 = apply_thermal_noise(signal1, 10000, 300, 1000)
noisy2 = apply_thermal_noise(signal2, 10000, 300, 1000)
```

## 📊 Results

When you run the simulation, you will see:

1. **Clean Signal Plot**: A smooth sine wave representing the original signal without any noise
2. **Noisy Signal Plot**: The same signal with thermal noise added, showing visible distortion and amplitude variations

The visualization helps understand:
- How thermal noise affects signal quality
- The relationship between temperature, bandwidth, and noise power
- The practical implications for telecommunication system design

## 🤝 Contributing

Contributions are welcome! If you'd like to contribute:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📄 License

This project is open source and available under the MIT License.

## 👤 Author

[Your Name]

## 🙏 Acknowledgments

- Based on the fundamental principles of thermal noise in telecommunication systems
- Uses the Johnson-Nyquist noise model
- Educational project for understanding signal processing and noise theory

---

**Note**: This is an educational simulation project. For real-world telecommunication system design, additional factors such as other noise sources, channel characteristics, and modulation schemes should be considered.

