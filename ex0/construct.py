# ************************************************************************* #
#                                                                           #
#                                                      :::      ::::::::    #
#  construct.py                                      :+:      :+:    :+:    #
#                                                  +:+ +:+         +:+      #
#  By: qdecross <qdecross@student.42.fr>         +#+  +:+       +#+         #
#                                              +#+#+#+#+#+   +#+            #
#  Created: 2026/02/12 10:40:24 by qdecross        #+#    #+#               #
#  Updated: 2026/02/12 13:52:07 by qdecross        ###   ########.fr        #
#                                                                           #
# ************************************************************************* #

"""Environment helper that reports whether the script runs inside a virtual
environment and prints guidance for creating/using one.

This small utility inspects the Python runtime and prints helpful messages to
the console. When run outside a virtual environment it prints instructions to
create and activate one. When run inside a virtual environment it prints the
environment name and installation path.

Usage:
    python construct.py
"""

import sys
import os
import site


def main() -> None:
    """Main entry point.

    Determines whether the current Python process is running inside a virtual
    environment and prints status and guidance to stdout.

    Behavior:
        - If running in the global interpreter (no venv): prints instructions
          for creating and activating a virtual environment.
        - If running inside a venv: prints the environment name, path and the
          package installation site.

    Returns:
        None
    """

    if sys.prefix == sys.base_prefix:
        print("\nMATRIX STATUS: You're still plugged in\n")
        print(f"Current Python: {sys.executable}")
        print("Virtual Environment: None detected")

        print("\nWARNING: You're in the global environment!")
        print("The machines can see everything you install.")

        print("\nTo enter the construct, run:")
        print("python -m venv matrix_env")
        print("source matrix_env/bin/activate # On Unix")
        print("matrix_env")
        print("Scripts")
        print("activate # On Windows")
        print("\nThen run this program again.\n")

    else:
        print("\nMATRIX STATUS: Welcome to the construct")
        print(f"\nCurrent Python: {sys.executable}")

        venv_name: str = os.path.basename(sys.prefix)
        print(f"Virtual Environment: {venv_name}")
        print(f"Environment Path: {sys.prefix}")

        print("\nSUCCESS: You're in an isolated environment!")
        print("Safe to install packages without affecting the global system.")

        print("\nPackage installation path:")
        print(f"{site.getsitepackages()[0]}\n")


if __name__ == "__main__":
    main()
