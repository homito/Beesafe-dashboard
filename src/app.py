"""
# beesafe/src/app.py
This module serves as the main entry point for the Beesafe project.

It initializes and launches the Streamlit dashboard application. The script is designed
to be executed via the command `poetry run beesafe`, as specified in the project's
`pyproject.toml` configuration file.
"""
import sys
#import streamlit.web.cli as stcli

def main():
    """
    Main function to run the Streamlit application.
    This function is executed when the script is run directly. It sets up the command-line arguments
    to launch the Streamlit application located at `src/views/dashboard.py`.
    The command is equivalent to running `streamlit run src/views/dashboard.py` in the terminal.
    """
    sys.argv = ["streamlit", "run", "src/views/dashboard.py"]
    #stcli.main()

if __name__ == "__main__":
    main()
