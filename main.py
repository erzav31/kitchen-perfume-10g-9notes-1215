import os

ENTRY = """Kitchen Belle, 10g concentrate (inspired-by, public notes only)
Weigh fragrance oils: blackcurrant 0.6g, pear 0.8g, iris 1.2g, jasmine 1.0g, orange blossom 0.8g, praline 1.6g, vanilla 1.4g, patchouli 0.6g, tonka bean 1.0g (=10.0g).
1) Add base first (praline, vanilla, tonka, patchouli) to a clean glass bottle, swirl 30s. 2) Add heart (iris, jasmine, orange blossom), swirl. 3) Add top (pear, blackcurrant) last. 4) Pour in 40g perfumer's alcohol for a 50g, 20% blend; cap and shake 1 min.
Macerate 14 days in a dark cupboard, shake 10s daily; rest 48h, then strain only if cloudy. Spray on fabric first: sweet pear-berry over powdery iris, drying to praline-vanilla warmth.
Patch test: dab 1 drop diluted blend inside elbow, wait 24h; skip use if redness or itching, never apply to broken skin."""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
