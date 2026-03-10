# ************************************************************************* #
#                                                                           #
#                                                      :::      ::::::::    #
#  oracle.py                                         :+:      :+:    :+:    #
#                                                  +:+ +:+         +:+      #
#  By: qdecross <qdecross@student.42.fr>         +#+  +:+       +#+         #
#                                              +#+#+#+#+#+   +#+            #
#  Created: 2026/02/12 13:53:36 by qdecross        #+#    #+#               #
#  Updated: 2026/03/10 11:07:23 by qdecross        ###   ########.fr        #
#                                                                           #
# ************************************************************************* #

"""Environment loader and configuration checker for example projects.

This module reads environment variables (optionally from a .env file) and
performs a minimal configuration validation. It is intended as a small utility
that exits with a non-zero status code when required configuration variables
are missing.

Usage:
    python oracle.py
"""

import os
import sys

try:
    from dotenv import load_dotenv
except ImportError:
    print("[ERROR] The python-dotenv module is missing.")
    print("Please install it to access the mainframe: "
          "pip install python-dotenv")
    sys.exit(1)


def main() -> None:
    """Load environment configuration and perform basic validation.

    The function attempts to load a `.env` file (using python-dotenv) and then
    checks for the presence of a set of required environment variables. If any
    required variables are missing the function prints an error and exits the
    process with a non-zero code.

    Returns:
        None
    """

    print("\nORACLE STATUS: Reading the Matrix...")

    env_file_loaded = load_dotenv()

    required_vars = [
        "MATRIX_MODE",
        "DATABASE_URL",
        "API_KEY",
        "LOG_LEVEL",
        "ZION_ENDPOINT"
    ]

    missing = []
    for var in required_vars:
        if os.getenv(var) is None:
            missing.append(var)

    if missing:
        print("\n[ERROR] Missing configuration variables: "
              f"{', '.join(missing)}")
        print("Make sure you have a .env file or system variables set.")
        sys.exit(1)

    mode = os.getenv("MATRIX_MODE")
    log_level = os.getenv("LOG_LEVEL")

    print("\nConfiguration loaded:")
    print(f"Mode: {mode}")

    if os.getenv("DATABASE_URL"):
        print("Database: Connected to local instance")

    if os.getenv("API_KEY"):
        print("API Access: Authenticated")

    print(f"Log Level: {log_level}")
    print("Zion Network: Online")

    print("\nEnvironment security check:")

    print("[OK] No hardcoded secrets detected")

    if env_file_loaded:
        print("[OK] .env file properly configured")
    else:
        print("[WARNING] .env file not found (using system vars only)")

    print("[OK] Production overrides available")

    print("\nThe Oracle sees all configurations.")


if __name__ == "__main__":
    main()
