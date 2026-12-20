
import geopandas as gpd
import matplotlib.pyplot as plt
from matplotlib.patches import Patch

# 1. Load the 10 district boundaries
telangana = gpd.read_file("telangana_districts.geojson")

# 2. Sample seven-day warning data
# These are demonstration values, NOT actual IMD forecasts.

forecast = {
    "Day 1": ["ADILABAD", "KHAMMAM", "HYDERABAD"],
    "Day 2": ["ADILABAD", "NIZAMABAD", "WARANGAL"],
    "Day 3": ["KHAMMAM", "NALGONDA", "RANGAREDDY"],
    "Day 4": ["HYDERABAD", "MEDAK", "MAHABUBNAGAR"],
    "Day 5": ["ADILABAD", "WARANGAL", "KARIMNAGAR", "KHAMMAM"],
    "Day 6": ["NIZAMABAD", "NALGONDA", "HYDERABAD"],
    "Day 7": ["RANGAREDDY", "MAHABUBNAGAR", "WARANGAL"]
}

# 3. Calculate warning frequency for each district
telangana["warning_days"] = telangana["D_N"].apply(
    lambda district: sum(
        district in districts
        for districts in forecast.values()
    )
)

# 4. Find districts warned at least once
covered_districts = [
    district
    for district in telangana["D_N"]
    if district in set(
        name
        for districts in forecast.values()
        for name in districts
    )
]

# 5. Calculate which days each district received warnings
warning_day_labels = {}

for district in telangana["D_N"]:
    days = [
        day.replace("Day ", "D")
        for day, districts in forecast.items()
        if district in districts
    ]
    warning_day_labels[district] = ", ".join(days)


# ------------------------------------------------
# MAP 1: SEVEN-DAY FORECAST MAPS
# ------------------------------------------------

fig, axes = plt.subplots(2, 4, figsize=(18, 11))
axes = axes.flatten()

for i, (day, districts) in enumerate(forecast.items()):

    ax = axes[i]

    colors = telangana["D_N"].apply(
        lambda name: "#E53935"
        if name in districts
        else "#B7DCEB"
    )

    telangana.plot(
        ax=ax,
        color=colors,
        edgecolor="black",
        linewidth=0.6
    )

    for _, district in telangana.iterrows():
        point = district.geometry.representative_point()

        ax.annotate(
            district["D_N"],
            (point.x, point.y),
            ha="center",
            fontsize=5
        )

    ax.set_title(day, fontsize=12, fontweight="bold")
    ax.set_axis_off()

# Remove the unused eighth panel
fig.delaxes(axes[7])

legend = [
    Patch(facecolor="#E53935", label="Warning"),
    Patch(facecolor="#B7DCEB", label="No Warning")
]

fig.legend(handles=legend, loc="lower center", ncol=2)

fig.suptitle(
    "TELANGANA - 7 DAY WEATHER FORECAST",
    fontsize=17,
    fontweight="bold"
)

plt.tight_layout(rect=[0, 0.07, 1, 0.94])
plt.savefig("01_Seven_Day_Forecast.png", dpi=300)
plt.show()


# ------------------------------------------------
# MAP 2: WARNING FREQUENCY MAP
# ------------------------------------------------

fig, ax = plt.subplots(figsize=(10, 10))

telangana.plot(
    column="warning_days",
    cmap="YlOrRd",
    linewidth=0.8,
    edgecolor="black",
    legend=True,
    vmin=0,
    vmax=7,
    ax=ax,
    legend_kwds={
        "label": "Number of warning days",
        "shrink": 0.65
    }
)

for _, district in telangana.iterrows():
    point = district.geometry.representative_point()

    ax.annotate(
        f'{district["D_N"]}\n{district["warning_days"]} days',
        (point.x, point.y),
        ha="center",
        fontsize=6
    )

ax.set_title(
    "TELANGANA - WARNING FREQUENCY MAP",
    fontsize=15,
    fontweight="bold"
)

ax.set_axis_off()
plt.tight_layout()
plt.savefig("02_Warning_Frequency.png", dpi=300)
plt.show()


# ------------------------------------------------
# MAP 3: WARNING COVERAGE MAP
# ------------------------------------------------

fig, ax = plt.subplots(figsize=(10, 10))

coverage_colors = telangana["D_N"].apply(
    lambda name: "#E53935"
    if name in covered_districts
    else "#B7DCEB"
)

telangana.plot(
    ax=ax,
    color=coverage_colors,
    edgecolor="black",
    linewidth=0.8
)

for _, district in telangana.iterrows():

    point = district.geometry.representative_point()
    name = district["D_N"]

    days = warning_day_labels[name]

    label = f"{name}\n{days}" if days else name

    ax.annotate(
        label,
        (point.x, point.y),
        ha="center",
        fontsize=6
    )

ax.set_title(
    "TELANGANA - WEATHER WARNING COVERAGE MAP",
    fontsize=15,
    fontweight="bold"
)

legend = [
    Patch(facecolor="#E53935", label="Warned at least once"),
    Patch(facecolor="#B7DCEB", label="No warning")
]

ax.legend(handles=legend, loc="lower right")
ax.set_axis_off()

plt.tight_layout()
plt.savefig("03_Warning_Coverage.png", dpi=300)
plt.show()


# ------------------------------------------------
# FINAL SUMMARY
# ------------------------------------------------

print("\nIMD WEATHER MAP GENERATION COMPLETED")
print("------------------------------------")

print("Total districts:", len(telangana))
print("Total forecast days:", len(forecast))

print("\nDistrict-wise warning frequency:")

for _, district in telangana.iterrows():
    print(
        district["D_N"],
        ":", district["warning_days"], "days"
    )

print("\nDistricts covered by warnings:", len(covered_districts))

print("\nThree map images saved successfully!")
