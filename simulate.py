{\rtf1\ansi\ansicpg950\cocoartf2870
\cocoatextscaling0\cocoaplatform0{\fonttbl\f0\fswiss\fcharset0 Helvetica;}
{\colortbl;\red255\green255\blue255;}
{\*\expandedcolortbl;;}
\paperw11900\paperh16840\margl1440\margr1440\vieww29200\viewh18460\viewkind0
\pard\tx720\tx1440\tx2160\tx2880\tx3600\tx4320\tx5040\tx5760\tx6480\tx7200\tx7920\tx8640\pardirnatural\partightenfactor0

\f0\fs24 \cf0 import numpy as np\
import pandas as pd\
import matplotlib.pyplot as plt\
\
# 1. \uc0\u35373 \u23450 \u20098 \u25976 \u31278 \u23376 \u33287 \u27169 \u25836 \u21443 \u25976 \
SEED = 42\
np.random.seed(SEED)\
\
MEAN_WAIT = 5.0          # \uc0\u24179 \u22343 \u31561 \u24453 \u26178 \u38291  5 \u20998 \u37912 \u65288 \u25351 \u25976 \u20998 \u37197 \u65306 \u21491 \u20559 \u65289 \
SAMPLE_SIZES = [5, 15, 30]\
N_TRIALS = 1000          # \uc0\u27599 \u31278 \u27171 \u26412 \u25976 \u37325 \u35079  1,000 \u32068 \
\
# 2. \uc0\u36914 \u34892 \u27169 \u25836 \u20006 \u33936 \u38598 \u32080 \u26524 \
records = []\
summary_rows = []\
\
for n in SAMPLE_SIZES:\
    # \uc0\u29986 \u29983  shape = (1000, n) \u30340 \u25351 \u25976 \u20998 \u37197 \u38568 \u27231 \u27171 \u26412 \
    samples = np.random.exponential(scale=MEAN_WAIT, size=(N_TRIALS, n))\
    sample_means = samples.mean(axis=1)\
\
    for trial_idx, mean_val in enumerate(sample_means, start=1):\
        records.append(\{\
            "sample_size": n,\
            "trial": trial_idx,\
            "sample_mean_minutes": round(float(mean_val), 4)\
        \})\
\
    # \uc0\u35336 \u31639 \u25688 \u35201 \u32113 \u35336 \u37327 \
    s = pd.Series(sample_means)\
    summary_rows.append(\{\
        "n": n,\
        "mean_of_means": round(float(s.mean()), 4),\
        "std_of_means (SE)": round(float(s.std(ddof=1)), 4),\
        "theoretical_SE": round(MEAN_WAIT / np.sqrt(n), 4),\
        "skewness": round(float(s.skew()), 4),\
        "min": round(float(s.min()), 4),\
        "max": round(float(s.max()), 4)\
    \})\
\
# 3. \uc0\u23384 \u25104  CSV \u27284 \u26696 \
df = pd.DataFrame(records)\
csv_filename = "cafe_wait_simulation.csv"\
df.to_csv(csv_filename, index=False, encoding="utf-8-sig")\
\
summary_df = pd.DataFrame(summary_rows)\
print("=== \uc0\u27169 \u25836 \u32080 \u26524 \u25688 \u35201 \u32113 \u35336  ===")\
print(summary_df.to_string(index=False))\
print(f"\\n\uc0\u24050 \u23559  \{len(df)\} \u31558 \u27169 \u25836 \u32080 \u26524 \u20786 \u23384 \u33267  \{csv_filename\}")\
\
# 4. \uc0\u32362 \u35069 \u30452 \u26041 \u22294 \
fig, axes = plt.subplots(1, 3, figsize=(15, 4.5), sharex=True, sharey=False)\
colors = ["#c49a6c", "#8d6e63", "#5c4033"]\
\
for ax, n, color in zip(axes, SAMPLE_SIZES, colors):\
    subset = df[df["sample_size"] == n]["sample_mean_minutes"]\
    ax.hist(subset, bins=30, color=color, edgecolor="white", alpha=0.9)\
    ax.axvline(MEAN_WAIT, color="#d9534f", linestyle="--", linewidth=1.8, label="\uc0\u27597 \u39636 \u24179 \u22343  (5 \u20998 )")\
    ax.set_title(f"Sample Size n = \{n\}\\n(1,000 trials)", fontsize=12, fontweight="bold")\
    ax.set_xlabel("Sample Mean Wait Time (min)")\
    ax.set_ylabel("Frequency")\
    ax.legend(loc="upper right", fontsize=9)\
    ax.grid(axis="y", linestyle=":", alpha=0.5)\
\
fig.suptitle("Cafe Queue Waiting Time: Distribution of Sample Means (Exponential, mean = 5 min)",\
             fontsize=14, fontweight="bold", y=1.03)\
plt.tight_layout()\
\
img_filename = "clt_histogram.png"\
plt.savefig(img_filename, dpi=150, bbox_inches="tight")\
plt.show()\
print(f"\uc0\u24050 \u23559 \u30452 \u26041 \u22294 \u20786 \u23384 \u33267  \{img_filename\}")}