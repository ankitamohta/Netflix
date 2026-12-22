# Netflix Data Analysis

A data cleaning and visualization pipeline for the Netflix Movies and TV Shows dataset, built with **Python**, **pandas**, **Power BI**, and **Tableau**. The project transforms the raw Netflix dataset into a clean, analysis-ready dataset and provides interactive dashboards for business insights.

## Overview

The raw Netflix dataset contains missing values, unnecessary columns, duplicate records, and inconsistent formatting. This project cleans and standardizes the dataset for further analysis and visualization.

Key cleaning steps:
- Dropped unnecessary columns (`show_id`, `description`)
- Renamed columns (`type` → `content_type`, `listed_in` → `genres`)
- Removed duplicate records
- Handled missing values
- Converted `date_added` into datetime format
- Exported the cleaned dataset to `netflix_cleaned_dataset.csv`

## Repository Structure

```
Netflix_Data_Analysis/
├── data/
│   ├── netflix_data.csv
│   └── netflix_cleaned_dataset.csv
├── notebooks/
│   └── Netflix.ipynb
├── python/
│   └── Netflix.py
├── dashboards/
│   ├── Netflix Dashboard.pbix
│   └── Netflix Dashboard.twb
├── README.md
├── DATA_SOURCE.md
└── requirements.txt
```

## Getting Started

### Prerequisites
- Python 3.8+
- pip

### Installation

```bash
git clone https://github.com/<your-username>/Netflix_Data_Analysis.git
cd Netflix_Data_Analysis
pip install -r requirements.txt
```

### Usage

Place the raw `netflix_data.csv` file inside the `data/` folder.

Run the notebook:

```bash
jupyter notebook notebooks/Netflix.ipynb
```

or run the Python script:

```bash
python python/Netflix.py
```

The cleaned dataset (`netflix_cleaned_dataset.csv`) will be generated automatically.

## Dependencies

- pandas
- matplotlib
- Power BI
- Tableau

## Dataset

The project uses the **Netflix Movies and TV Shows** dataset available on Kaggle. Download the dataset separately and place it inside the `data/` folder before running the project.

## License

This project is intended for educational and portfolio purposes.
