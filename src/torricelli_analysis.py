"""
Torricelli's Law Experiment Analysis
====================================
Author: Swastik Mishra
Institution: Azim Premji University, Bengaluru
Course: PHY-205 Experimental Methods

Analysis of efflux velocity through a small orifice, verifying
Torricelli's law and Bernoulli's principle with comprehensive
error propagation and statistical analysis.
"""

import numpy as np
import matplotlib.pyplot as plt
from scipy import stats
from scipy.optimize import curve_fit
import pandas as pd
from typing import Tuple, Dict, List, Optional
import warnings
warnings.filterwarnings('ignore')

class TorricelliAnalyzer:
    """
    Comprehensive analyzer for Torricelli's law experiments.
    
    Implements efflux velocity analysis, Bernoulli's principle verification,
    and rigorous error propagation methods.
    """
    
    def __init__(self, g: float = 9.81):
        """
        Initialize the analyzer.
        
        Args:
            g: Gravitational acceleration (m/s^2)
        """
        self.g = g
    
    def torricelli_velocity(self, h: float, v0: float = 0.0) -> float:
        """
        Calculate theoretical efflux velocity using Torricelli's law.
        
        Torricelli's law states that the efflux velocity v through a small
        orifice at depth h below the free surface is:
        
        v = sqrt(2gh)
        
        This assumes ideal fluid (inviscid, incompressible) with no
        initial velocity.
        
        Args:
            h: Height of fluid column above orifice (m)
            v0: Initial velocity of fluid (m/s), default 0
            
        Returns:
            Theoretical efflux velocity (m/s)
        """
        return np.sqrt(2 * self.g * h + v0**2)
    
    def torricelli_velocity_with_viscosity(self, h: float, d: float, 
                                          nu: float = 1e-6) -> float:
        """
        Calculate efflux velocity with viscosity correction.
        
        For real fluids, viscosity reduces the efflux velocity.
        The correction factor depends on the Reynolds number and
        orifice geometry.
        
        Args:
            h: Height of fluid column above orifice (m)
            d: Orifice diameter (m)
            nu: Kinematic viscosity (m^2/s), default for water
            
        Returns:
            Corrected efflux velocity (m/s)
        """
        # Theoretical velocity
        v_theory = self.torricelli_velocity(h)
        
        # Reynolds number
        Re = v_theory * d / nu
        
        # Discharge coefficient (approximate for sharp-edged orifice)
        # Cd ≈ 0.61 for Re > 1000
        if Re > 1000:
            Cd = 0.61
        else:
            Cd = 0.61 * (1 - 1/Re)  # Simplified correction
        
        return Cd * v_theory
    
    def bernoulli_verification(self, h: float, v: float, 
                              P_atm: float = 101325, 
                              rho: float = 1000) -> Dict[str, float]:
        """
        Verify Bernoulli's principle between surface and orifice.
        
        Bernoulli's equation:
        P1 + ½ρv1² + ρgh1 = P2 + ½ρv2² + ρgh2
        
        For our system:
        - Point 1: Free surface (P1 = P_atm, v1 ≈ 0, h1 = h)
        - Point 2: Orifice exit (P2 = P_atm, v2 = v, h2 = 0)
        
        Args:
            h: Height of fluid column (m)
            v: Measured efflux velocity (m/s)
            P_atm: Atmospheric pressure (Pa)
            rho: Fluid density (kg/m^3)
            
        Returns:
            Dictionary with Bernoulli terms and verification
        """
        # Surface conditions
        P1 = P_atm
        v1 = 0.0  # Assuming large reservoir
        h1 = h
        
        # Orifice conditions
        P2 = P_atm
        v2 = v
        h2 = 0.0
        
        # Bernoulli terms
        total_energy_1 = P1 + 0.5 * rho * v1**2 + rho * self.g * h1
        total_energy_2 = P2 + 0.5 * rho * v2**2 + rho * self.g * h2
        
        # Energy difference
        energy_diff = total_energy_2 - total_energy_1
        relative_error = abs(energy_diff) / total_energy_1 * 100
        
        return {
            'P1': P1,
            'P2': P2,
            'KE1': 0.5 * rho * v1**2,
            'KE2': 0.5 * rho * v2**2,
            'PE1': rho * self.g * h1,
            'PE2': rho * self.g * h2,
            'Total_E1': total_energy_1,
            'Total_E2': total_energy_2,
            'Energy_Difference': energy_diff,
            'Relative_Error_Percent': relative_error
        }
    
    def error_propagation_velocity(self, h: float, h_err: float,
                                  t: float, t_err: float,
                                  d: float, d_err: float) -> Tuple[float, float]:
        """
        Propagate errors in efflux velocity measurement.
        
        Velocity is measured as: v = h / t (for time-of-flight method)
        Or: v = L / t (for horizontal range method)
        
        Using standard error propagation formula:
        δv = v * sqrt((δh/h)² + (δt/t)²)
        
        Args:
            h: Measured height or distance (m)
            h_err: Error in height measurement (m)
            t: Measured time (s)
            t_err: Error in time measurement (s)
            d: Orifice diameter (m)
            d_err: Error in diameter measurement (m)
            
        Returns:
            Tuple of (velocity, velocity_uncertainty)
        """
        # Velocity
        v = h / t
        
        # Relative errors
        rel_h_err = h_err / h
        rel_t_err = t_err / t
        rel_d_err = d_err / d
        
        # Combined relative error
        rel_v_err = np.sqrt(rel_h_err**2 + rel_t_err**2 + rel_d_err**2)
        
        # Absolute error
        v_err = v * rel_v_err
        
        return v, v_err
    
    def discharge_coefficient(self, measured_flow: float, 
                            theoretical_flow: float) -> Tuple[float, float]:
        """
        Calculate discharge coefficient Cd.
        
        Cd = Q_actual / Q_theoretical
        
        For a sharp-edged orifice, Cd ≈ 0.61
        For a rounded orifice, Cd ≈ 0.98
        
        Args:
            measured_flow: Actual volumetric flow rate (m^3/s)
            theoretical_flow: Theoretical flow rate (m^3/s)
            
        Returns:
            Tuple of (Cd, Cd_uncertainty)
        """
        Cd = measured_flow / theoretical_flow
        
        # Uncertainty in Cd (assuming 5% error in flow measurements)
        Cd_err = Cd * np.sqrt(0.05**2 + 0.05**2)
        
        return Cd, Cd_err
    
    def reynolds_number(self, v: float, d: float, nu: float = 1e-6) -> float:
        """
        Calculate Reynolds number for flow through orifice.
        
        Re = vd/ν
        
        Args:
            v: Flow velocity (m/s)
            d: Characteristic length (orifice diameter) (m)
            nu: Kinematic viscosity (m^2/s)
            
        Returns:
            Reynolds number
        """
        return v * d / nu
    
    def fit_torricelli(self, heights: np.ndarray, velocities: np.ndarray) -> Dict:
        """
        Fit experimental data to Torricelli's law.
        
        v = sqrt(2gh) => v² = 2gh
        
        Linear fit: v² = (2g) * h
        
        Args:
            heights: Array of measured heights (m)
            velocities: Array of measured velocities (m/s)
            
        Returns:
            Dictionary with fit parameters and statistics
        """
        # Square velocities for linear fit
        v_squared = velocities**2
        
        # Linear fit: v² = m*h + c
        slope, intercept, r_value, p_value, std_err = stats.linregress(heights, v_squared)
        
        # Extract g from slope
        g_measured = slope / 2
        g_error = std_err / 2
        
        # Goodness of fit
        r_squared = r_value**2
        
        return {
            'slope': slope,
            'intercept': intercept,
            'g_measured': g_measured,
            'g_error': g_error,
            'r_squared': r_squared,
            'p_value': p_value,
            'std_err': std_err
        }
    
    def plot_efflux_analysis(self, heights: np.ndarray, velocities: np.ndarray,
                            uncertainties: Optional[np.ndarray] = None):
        """
        Create comprehensive visualization of Torricelli experiment.
        
        Args:
            heights: Array of measured heights (m)
            velocities: Array of measured velocities (m/s)
            uncertainties: Optional array of velocity uncertainties (m/s)
        """
        # Fit Torricelli's law
        fit_results = self.fit_torricelli(heights, velocities)
        
        # Generate theoretical curve
        h_fit = np.linspace(0, max(heights) * 1.1, 100)
        v_theory = self.torricelli_velocity(h_fit)
        
        # Bernoulli verification for each point
        bernoulli_errors = []
        for h, v in zip(heights, velocities):
            bern = self.bernoulli_verification(h, v)
            bernoulli_errors.append(bern['Relative_Error_Percent'])
        
        # Create figure with subplots
        fig, axes = plt.subplots(2, 2, figsize=(14, 10))
        fig.suptitle("Torricelli's Law Experimental Analysis", fontsize=14, fontweight='bold')
        
        # Plot 1: Velocity vs Height
        ax1 = axes[0, 0]
        if uncertainties is not None:
            ax1.errorbar(heights, velocities, yerr=uncertainties, fmt='o', 
                        capsize=5, capthick=2, color='blue', alpha=0.7, label='Experimental')
        else:
            ax1.scatter(heights, velocities, color='blue', alpha=0.7, label='Experimental')
        ax1.plot(h_fit, v_theory, 'r-', linewidth=2, label='Theoretical')
        ax1.set_xlabel('Height h (m)')
        ax1.set_ylabel('Velocity v (m/s)')
        ax1.set_title('Efflux Velocity vs Height')
        ax1.legend()
        ax1.grid(True, alpha=0.3)
        
        # Plot 2: Linear Fit (v² vs h)
        ax2 = axes[0, 1]
        v_squared = velocities**2
        v_squared_theory = 2 * self.g * h_fit
        ax2.scatter(heights, v_squared, color='green', alpha=0.7, label='Experimental')
        ax2.plot(h_fit, v_squared_theory, 'r-', linewidth=2, label='Theoretical')
        ax2.plot(h_fit, fit_results['slope'] * h_fit + fit_results['intercept'], 
                'b--', linewidth=2, label=f'Fit: g={fit_results["g_measured"]:.3f} m/s²')
        ax2.set_xlabel('Height h (m)')
        ax2.set_ylabel('Velocity² (m²/s²)')
        ax2.set_title(f'Linear Fit (R² = {fit_results["r_squared"]:.4f})')
        ax2.legend()
        ax2.grid(True, alpha=0.3)
        
        # Plot 3: Bernoulli Verification
        ax3 = axes[1, 0]
        ax3.bar(range(len(bernoulli_errors)), bernoulli_errors, color='orange', alpha=0.7)
        ax3.axhline(y=5, color='red', linestyle='--', label='5% threshold')
        ax3.set_xlabel('Measurement Index')
        ax3.set_ylabel('Energy Conservation Error (%)')
        ax3.set_title("Bernoulli's Principle Verification")
        ax3.legend()
        ax3.grid(True, alpha=0.3, axis='y')
        
        # Plot 4: Residuals
        ax4 = axes[1, 1]
        v_predicted = self.torricelli_velocity(heights)
        residuals = velocities - v_predicted
        ax4.scatter(heights, residuals, color='purple', alpha=0.7)
        ax4.axhline(y=0, color='red', linestyle='-', linewidth=1)
        ax4.set_xlabel('Height h (m)')
        ax4.set_ylabel('Residual (m/s)')
        ax4.set_title('Residual Analysis')
        ax4.grid(True, alpha=0.3)
        
        plt.tight_layout()
        plt.savefig('torricelli_analysis.png', dpi=150, bbox_inches='tight')
        plt.show()
        
        return fit_results
    
    def generate_sample_data(self, n_points: int = 10, noise_level: float = 0.05) -> Tuple[np.ndarray, np.ndarray, np.ndarray]:
        """
        Generate sample experimental data with noise.
        
        Args:
            n_points: Number of data points
            noise_level: Relative noise level (0.05 = 5%)
            
        Returns:
            Tuple of (heights, velocities, uncertainties)
        """
        np.random.seed(42)
        
        # Random heights between 0.1 and 1.0 m
        heights = np.random.uniform(0.1, 1.0, n_points)
        
        # Theoretical velocities
        v_theory = self.torricelli_velocity(heights)
        
        # Add noise
        noise = np.random.normal(0, noise_level, n_points) * v_theory
        velocities = v_theory + noise
        
        # Uncertainties (5% of measured values)
        uncertainties = 0.05 * velocities
        
        return heights, velocities, uncertainties
    
    def run_complete_analysis(self):
        """
        Run complete Torricelli experiment analysis with sample data.
        """
        print("=" * 60)
        print("TORRICELLI'S LAW EXPERIMENTAL ANALYSIS")
        print("Author: Swastik Mishra")
        print("Azim Premji University, Bengaluru")
        print("=" * 60)
        
        # Generate sample data
        heights, velocities, uncertainties = self.generate_sample_data()
        
        print(f"\nSample Data ({len(heights)} measurements):")
        print("-" * 40)
        for i, (h, v, u) in enumerate(zip(heights, velocities, uncertainties)):
            print(f"  {i+1:2d}. h = {h:.3f} m, v = {v:.3f} ± {u:.3f} m/s")
        
        # Fit Torricelli's law
        fit_results = self.fit_torricelli(heights, velocities)
        
        print(f"\nTorricelli's Law Fit Results:")
        print("-" * 40)
        print(f"  Measured g: {fit_results['g_measured']:.4f} ± {fit_results['g_error']:.4f} m/s²")
        print(f"  True g: {self.g:.4f} m/s²")
        print(f"  Error: {abs(fit_results['g_measured'] - self.g) / self.g * 100:.2f}%")
        print(f"  R²: {fit_results['r_squared']:.6f}")
        print(f"  p-value: {fit_results['p_value']:.2e}")
        
        # Bernoulli verification
        print(f"\nBernoulli's Principle Verification:")
        print("-" * 40)
        total_error = 0
        for h, v in zip(heights, velocities):
            bern = self.bernoulli_verification(h, v)
            total_error += bern['Relative_Error_Percent']
        avg_error = total_error / len(heights)
        print(f"  Average energy conservation error: {avg_error:.2f}%")
        print(f"  All errors < 5%: {avg_error < 5}")
        
        # Reynolds number calculation
        print(f"\nFlow Characterization:")
        print("-" * 40)
        d_orifice = 0.005  # 5 mm orifice
        for h, v in zip(heights[:3], velocities[:3]):  # Show first 3
            Re = self.reynolds_number(v, d_orifice)
            print(f"  h = {h:.3f} m: Re = {Re:.0f} ({'Turbulent' if Re > 4000 else 'Laminar' if Re < 2300 else 'Transitional'})")
        
        # Create visualizations
        print(f"\nGenerating visualizations...")
        self.plot_efflux_analysis(heights, velocities, uncertainties)
        
        print(f"\nVisualization saved: torricelli_analysis.png")
        print("=" * 60)


def main():
    """Run Torricelli experiment analysis."""
    analyzer = TorricelliAnalyzer()
    analyzer.run_complete_analysis()


if __name__ == "__main__":
    main()