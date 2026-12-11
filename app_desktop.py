"""Entry point used by PyInstaller to build PostPartita.exe (see "Crea o aggiorna app.bat")."""
import sys

from postpartita.desktop import main

if __name__ == "__main__":
    sys.exit(main())
