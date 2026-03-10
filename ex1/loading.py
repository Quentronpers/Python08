# ************************************************************************* #
#                                                                           #
#                                                      :::      ::::::::    #
#  loading.py                                        :+:      :+:    :+:    #
#                                                  +:+ +:+         +:+      #
#  By: qdecross <qdecross@student.42.fr>         +#+  +:+       +#+         #
#                                              +#+#+#+#+#+   +#+            #
#  Created: 2026/02/12 11:33:29 by qdecross        #+#    #+#               #
#  Updated: 2026/03/10 10:52:42 by qdecross        ###   ########.fr        #
#                                                                           #
# ************************************************************************* #

"""Example utilities to generate, process and visualize simulated data.

This module:
    - checks for required dependencies;
    - generates simulated data (sine wave + noise);
    - constructs a pandas DataFrame and saves a matplotlib figure.

Usage:
        python loading.py
"""

import sys
import importlib


def visualize_results(df: object) -> None:
    """Plot and save a figure from a DataFrame.

    Args:
        df (pandas.DataFrame): DataFrame containing the columns
            'Time' and 'Signal_Strength'.

    Returns:
        None

    Notes:
        The image file is saved as 'matrix_analysis.png'.
    """
    import matplotlib.pyplot as plt  # type: ignore

    print("Generating visualization...\n")

    plt.figure(figsize=(10, 6))

    plt.plot(df['Time'], df['Signal_Strength'],  # type: ignore
             label='Neo Signal',
             color='green', alpha=0.7)

    plt.title("Matrix System Integrity Analysis")
    plt.xlabel("Time Cycle")
    plt.ylabel("Anomaly Level")
    plt.legend()
    plt.grid(True, linestyle='--', alpha=0.3)

    output_file = "matrix_analysis.png"
    plt.savefig(output_file)
    print("Analysis complete!")
    print(f"Results saved to: {output_file}")


def process_data(time_axis: object,
                 data: object) -> object:
    """Build a ``pandas.DataFrame`` from two arrays.

    Args:
        time_axis (array-like): Time axis (X values).
        data (array-like): Corresponding signal values (Y values).

    Returns:
        pandas.DataFrame: DataFrame with 'Time' and 'Signal_Strength'
            columns.
    """
    import pandas  # type: ignore

    data_frame = pandas.DataFrame({
        'Time': time_axis,
        'Signal_Strength': data
    })

    return data_frame


def generate_data(n_samples: int) -> tuple:
    """Generate simulated (noisy sine) data.

    Args:
        n_samples (int): Number of samples to generate. Must be a positive
            integer.

    Returns:
        tuple: ``(time_axis, matrix_data)`` where:
            - ``time_axis`` is a ``numpy.ndarray`` of time coordinates;
            - ``matrix_data`` is a ``numpy.ndarray`` containing the noisy
              sine wave.

    Raises:
        ValueError: If ``n_samples`` is not a positive integer.
    """
    import numpy  # type: ignore

    print(f"Processing {n_samples} data points...")

    time_axis = numpy.linspace(0, 100, n_samples)
    signal = numpy.sin(time_axis)
    noise = numpy.random.normal(0, 0.2, n_samples)
    matrix_data = signal + noise

    return time_axis, matrix_data


def check_dependency(package_name: str) -> bool:
    """Check for the presence of a Python package by attempting to import it.

    Args:
        package_name (str): Name of the module to check (e.g. 'numpy').

    Returns:
        bool: ``True`` if the module can be imported, ``False`` otherwise.

    Notes:
        Prints a status message including the package version if available.
    """
    try:
        lib = importlib.import_module(package_name)
        version = getattr(lib, '__version__', 'unknown')
        print(f"[OK] {package_name} ({version})")
        return True

    except ImportError:
        print(f"[ERROR] {package_name} not found.")
        return False


def main() -> None:
    """Main entry point.

    Checks required dependencies, generates and analyzes data, and then
    creates the visualization.
    """

    print("\nLOADING STATUS: Loading programs...\n")

    required = ['pandas', 'numpy', 'matplotlib', 'requests']
    missing = []

    print("Checking dependencies:")
    for package in required:
        if not check_dependency(package):
            missing.append(package)

    if missing:
        print("\nCRITICAL ERROR: The following modules are missing: "
              f"{', '.join(missing)}")
        print("Please install them using: pip install -r requirements.txt")
        sys.exit(1)

    print("\nAnalyzing Matrix data...")

    visualize_results(process_data(*generate_data(1000)))


if __name__ == "__main__":
    main()
