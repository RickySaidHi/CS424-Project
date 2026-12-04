# CS 424 Assignment Four

## Task 1

### Building on Our Previous Work

For our final interface, we continued using Altair and combined the heatmap, scatterplot, and empty table availability chart from our earlier assignments. In Assignment 3, we only evaluated the static and interactive scatterplots. This final version expands that work by connecting individual observations with summaries of occupancy and availability across locations. 

The interface relates and helps support our original questions about how occupancy changes throughout the day, how rain relates to study space use, and which locations offer more available chairs and tables.

### Connected Visualizations and Interactions

The heatmap shows average occupancy for each location during the morning, midday, and afternoon. Users can switch between chair and table occupancy. Selecting a cell filters the scatterplot to the corresponding location and time period, allowing users to examine the visits behind that average. Double clicking clears the selection.

The scatterplot keeps the comparison between chair and table occupancy from Assignment 3. Each point represents one visit, and the diagonal line marks equal occupancy percentages. Users can inspect the date, weather, occupancy percentages, and number of empty tables for individual observations by hovering on an individual point.

The bar chart shows the percentage of visits when at least one empty table was available. Selecting a heatmap cell highlights that location across all three time periods in the bar chart. This keeps the broader comparison visible while users inspect a specific location.

Semester week and weather filters update all three views together. The weather choices are All, Rain, and No rain. This allows users to compare conditions without repeating the same filtering steps for each visualization.

### Changes Based on Our Evaluation

Our Assignment 3 evaluation showed that filtering improved location selection accuracy from 60% to 83%, but it did not reduce completion time. One issue we identified was the number of checkbox clicks needed to isolate relevant observations. Selecting two lounges during midday without rain could require eight clicks. We replaced the location and time checkboxes with direct heatmap selection so users can isolate one location and time period with a single click.

We also found that estimating averages from individual points was difficult because neither scatterplot version displayed the averages directly. The final heatmap provides numerical average labels while the connected scatterplot preserves the individual observations. Users can now read a summary and investigate the variation behind it instead of estimating everything from overlapping points.

Compared with Assignment 3's standalone scatterplot, this interface adds coordinated selection across three views, allowing users to connect occupancy averages, individual visits, and empty table availability.

### Running the Interface

Open the notebook in Jupyter with the cs424env environment activated (instructions in ipynb file) and run all cells from top to bottom. The final cell saves the interface as an HTML file. Open that file in a web browser to use the visualizations and interactive controls.

## Task 2

### Title

## Task 3

### Title

## Task 4

### Title
