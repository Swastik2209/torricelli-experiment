# Torricelli's Law Experiment Analysis

![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![NumPy](https://img.shields.io/badge/NumPy-1.21%2B-orange)
![SciPy](https://img.shields.io/badge/SciPy-1.7%2B-green)
![Matplotlib](https://img.shields.io/badge/Matplotlib-3.5%2B-red)
![License](https://img.shields.io/badge/License-MIT-yellow)
![Status](https://img.shields.io/badge/Status-Complete-brightgreen)

A comprehensive experimental analysis of efflux velocity through a small orifice, verifying Torricelli's law and Bernoulli's principle with rigorous error propagation.

## Overview

Torricelli's law states that the speed of efflux of a fluid through a sharp-edged orifice at the bottom of a tank filled to a depth h is the same as the speed that a body (in this case a drop of water) would acquire in falling freely from a height h. This project provides a complete experimental framework for verifying this fundamental principle of fluid dynamics.

The analysis includes measurement of efflux velocities at various heights, statistical fitting to Torricelli's law, verification of Bernoulli's principle, and comprehensive error propagation analysis. The experiment demonstrates key concepts in classical mechanics and fluid dynamics.

## Mathematical Foundation

### Torricelli's Law

Torricelli's law is derived from Bernoulli's principle for an inviscid, incompressible fluid:

$$v = \sqrt{2gh}$$

where:
- $v$ is the efflux velocity (m/s)
- $g$ is the gravitational acceleration (m/s²)
- $h$ is the height of fluid above the orifice (m)

### Bernoulli's Principle

For steady, incompressible, inviscid flow along a streamline:

$$P_1 + \frac{1}{2}\rho v_1^2 + \rho gh_1 = P_2 + \frac{1}{2}\rho v_2^2 + \rho gh_2$$

Applied to the Torricelli experiment:
- Point 1: Free surface ($P_1 = P_{atm}$, $v_1 \approx 0$, $h_1 = h$)
- Point 2: Orifice exit ($P_2 = P_{atm}$, $v_2 = v$, $h_2 = 0$)

This simplifies to Torricelli's law: $v = \sqrt{2gh}$

### Discharge Coefficient

For real fluids with viscosity, the actual velocity is less than theoretical:

$$v_{actual} = C_d \sqrt{2gh}$$

where $C_d$ is the discharge coefficient (typically 0.61 for sharp-edged orifices).

### Reynolds Number

The flow regime is characterized by the Reynolds number:

$$Re = \frac{vd}{\nu}$$

where:
- $d$ is the orifice diameter (m)
- $\nu$ is the kinematic viscosity (m²/s)

For water at 20°C, $\nu \approx 1 \times 10^{-6}$ m²/s.

### Error Propagation

For velocity measurement $v = h/t$:

$$\delta v = v \sqrt{\left(\frac{\delta h}{h}\right)^2 + \left(\frac{\delta t}{t}\right)^2}$$

## Features

- **Torricelli's law verification** through systematic height variation
- **Bernoulli's principle validation** with energy conservation analysis
- **Statistical fitting** with linear regression and goodness-of-fit metrics
- **Error propagation** with comprehensive uncertainty analysis
- **Flow characterization** using Reynolds number calculations
- **Publication-quality visualizations** with residual analysis
- **Discharge coefficient determination** for real fluid effects

## Installation

### Prerequisites

- Python 3.8 or higher
- pip package manager

### Setup

1. Clone the repository:
```bash
git clone https://github.com/swastik-mishra/torricelli-experiment.git
cd torricelli-experiment
```

2. Create a virtual environment (recommended):
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

## Usage

### Basic Analysis

Run the complete analysis with sample data:

```bash
python src/torricelli_analysis.py
```

### Programmatic Usage

```python
from src.torricelli_analysis import TorricelliAnalyzer

# Initialize analyzer
analyzer = TorricelliAnalyzer(g=9.81)

# Calculate theoretical velocity
h = 0.5  # meters
v_theory = analyzer.torricelli_velocity(h)
print(f"Theoretical velocity at {h} m: {v_theory:.3f} m/s")

# Verify Bernoulli's principle
v_measured = 2.8  # m/s (example measurement)
bernoulli = analyzer.bernoulli_verification(h, v_measured)
print(f"Energy conservation error: {bernoulli['Relative_Error_Percent']:.2f}%")

# Error propagation
v, v_err = analyzer.error_propagation_velocity(
    h=0.5, h_err=0.01,  # height ± 1 cm
    t=0.35, t_err=0.01,  # time ± 0.01 s
    d=0.005, d_err=0.0001  # diameter ± 0.1 mm
)
print(f"Measured velocity: {v:.3f} ± {v_err:.3f} m/s")
```

### Custom Data Analysis

```python
import numpy as np
from src.torricelli_analysis import TorricelliAnalyzer

# Your experimental data
heights = np.array([0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 1.0])
velocities = np.array([1.40, 1.98, 2.42, 2.80, 3.13, 3.43, 3.70, 3.96, 4.20, 4.43])
uncertainties = 0.05 * velocities  # 5% uncertainty

# Fit Torricelli's law
analyzer = TorricelliAnalyzer()
fit_results = analyzer.fit_torricelli(heights, velocities)

print(f"Measured g: {fit_results['g_measured']:.4f} m/s²")
print(f"R²: {fit_results['r_squared']:.6f}")

# Create visualizations
analyzer.plot_efflux_analysis(heights, velocities, uncertainties)
```

## Results

### Typical Output

The analysis produces four key visualizations:

1. **Velocity vs Height**: Experimental data with theoretical Torricelli curve
2. **Linear Fit**: $v^2$ vs $h$ for linear regression analysis
3. **Bernoulli Verification**: Energy conservation error for each measurement
4. **Residual Analysis**: Deviations from theoretical predictions

### Performance Metrics

- **Gravitational Acceleration**: Measured g within 1-2% of true value (9.81 m/s²)
- **R² Value**: > 0.99 for good experimental data
- **Energy Conservation**: < 5% error for Bernoulli verification
- **Reynolds Number**: Typically 1000-10000 for water experiments

## Experimental Setup

### Apparatus

- Large water tank with calibrated height markings
- Sharp-edged orifice (5 mm diameter)
- Stopwatch or electronic timer
- Ruler or caliper for height measurement
- Collection vessel for volume measurement

### Procedure

1. Fill tank to measured height h above orifice
2. Release fluid and measure time for volume collection
3. Calculate efflux velocity: $v = Q/A$ where $Q$ is flow rate and $A$ is orifice area
4. Repeat for different heights
5. Analyze data using statistical methods

### Error Sources

- **Measurement errors**: Height, time, and volume uncertainties
- **Viscosity effects**: Real fluid deviation from ideal theory
- **Surface tension**: Meniscus effects at orifice
- **Turbulence**: Non-laminar flow conditions
- **Temperature variations**: Changes in fluid properties

## Technical Details

### Numerical Methods

- **Linear Regression**: Least-squares fitting for $v^2 = 2gh$
- **Error Propagation**: Gaussian error propagation with correlation terms
- **Statistical Analysis**: R², p-values, and confidence intervals

### Visualization

- **Error Bars**: 1σ uncertainties on experimental data
- **Residual Plots**: Analysis of systematic deviations
- **Multi-panel Layout**: Comprehensive analysis in single figure

## Project Structure

```
torricelli-experiment/
├── src/
│   └── torricelli_analysis.py  # Main analysis code
├── README.md                   # This file
├── LICENSE                     # MIT License
├── requirements.txt            # Python dependencies
└── torricelli_analysis.png     # Generated visualization
```

## Dependencies

- **NumPy**: Numerical computing and array operations
- **SciPy**: Statistical analysis and curve fitting
- **Matplotlib**: Visualization and plotting
- **Pandas**: Data manipulation and analysis

## References

1. Torricelli, E. (1643). *De Motu Aquarum*. (Original Italian text)
2. White, F. M. (2011). *Fluid Mechanics*. McGraw-Hill.
3. Munson, B. R., et al. (2013). *Fundamentals of Fluid Mechanics*. Wiley.
4. Feynman, R. P., et al. (1964). *The Feynman Lectures on Physics*. Addison-Wesley.

## Contributing

Contributions are welcome! Please feel free to submit pull requests or open issues for bugs and feature requests.

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/improvement`)
3. Commit your changes (`git commit -am 'Add new feature'`)
4. Push to the branch (`git push origin feature/improvement`)
5. Open a Pull Request

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Author

**Swastik Mishra**
- Physics student at Azim Premji University, Bengaluru
- Course: PHY-205 Experimental Methods
- Email: [swastik.mishra@apu.edu.in](mailto:swastik.mishra@apu.edu.in)

## Acknowledgments

- Faculty guidance from the Department of Physics at Azim Premji University
- Open-source Python scientific computing community
- Torricelli and Bernoulli for the foundational fluid dynamics principles

---

*Built by Swastik Mishra — Physics student at Azim Premji University*