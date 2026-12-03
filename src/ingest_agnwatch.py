"""
Stage 3: Archival Reverberation Data Ingestion (NGC 5548)
Downloads, cleans, and plots continuum (5100 A) and broad H-beta light curves from AGN Watch.
"""

import os
import urllib.request
import pandas as pd
import matplotlib.pyplot as plt

CONT_URL = "http://www.astronomy.ohio-state.edu/~agnwatch/n5548/lcs/n5548_opt.dat"
HB_URL = "http://www.astronomy.ohio-state.edu/~agnwatch/n5548/lcs/n5548_hb.dat"


def fetch_and_clean(url: str, save_path: str) -> pd.DataFrame:
    """Downloads an AGN Watch light-curve table and filters invalid flux entries."""
    urllib.request.urlretrieve(url, save_path)
    df = pd.read_csv(
        save_path,
        sep=r"\s+",
        comment="#",
        header=None,
        names=["JD_2400000", "flux", "flux_err"],
    )
    return df[df["flux"] > 0].reset_index(drop=True)


def main() -> None:
    os.makedirs("data", exist_ok=True)
    os.makedirs("figures", exist_ok=True)

    df_cont = fetch_and_clean(CONT_URL, "data/n5548_opt.dat")
    df_hb = fetch_and_clean(HB_URL, "data/n5548_hb.dat")
    print(f"Loaded {len(df_cont)} continuum epochs and {len(df_hb)} H-beta epochs.")

    # Slice Year 1 intensive monitoring window (JD 47500 - 47850)
    c_sub = df_cont[(df_cont["JD_2400000"] >= 47500) & (df_cont["JD_2400000"] <= 47850)]
    h_sub = df_hb[(df_hb["JD_2400000"] >= 47500) & (df_hb["JD_2400000"] <= 47850)]

    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(10, 6), sharex=True)

    ax1.errorbar(
        c_sub["JD_2400000"],
        c_sub["flux"],
        yerr=c_sub["flux_err"],
        fmt="o",
        color="black",
        ecolor="gray",
        markersize=3,
        capsize=1.5,
        label="Continuum (5100 Å)",
    )
    ax1.set_ylabel(r"Flux ($10^{-15}\ \mathrm{erg\ s^{-1}\ cm^{-2}\ \AA^{-1}}$)")
    ax1.grid(True, linestyle="--", alpha=0.5)
    ax1.legend(loc="upper right")

    ax2.errorbar(
        h_sub["JD_2400000"],
        h_sub["flux"],
        yerr=h_sub["flux_err"],
        fmt="s",
        color="#b22222",
        ecolor="#f08080",
        markersize=3,
        capsize=1.5,
        label=r"Broad H$\beta$ Line",
    )
    ax2.set_xlabel("Julian Date - 2,400,000")
    ax2.set_ylabel(r"Flux ($10^{-13}\ \mathrm{erg\ s^{-1}\ cm^{-2}}$)")
    ax2.grid(True, linestyle="--", alpha=0.5)
    ax2.legend(loc="upper right")

    plt.suptitle("NGC 5548 Archival Light Curves (AGN Watch Year 1)", fontsize=12)
    plt.tight_layout()
    plt.savefig("figures/ngc5548_raw_lightcurves.png", dpi=300)
    print("Saved figure to figures/ngc5548_raw_lightcurves.png")


if __name__ == "__main__":
    main()
