import sys

try:
	import botprsocial
except ImportError as e:
	print(f"[!] Modul belum di-build ({e}). Jalankan: python setup.py build_ext --inplace")
	sys.exit(1)

if __name__ == "__main__":
	botprsocial.main()
    
