## Assignment 3

### Story:

The universe is vast and expansive. In our search for extraterrestrial life, we can only explore small sections at a time given the resources each institution has access to. In hopes to better prioritize the limited resources available, this project asks the question "What characteristics of planetary systems and their host stars are associated with exoplanets that may be capable of supporting life?" in order to narrow down the candidates for deeper investigation.

### Chapter Breakdown:
1. Planetary Systems and Earth Similarity Index:
  - How does the distribution of Earth Similarity Index scores vary among exoplanets belonging to planetary systems of different sizes? 
2. Host Stars, Orbits, and Habitable Zones:
  - How are an exoplanet's orbital characteristics and host star properties related to its equilibrium temperature and habitable-zone classifications?
3. Exploring Potentially Habitable Planets:
  - How do the distributions of planetary mass and radius compare between exoplanets in the PHL's conservative and optimistic potentially habitable categories?

### Sources:

The initial data for this report was obtained from the Planetary System Composite Parameters dataset hosted and maintained by NASA Exoplanet Archive. I specifically used only a subset of this data as the full dataset contains various parameters unneeded for the chosen analysis topic. The data was downloaded on October 14, 2026 and gets updated weekly. Each row within this dataset represents a single exoplanet orbiting a star. Some stars however, have multiple exoplanets in orbit.

The data selected to supplement the initial dataset is the Habitable Worlds Catalog operated by the Planetary Habitability Laboratory at the University of Puerto Rico in Arecibo. The data was downloaded on December 11, 2026 by opening the CSV file in Pandas using the https address. Like with the PSCompPars dataset, each row of the HWC data represents a single exoplanet. However, the exoplanets recorded are only those which are considered potentially habitable. Although there is no mention the exact frequency of updates, it is noted that as of January 2024 the data files are being actively updated with new fields or corrections. Since fresh runs retrieve the latest version of the HWC dataset, the results may differ if new data was added since the last complete run.

PSCompPars Dataset: https://exoplanetarchive.ipac.caltech.edu/cgi-bin/TblView/nph-tblView?app=ExoTbls&config=PSCompPars
HWC Dataset: PHL @ UPR Arecibo (2026, December 08). The Habitable Worlds Catalog (HWC). http://phl.upr.edu/hwc

### Instructions:

To run this project from a fresh clone, this repository requires the following Python libraries: Pandas, Numpy, and Matplotlib. It also requires the file `story_modules.py` to be in the same folder as the main notebooks. From `COMP_2040_Coursework/Assignments/`, restart the kernel and run the following files in order: `assignment1_levy_sebastian/planetary_systems_revised.ipynb`, `assignment3_levy_sebastian/02-clean.ipynb`, and `assignment3_levy_sebastian/03-story.ipynb`.
All dataset files are saved into `COMP_2040_Coursework/Data`, the original raw files are suffixed by `_raw` while the cleaned version is suffixed by `_clean`. Below are detailed steps on running each core notebook.

The first step is to open the file `planetary_systems_revised.ipynb`. This file loads the dataset that is stored in an open repository on github and saves a copy of the raw data. After running this file, the data will be cleaned and prepared, then saved in the Data folder for merging in the final notebook.
Next, you would need to open the file `02-clean.ipynb`. This notebook loads the latest version of the HWC from the internet. It saves a copy of the raw data and proceeds to clean the data for merging. It then saves this cleaned dataset in the Data folder.
The final step is to open and run the file `03-story.ipynb`. This file loads both of the clean versions of the datasets used in the report and merges the dataframes on their shared key. It then proceeds to create views and plots of the data required to answer the questions proposed in each chapter.

### Loading Fresh Data:

For the HWC Dataset, since it is pulled directly from the https web address, it will automatically pull the latest version whenever the project is run from scratch. As such fresh data from this source does not need reuploading.
The Planetary System Composite Parameters dataset is downloaded directly from NASA Exoplanet Archive, and to download fresh data, open the database online and select the all the columns listed in the data dictionary in the file `COMP_2040_Coursework/Assignments/assignment1_levy_sebastian/planetary_systems_first_look.ipynb`. These columns are required for the new dataset to properly clean the PSCompPars file. You then need to change the path assigned to the variable `RAW_FILE` in `COMP_2040_Coursework/Assignments/assignment1_levy_sebastian/planetary_systems_revised.ipynb`. After which you can proceed to follow the steps outlined in **Instructions**.

### Functions:

| Function | Why it Exists |
|---|---|
| create_boxplot() | Creates two-tone box plot visualizations used in Chapter 1. Standardizes visualization for repeated use. |
| boxplot_stats() | Calculates statistics for box plot visuals. |
| create_scatterplot() | Creates scatter plot visualizations used in Chapter 2. Supports colour-coded categorical groups and standardizes visualization for repeated use. |
| scatter_stats() | Calculates statistics for scatter plot visuals. |