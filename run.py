import sys

try:
    import botprsocial
except ImportError:
    print("[!] Modul belum di-build. Jalankan dulu: python setup.py build_ext --inplace")
    sys.exit(1)

if __name__ == "__main__":
    botprsocial.main()
