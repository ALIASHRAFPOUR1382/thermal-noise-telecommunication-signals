import numpy as np
import matplotlib.pyplot as plt

def create_sine_wave(freq_hz, amp, duration_sec, sample_rate_hz):
    """
    Generates a sine wave signal based on specified parameters.

    Parameters:
    - freq_hz: Frequency of the sine wave in Hertz
    - amp: Amplitude of the sine wave
    - duration_sec: Duration of the sine wave in seconds
    - sample_rate_hz: Sampling rate in Hertz

    Returns:
    - A NumPy array representing the sine wave signal
    """
    time_values = np.linspace(0, duration_sec, int(sample_rate_hz * duration_sec), endpoint=False)
    sine_wave = amp * np.sin(2 * np.pi * freq_hz * time_values)
    return sine_wave

def compute_thermal_noise_power(channel_bandwidth_hz, temperature_kelvin):
    """
    Computes the thermal noise power using the Boltzmann formula.

    Parameters:
    - channel_bandwidth_hz: Bandwidth of the communication channel in Hertz
    - temperature_kelvin: System temperature in Kelvin

    Returns:
    - Thermal noise power in Watts
    """
    boltzmann_constant = 1.38e-23  # Boltzmann constant (J/K)
    thermal_noise_power = boltzmann_constant * temperature_kelvin * channel_bandwidth_hz
    return thermal_noise_power

def apply_thermal_noise(signal, channel_bandwidth_hz, temperature_kelvin, sample_rate_hz):
    """
    Adds simulated thermal noise to a given signal.

    Parameters:
    - signal: Original signal (as a NumPy array)
    - channel_bandwidth_hz: Bandwidth of the communication channel in Hertz
    - temperature_kelvin: System temperature in Kelvin
    - sample_rate_hz: Sampling rate in Hertz

    Returns:
    - A new signal (as a NumPy array) with thermal noise added
    """
    noise_power = compute_thermal_noise_power(channel_bandwidth_hz, temperature_kelvin)
    noise_std_dev = np.sqrt(noise_power)  # Standard deviation of noise
    gaussian_noise = np.random.normal(0, noise_std_dev, len(signal))  # Gaussian noise
    noisy_signal = signal + gaussian_noise
    return noisy_signal

def visualize_effect_of_thermal_noise():
    """
    Simulates and visualizes the impact of thermal noise on a sine wave signal.
    """
    # Signal and noise parameters
    signal_frequency = 5  # Hz
    signal_amplitude = 1  # Unit
    signal_duration = 1  # Second
    sampling_rate = 1000  # Hz
    communication_bandwidth = 10000  # Hz
    system_temperature = 300  # Kelvin

    # Generate the original sine wave signal
    clean_signal = create_sine_wave(signal_frequency, signal_amplitude, signal_duration, sampling_rate)

    # Add thermal noise to the original signal
    noisy_signal = apply_thermal_noise(clean_signal, communication_bandwidth, system_temperature, sampling_rate)

    # Plotting the original and noisy signals
    plt.figure(figsize=(12, 6))

    plt.subplot(2, 1, 1)
    plt.plot(clean_signal, color='blue')
    plt.title('Original Signal (Clean)')

    plt.subplot(2, 1, 2)
    plt.plot(noisy_signal, color='orange')
    plt.title('Signal with Added Thermal Noise')

    plt.tight_layout()
    plt.show()

if __name__ == "__main__":
    visualize_effect_of_thermal_noise()
