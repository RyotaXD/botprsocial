import os
import subprocess
import sys


def _ensure_compiled() -> None:
	if sys.version_info < (3, 7):
		print("[ERROR] Wajib menggunakan Python 3.7 atau lebih baru.")
		sys.exit(1)

	try:
		import botprsocial  # noqa: F401
		return
	except ImportError:
		pass

	base_dir = os.path.dirname(os.path.abspath(__file__))
	setup_path = os.path.join(base_dir, "setup.py")
	if not os.path.isfile(setup_path):
		print("[ERROR] File setup.py tidak ditemukan untuk kompilasi modul.")
		sys.exit(1)

	py_ver = f"{sys.version_info.major}.{sys.version_info.minor}"
	print(f"[*] Menyiapkan modul C++ untuk Python {py_ver} (sekali saja)...")
	res = subprocess.run(
		[sys.executable, setup_path, "build_ext", "--inplace"],
		cwd=base_dir,
	)
	if res.returncode != 0:
		print("[ERROR] Gagal mengompilasi modul C++. Pastikan g++/clang dan python-dev terpasang.")
		sys.exit(1)


if __name__ == "__main__":
	_ensure_compiled()
	import botprsocial as core
	try:
		core.main()
	except KeyboardInterrupt:
		os.system("clear" if os.name != "nt" else "cls")
		sys.exit(0)
    
