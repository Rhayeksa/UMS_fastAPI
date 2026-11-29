
import subprocess
import sys

answer = input("Apakah Anda ingin menjalankan FastAPI? [y/n]: ").strip().lower()

if answer in ("y", "yes"):
    try:
        subprocess.run(["fastapi", "run"], check=True)
    except KeyboardInterrupt:
        print("\nFastAPI dihentikan.")
    except subprocess.CalledProcessError as e:
        print(f"FastAPI gagal dijalankan (exit code: {e.returncode}).")
else:
    print("FastAPI startup dibatalkan.")
    sys.exit(0)
