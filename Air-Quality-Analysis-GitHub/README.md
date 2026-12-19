# Air Quality Analysis and Visualization

A mini data science project that explores public awareness of the Air Quality Index (AQI), perceived causes of air pollution, and reported health concerns using survey data.

## Project overview
The survey responses were collected using Google Forms and analyzed with Python. The project demonstrates data cleaning, feature preparation, exploratory data analysis, data visualization, and correlation analysis.

## Questions explored
- Are respondents aware of the Air Quality Index (AQI)?
- Do respondents check AQI before going outside?
- Which sources are perceived to contribute most to air pollution?
- What pollution-related health symptoms are reported?
- How do reported health concerns compare across urban and rural respondents?

## Tools and technologies
- Python
- Pandas
- Matplotlib
- Seaborn
- CSV survey data

## Repository structure
```text
Air-Quality-Analysis/
├── data/
│   └── air_quality_survey_anonymized.csv
├── presentation/
│   └── Air_Quality_Analysis_Presentation.pptx
├── src/
│   └── main.py
├── outputs/
├── requirements.txt
├── .gitignore
└── README.md
```

## How to run
1. Clone this repository:
   ```bash
   git clone https://github.com/YOUR-USERNAME/Air-Quality-Analysis.git
   cd Air-Quality-Analysis
   ```
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Run the analysis:
   ```bash
   python src/main.py
   ```
4. Generated charts will be saved in the `outputs/` folder.

## Key analysis outputs
The script generates six visualizations:
1. Age distribution histogram
2. Perceived causes of air pollution pie chart
3. Average family members affected by age
4. AQI awareness and health indicators correlation heatmap
5. Living area vs family health issues
6. Frequency of reported health symptoms

## Dataset privacy
The repository dataset is an anonymized working copy. Direct identifiers and timestamp fields have been excluded. Do not publish the original survey export or any report pages that reveal respondents' identities without appropriate permission.

## Project contributors
- Sakshi Phadatare
- Pranav Phadatare

## Academic context
S.Y. B.Sc. (Data Science), Semester IV — Mini Project, Academic Year 2025–2026.
