# Automated Generation of District-wise Weather Forecast and Warning Maps for Telangana

## Project Overview

This project focuses on generating district-wise weather forecast and warning maps for Telangana using Python and geospatial data.

It demonstrates how weather warning information can be processed and visualized geographically to make district-level weather information easier to understand.

The project uses Telangana district boundary data in GeoJSON format and Python geospatial visualization libraries to generate multiple weather warning maps.

## Objectives

- Visualize district-wise weather warnings across Telangana.
- Generate seven-day forecast maps.
- Calculate the warning frequency for each district.
- Identify districts affected by weather warnings during the forecast period.
- Present geographical weather information through clear and informative maps.

## Technologies Used

- **Python** – Data processing and automation.
- **GeoPandas** – Reading and processing geographical boundary data.
- **Matplotlib** – Generating weather maps and visualizations.
- **Shapely** – Geometric and spatial operations.
- **GeoJSON** – Storing Telangana district boundary information.

## Project Structure

```text
IMD-AUTOMATED-MAP-GEN/
│
├── imd_weather_maps.py
├── telangana_districts.geojson
│
├── 01_Seven_Day_Forecast.png
├── 02_Warning_Frequency.png
├── 03_Warning_Coverage.png
└── Telangana_Weather_Warning_Map.png
```

## Generated Map Outputs

### 1. Seven-Day Weather Forecast Map

Generates a set of maps representing district-wise weather warning information across seven forecast days.

![Seven Day Forecast](01_Seven_Day_Forecast.png)

### 2. Weather Warning Frequency Map

Displays how frequently each district appears in the warning data during the seven-day forecast period.

![Warning Frequency](02_Warning_Frequency.png)

### 3. Weather Warning Coverage Map

Highlights districts that have been included in weather warnings at least once during the forecast period.

![Warning Coverage](03_Warning_Coverage.png)

### 4. Telangana Weather Warning Map

A geographical visualization of district-wise weather warning information.

![Telangana Weather Warning Map](Telangana_Weather_Warning_Map.png)

## Methodology

1. Load Telangana district boundary data from a GeoJSON file using GeoPandas.
2. Prepare sample district-wise weather warning information for seven forecast days.
3. Process the warning information using Python data structures and conditional logic.
4. Calculate the warning frequency for each district.
5. Identify the districts covered by warnings during the forecast period.
6. Use Matplotlib to generate and save the geographical maps as PNG images.

## How to Run the Project

### 1. Clone the repository

```bash
git clone https://github.com/akhila8501-pixel/IMD-AUTOMATED-MAP-GEN.git
```

### 2. Navigate to the project directory

```bash
cd IMD-AUTOMATED-MAP-GEN
```

### 3. Install the required libraries

```bash
pip install geopandas matplotlib shapely
```

### 4. Run the Python script

```bash
python imd_weather_maps.py
```

The generated map images will be saved in the project directory.

## Current Implementation Note

This repository contains a demonstration implementation using manually prepared sample weather warning data and the available Telangana district GeoJSON dataset.

The current dataset contains 10 district features. The demonstration illustrates the geospatial processing and visualization workflow and does not represent live IMD forecasts or real-time bulletin extraction.

## Future Enhancements

- Integration with official IMD weather bulletins.
- Automated extraction of district-wise warning information.
- Expansion to all 33 districts of Telangana.
- Development of an interactive weather monitoring dashboard.
- Automated generation of updated weather warning maps.

## Acknowledgement

This project is based on the concept of district-wise weather forecast and warning map generation using meteorological information and geospatial visualization techniques.

**Repository:** [IMD-AUTOMATED-MAP-GEN](https://github.com/akhila8501-pixel/IMD-AUTOMATED-MAP-GEN)
