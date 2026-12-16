## Assignemnt 3

### Story:

The universe is vast and expansive. In our search for extraterrestrial life, we can only explore small sections at a time given the resources each institution has access to. In hopes to better prioritize the limited resources available, this project asks the question "What characteristics of planetary systems and their host stars are associated with exoplanets that may be capable of supporting life?" in order to narrow down the candidates for deeper investigation.

### Chapter Breakdown:
1. Planetary Systems Analysis: How does the distribution of Earth Similarity Index scores vary among exoplanets belonging to planetary systems of different sizes? 
2. Planetary environments: How do orbital distance and host-star characteristics relate to the equilibrium temperatures and habitable-zone classifications of exoplanets? to be adjusted???
3. Host stars: How does host-star mass vary between planetary systems containing exoplanets with different levels of Earth similarity and habitability classifications?

### Sources:

The initial data for this report was obtained from the Planetary System Composite Parameters dataset hosted and maintained by NASA Exoplanet Archive. I specifically used only a subset of this data as the full dataset contains various parameters unneeded for the chosen analysis topic. The data was downloaded on October 14, 2026 and gets updated weekly. Each row within this dataset represents a single exoplanet orbiting a star. Some stars however, have multiple exoplanets in orbit.

The data selected to supplement the initial dataset is the Habitable Worlds Catalog operated by the Planetary Habitability Laboratory at the University of Puerto Rico in Arecibo. The data was downloaded on December 11, 2026 by opening the CSV file in Pandas using the https address. Like with the PSCompPars dataset, each row of the HWC data represents a single exoplanet. However, the exoplanets recorded are only those which are considered potentially habitable. Although there is no mention the exact frequency of updates, it is noted that as of January 2024 the data files are being actively updated with new fields or corrections.

PSCompPars Dataset: https://exoplanetarchive.ipac.caltech.edu/cgi-bin/TblView/nph-tblView?app=ExoTbls&config=PSCompPars
HWC Dataset: PHL @ UPR Arecibo (2026, December 08). The Habitable Worlds Catalog (HWC). http://phl.upr.edu/hwc

### Instructions:

To run this project, you first need to open the file `planetary_systems_revised.ipynb`. This file loads the dataset that is stored in an open repository on github and saves a copy of the raw data. After running this file, the data will be cleaned and prepared then saved in the Data folder for merging in the final notebook.
Next, you would need too open the file `02-clean.ipynb`. This notebook loads the most recent version of the HWC from the internet. It saves a copy of the raw data and proceeds to clean the data for merging. It then saves this cleaned dataset in the Data folder.
The final step is to open and run the file `03-story.ipynb`. This file loads both of the clean versions of the data used in the report and merges the dataframes on their shared key. It then proceeds to create views and plots of the data required to answer the questions proposed in each chapter.

### Functions: