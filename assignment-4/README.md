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
 
### Investigating Our Questions with the Interface
 
We used the final interface to go back to the questions that carried through from Assignment 2, which were how occupancy changes throughout the day, whether rain affects indoor and outdoor spaces differently, and which lounges actually have open seats and tables. Our dataset has 170 visits across the seven Student Center East lounges, collected from September 28 to October 21 (semester weeks 6 to 9).
 
Every number in this section can be reproduced by running `question_analysis.py` from inside the `assignment-4/analysis` folder (`cd assignment-4/analysis` then `python question_analysis.py`). It reads the same `observations_clean.csv` file as the interface and saves the tables below as CSV files in that same folder. We used the interface to explore each question and the script to check what we saw across the full dataset.
 
### Question 1. Is the Midday Peak Consistent Across Lounges and Weeks?
 
#### Analytical Question
 
In Assignment 2, our averages showed about 20% of chairs taken in the morning, 51% at midday, and 31% in the afternoon. We wanted to know if that midday peak was a consistent pattern or if a few unusually busy visits were pulling the averages up.
 
#### Analytical Process
 
We started with the heatmap on chairs and both filters set to All. Then we set the semester week filter to 6 and then to 7 to see if the pattern showed up in each week on its own, since those are the only two weeks with midday and afternoon visits. Next, we clicked each lounge's morning cell and then its midday cell and hovered over the scatterplot points to compare visits from the same dates. Last, we switched the heatmap to tables and looked at the bar chart to see if the drop in open tables followed the same pattern as chairs.
 
#### Finding
 
Midday is the busiest period at every lounge, and it isn't caused by a handful of visits. The pattern shows up in each week separately and when we compare the same lounge on the same day.
 
#### Supporting Evidence
 
![Heatmap filtered to week 7 showing midday as the darkest column](images/question1_heatmap_week7.png)
 
This screenshot only shows week 7, so the bar chart values differ slightly from the overall percentages below.
 
| Time of day | Visits | Avg. chairs taken | Avg. tables taken | Visits with an empty table |
| ----------- | ------ | ----------------- | ----------------- | -------------------------- |
| Morning     | 92     | 19.8%             | 49.9%             | 91%                        |
| Midday      | 43     | 51.0%             | 88.0%             | 58%                        |
| Afternoon   | 35     | 31.1%             | 68.2%             | 76%                        |
 
- With the week filter on 6 and then on 7, midday had the highest chair occupancy at all seven lounges in both weeks (14 out of 14 lounge and week combinations).
- We had 43 cases where the same lounge was visited in the morning and at midday on the same day. Midday was higher in all 43, with a median increase of 30.8 percentage points.
- The bar chart shows how this affects finding a table. Commuter Center had an empty table on every morning visit but only 2 of 7 midday visits (29%). Montgomery Lounge dropped from 46% in the morning to 17% at midday.
 
#### Interpretation and Limitations
 
This lines up with students filling the building between classes and around lunch, but we didn't collect class schedule data, so we can't confirm that's the reason. The peak is also weaker on some days. Every lounge on Friday, October 2 was among the nine smallest morning to midday increases, with midday only 2 to 4 points higher than morning. That was our only Friday midday walkthrough and we never collected a Friday afternoon, so we can't say if Fridays are generally quieter. Midday visits also only exist in weeks 6 and 7, so we can't tell if the peak held later in the semester. Our three time periods are also broad. All morning visits were between 8 and a little after 9 AM, and midday visits were between noon and 2 PM, so this doesn't show when within those windows the rise happens. Finally, the scatterplot helped us find one outlier, Commuter Center on the morning of October 7 at 96% of chairs taken. That's far above its usual 26% to 61% in the morning and might have been an event, but we didn't record events.
 
### Question 2. Does Rain Lower Occupancy in Outdoor Spaces, Indoor Spaces, or Both?
 
#### Analytical Question
 
Our revised Question 2 asked if rain lowers occupancy only in outdoor spaces or in indoor spaces too. This question came from Assignment 1, where West Terrace went from 62% of chairs taken in the sun to 1.56% in the rain.
 
#### Analytical Process
 
We first switched the weather filter between Rain and No rain and compared the heatmap. Hovering over the scatterplot points showed that every rainy visit came from just two days, Wednesday 9/30 and Thursday 10/1, both in week 6. We also noticed that the No rain group is mostly morning visits (78 of 134), while rainy visits are spread across all three periods. That means comparing the two filters directly mixes up weather and time of day. To get a fairer comparison, we matched each rainy day with the same weekday one week later, which were sunny (Wednesday 10/7 and Thursday 10/8). In the interface, we set the week filter to 6 for the rainy days and to 7 for the sunny ones, clicked the same lounge and time period cells, and hovered over the points from those dates.
 
#### Finding
 
Rain didn't consistently lower occupancy, outdoors or indoors. The big West Terrace drop from Assignment 1 compared a sunny midday to a rainy afternoon, so most of it was actually a time of day difference.
 
#### Supporting Evidence
 
![Dashboard with the Rain filter](images/question2_rain.png)
![Dashboard with the No rain filter](images/question2_norain.png)
 
With only the weather filter applied, outdoor lounges averaged 24.9% of chairs taken on rainy visits (10 visits) and 23.8% on visits without rain (38 visits). Indoor lounges averaged 34.0% (26 visits) and 31.9% (96 visits). The matched comparisons are below.
 
| Matched visits                  | Space type | Rain  | No rain | Difference |
| ------------------------------- | ---------- | ----- | ------- | ---------- |
| Wed morning (9/30 vs 10/7)      | Indoor     | 19.4% | 32.0%   | -12.6      |
| Wed morning (9/30 vs 10/7)      | Outdoor    | 16.9% | 10.5%   | +6.4       |
| Wed afternoon (9/30 vs 10/7)    | Indoor     | 31.9% | 41.2%   | -9.3       |
| Wed afternoon (9/30 vs 10/7)    | Outdoor    | 7.8%  | 26.3%   | -18.5      |
| Thu morning (10/1 vs 10/8)      | Indoor     | 16.1% | 15.2%   | +0.9       |
| Thu morning (10/1 vs 10/8)      | Outdoor    | 15.3% | 10.5%   | +4.8       |
| Thu midday (10/1 vs 10/8)       | Indoor     | 47.6% | 53.0%   | -5.4       |
| Thu midday (10/1 vs 10/8)       | Outdoor    | 59.9% | 42.8%   | +17.1      |
 
- Outdoor occupancy was higher on the rainy day in 3 of the 4 matched comparisons. Wednesday afternoon is the only one with a clear drop.
- The 62% West Terrace visit from Assignment 1 was a sunny Tuesday midday (9/29), and the 1.56% visit was a rainy Wednesday afternoon (9/30). The sunny Wednesday afternoon one week later was only 14.1%, so the real gap at the same time of day was about 12 points, not 60.
- On rainy Thursday midday, West Terrace had 43.0% of chairs taken compared with 30.5% on sunny Thursday midday.
- Most of the Wednesday morning indoor drop comes from the Commuter Center outlier on 10/7 mentioned in Question 1 (96% sunny vs 30% rainy). The other indoor lounges were within 2 points.
 
#### Interpretation and Limitations
 
Our data doesn't show rain keeping students away from the terraces in a consistent way, and the only clear outdoor drop was one rainy afternoon. This changed how we read our own Assignment 1 result, since the time of day was doing most of the work. We should be careful with this conclusion though. Rain only happened on two back-to-back days with 36 visits total, and each matched comparison relies on a single sunny day a week later, so anything else that changed between weeks 6 and 7 is mixed in. Rainy Wednesday midday only has one visit and there's no sunny Thursday afternoon, so those comparisons couldn't be made. Our weather label also doesn't tell us how heavy the rain was or if it was actively raining at the moment we checked each terrace, and cloudy visits are grouped into No rain. So our conclusion is that rain had no consistent effect in our data, not that rain has no effect.
 
### Question 3. Does Chair Occupancy Show How Hard It Is to Find a Table?
 
#### Analytical Question
 
In Assignment 2, we noticed that tables seemed to fill faster than chairs. For someone looking for a place to study, does chair occupancy describe how hard it is to find a spot, or do tables run out first at certain lounges?
 
#### Analytical Process
 
We switched the heatmap from chairs to tables and saw the Montgomery Lounge and Pier Room rows turn dark even in the morning, when their chair values were light. Clicking Montgomery's cells showed scatterplot points sitting far above the diagonal line, meaning table occupancy was much higher than chair occupancy on those visits. Clicking Inner Circle and West Terrace showed points much closer to the line. The bar chart then highlighted Montgomery across all three time periods, where it had the lowest empty table rate in every period.
 
#### Finding
 
At Montgomery Lounge, chair occupancy badly understates how full the room is. Every table was taken in 15 of 24 visits, even though the average visit had only 34% of its chairs taken. Pier Room shows the same pattern to a smaller degree, while at the other lounges chairs and tables fill up together.
 
#### Supporting Evidence
 
![Montgomery Lounge midday cell selected, with points above the diagonal and Montgomery highlighted in the bar chart](images/question3_montgomery_tables.png)
 
| Lounge                    | Chairs per table | Avg. chairs taken | Avg. tables taken | Visits with an empty table | Chair and table correlation |
| ------------------------- | ---------------- | ----------------- | ----------------- | -------------------------- | --------------------------- |
| Montgomery Lounge         | 7.2              | 34.0%             | 88.3%             | 38%                        | 0.47                        |
| Pier Room                 | 4.5              | 36.2%             | 85.1%             | 83%                        | 0.52                        |
| First Floor Circle Lounge | 5.7              | 15.5%             | 49.7%             | 88%                        | 0.95                        |
| East Terrace              | 3.0              | 34.0%             | 66.2%             | 88%                        | 0.82                        |
| Inner Circle              | 4.0              | 18.8%             | 45.7%             | 96%                        | 0.95                        |
| Commuter Center           | 2.3              | 55.1%             | 74.9%             | 73%                        | 0.89                        |
| West Terrace              | 3.5              | 14.1%             | 30.6%             | 96%                        | 0.96                        |
 
- Montgomery and East Terrace have the same average chair occupancy (34%), but Montgomery had an empty table in 38% of visits compared with 88% for East Terrace.
- In 8 of Montgomery's 15 fully taken visits, fewer than 35% of chairs were taken. On the morning of October 19, all 10 tables were taken by 11 occupied seats, which is about 1.1 seats per table and 15% of chairs.
- At most lounges, chair and table occupancy rise together (correlation of 0.82 to 0.96). At Montgomery and Pier Room it's around 0.5, so knowing how many chairs are taken tells you much less about whether a table is open.
- Commuter Center has the highest chair occupancy overall, but Montgomery is where you're least likely to find an open table.
 
#### Interpretation and Limitations
 
Montgomery has the fewest tables (10) and the most chairs per table (7.2). Our scatterplot from Assignment 2 suggested students usually don't sit at a table someone else is already using, so a table built for seven ends up holding one or two people. For a student, this means the bar chart's empty table rate is a better guide than chair occupancy at Montgomery. It also answers our location question more clearly. Inner Circle and West Terrace are the most reliable places to find a table (96% of visits), and Montgomery is the least reliable even though it never looks crowded by chairs. One limitation is that our counting rules treat a backpack as an occupied seat and a table with belongings as occupied, so "seats per table" is really places that appear taken, not people. We also didn't record group sizes, so we can't confirm whether people at Montgomery were studying alone or saving space for friends, which was the question we originally wanted to ask. Pier Room's low correlation also doesn't mean it's usually full, since it still had an open table on 83% of visits. Each correlation is based on only 24 visits.
 
### What Our Data Couldn't Resolve. Does Study Space Use Drop Later in the Semester?
 
This question came out of what our first three questions couldn't settle. In Question 1, we could only confirm the midday peak for weeks 6 and 7, since those are the only weeks with midday and afternoon visits. In Question 2, every matched comparison put a rainy day from week 6 against a sunny day from week 7, so anything that changed between weeks was mixed into the results. In Question 3, when we sorted Montgomery Lounge's visits by chair occupancy, all four of its visits from weeks 8 and 9 were among its eight least crowded. Each of these pointed to the time of the semester as something we hadn't accounted for.
 
To look into it, we stepped through the semester week filter one week at a time and noticed the morning column of the heatmap was lighter in weeks 8 and 9 than in weeks 6 and 7. That led us to ask if study space use goes down as the semester goes on, for example during and after midterms or as the weather gets colder.
 
Compare only the morning column, since week 9 has no midday or afternoon visits. These screenshots show single weeks, so the values differ slightly from the combined week 6 and 7 vs week 8 and 9 averages below.
 
![Dashboard filtered to week 6](images/unresolved_week6.png)
![Dashboard filtered to week 9](images/unresolved_week9.png)
 
The pattern is real in our data. Morning chair occupancy averaged 22.0% in weeks 6 and 7 (63 visits) and 15.0% in weeks 8 and 9 (29 visits), and it was lower at all seven lounges. Commuter Center had the biggest drop, from 46.1% to 29.6%. It wasn't caused by collecting at a different hour, since looking only at visits in the 8 AM hour gives almost the same result (21.8% vs 15.0%). Temperature doesn't explain it either. The average morning temperature was 60.2°F in weeks 6 and 7 and 59.1°F in weeks 8 and 9, and morning temperature and occupancy had essentially no correlation (-0.03).
 
Even so, our data can't tell us why it happened or if it's a real semester trend. Assignment 1 was our main data collection phase, and once we moved on to building and evaluating visualizations in Assignments 2 and 3, our collection slowed down. Week 8 was also midterm week (October 12 to 16), which made it harder for our group to keep up full day walkthroughs and is why that week only has 8 visits, which are one full walkthrough on October 13 and one extra Commuter Center visit. After week 7 we only collected mornings, so we can't tell if the whole day got quieter or just the mornings. Midterms could also explain the drop, since students may have been studying somewhere else or keeping different schedules during midterm week and the week right after it. With only one midterm period in our data, we can't tell if the lower mornings were a midterm effect or something that would have continued. Our collection also covers just four weeks, and we didn't record campus events or room reservations, so we can't separate a semester trend from midterms or from normal week to week variation. This is the same reason we couldn't return to the temperature question we dropped in Assignment 2, since the coldest days in our data are all morning visits. Answering this would take full day collection over more of the semester along with notes on the academic calendar.

Task 3:

#### Questions / Data:
Our project began with four questions about Student Center East. These questions are about how occupancy changes through the day, whether weather affects it, whether temperature changes student usage of indoor and outdoor lounges, and which lounges are most open. Since most of our readings within the 70s happened during midday, we took out the temperature question in Assignment Two. As for narrowing our dataset, we also narrowed the weather question to rain because rain versus no rain was the only split with enough visits. Our data expanded from 73 rows in week 6 to 170 visits across weeks 6 to 9 before we began working on our written analysis. We also fixed issues within our data collection regarding formatting, as our manual inputs sometimes caused duplicate visits or times that were outside normal zones.

We only observed weekdays between about 8 AM and 6:15 PM, with mornings making up 92 of our 170 visits, and a few times such as Monday during midday not being observed as much. That is why our final questions compare times of day and lounges rather than weekdays or weeks.

#### Visualization Design:
As for our visualization design, our nine Assignment One sketches included a clock face, a floor map, and a dual-axis chart, to name a few. Since radial distance and the two-scale model were hard to read, we refined Ramon's heatmap and Ricky's location bar chart (https://github.com/RickySaidHi/cs424-project/commit/42cc642). In Assignment Two, we rebuilt the sketches and cut every chart the heatmap already covered. We then linked the heatmap to a scatterplot of every visit so the viewer could see both the averages and the visits as well (https://github.com/RickySaidHi/cs424-project/commit/282898d). Our first version had it so the scatterplot stayed gray until someone clicked a cell, which we later fixed so that the user could toggle between chairs taken, tables taken, and visits with every table taken (https://github.com/RickySaidHi/cs424-project/commit/6833285). This change helped with our visualization because it gave a more accurate representation of our question. For Assignment Three, we updated the scatterplot to spread out the points, marked rainy visits, and made a second version with checkboxes for filtering (https://github.com/RickySaidHi/cs424-project/commit/1e9dbc0).

#### Evaluation:

In Assignment Two, we planned to check our visualization against what we saw in the lounges. In Assignment Three, we tested whether people could read the chart instead. Fifteen participants used both the static and interactive scatterplots (https://github.com/RickySaidHi/cs424-project/commit/6ba7985). With filtering, they got 25 of 30 answers right instead of 18, and their estimates were closer, with a median error of 4.8 points instead of 11.3.

Our first unique finding was that tables decide whether you could study somewhere and not chairs. We found this by first measuring chair occupancy, assuming empty chairs meant there was room to study. Montgomery Lounge showed 23% of its chairs were taken in the morning, but every table was taken in 54% of morning visits. Montgomery has just 10 tables for 72 chairs, which means that one or two students usually take a whole table. This finding changed our questions: "open" now means an open table, not an open chair, and the "alone or in groups" question we dropped after we began to finalize our data. It also changed our visualization, as we focused on making sure users could see between chairs taken, tables taken, and visits with every table taken.

Our second unique finding was that rain didn’t empty the outdoor lounges as we expected. When we began working on assignment one, we assumed that rain drove students off West Terrace since occupancy dropped from 62.5% to 1.56%. The data showed we were comparing a sunny midday with a rainy evening, so the drop came from the time of day and not rain. Overall, outdoor occupancy was about the same in rain (24.9%) and sun (24.5%). This made our group focus more clearly on not trusting comparisons that change more than one factor at a time, as it may lead to false conclusions. This also allowed insight into our visualizations, as we made a weather filter for users to see the time of day the same and see that rain makes little difference.

Our third unique finding was that interaction made people more accurate but not faster in their responses. We originally expected in assignment three that our interactive scatterplot would make our participants answer more accurately and quickly, but it only made them answer more accurately. On average, the interactive version took about 10 seconds longer because picking out two lounges took about 8 checkbox clicks. We also saw that the order in which people started either with the interactive or non-interactive version. People who started with the interactive version took 53.7 seconds longer on it, while people who started with the static version were 34.5 seconds faster on the interactive one.

#### Task Four:

One technical challenge we had was making sure our dataset kept being accurate throughout our data analysis process. For instance, since all three of us inputted data originally on a Google Sheet, the data would accept errors without any warning. Due to this, a few cells would have accidental manual errors and duplicate entries within our data. These errors were difficult to fix because none of the errors caused any of our code to break, so we needed to check back through each input manually to fix. We first started doing this manual process, such as with the Friday 1 PM times (https://github.com/RickySaidHi/cs424-project/commit/10b7a72) and the duplicate issues (https://github.com/RickySaidHi/cs424-project/commit/9052d1d).

We later decided to correct the data through code by making prepare_data.py (https://github.com/RickySaidHi/cs424-project/commit/cde222c) blank only the values listed in fixes.csv, recalculating every percentage from the raw counts instead of trusting the sheet's formulas, and print any visit with more occupied tables than chairs. After processing the file, however, blanking values with errors still caused issues. To fix this, we reset the flag to missing after comparing whether there was an error within a piece of data and made our new heatmap visualization to count only values that were not NaN.

Another technical challenge we had was combining our participants together and their data into one analysis. Within assignment three, our website asked each participant to type their number to set a randomized question order. Once the session ended, the participant downloaded the CSV file and sent it over to one of the group members for us to organize within our repo. The problem was that some file names contained a long random ID after the participant number and some didn’t due to the formatting in which the participant did their survey. There were also issues with the participants not saving the file as a CSV and losing their progress once they left the window, causing us to fix the formatting manually.
This was challenging because the code expected the file inputs to be in the right order. This issue also extended beyond the order because there was one participant that accidentally sent us their survey twice and placing “11” and “12” as their participant ID, which broke the order in which we were presenting each participant.

Some approaches we used to fix this were manually uploading the right participants by hand, such as with participant 11 (https://github.com/RickySaidHi/cs424-project/commit/b209476). We also gave each participant its own section in the repo to keep progress on which participant values contained accurate data as we went through the process of surveying each participant (https://github.com/RickySaidHi/cs424-project/commit/9bead44), (https://github.com/RickySaidHi/cs424-project/commit/4f1df07).

We accomplished this process through an analyst script that loads all of the files and takes each participant ID from the file, not from the number that the participant typed. This avoids common syntax errors that the participants were making accidentally. Jake then moved the files into one table to give every participant an anonymous ID from P01 to P15, based on just the file (https://github.com/RickySaidHi/cs424-project/commit/6ba7985). He later also documented his reasoning before sharing alongside our group to finish our final fix (https://github.com/RickySaidHi/cs424-project/commit/d6d748a).

We learned that manual imports aren’t the most accurate way to gauge participation and ordering within a survey, and that we should have made a backend implementation to automatically keep track of the order per participant. We also learned that combining files from participants needs internal checks to avoid accidentally repeating data from the same participant or accidentally doing a survey meant for another participant.

As for our contributions, Ramon (RamonUIC and HeyRamon) created the Excel collection template, recorded the evening and Thursday and Friday observations, wrote Assignment One Tasks 2 and 3, and drew the heatmap sketch that would be later used for our design. In Assignment Two he cleaned the dataset, wrote the data preparation script, produced the processed data, data dictionary, and the coverage chart (https://github.com/RickySaidHi/cs424-project/commit/24666dc). In Assignment Three, he also fixed the issue with the double participant submissions (https://github.com/RickySaidHi/cs424-project/commit/38bee02) and completed the quantitative analysis in Task 4 (https://github.com/RickySaidHi/cs424-project/commit/9bead44). 

Ricky (RickySaidHi) set up the original repo and README format, recorded the base seat and table counts for each lounge (https://github.com/RickySaidHi/cs424-project/commit/1c67a64), and wrote Assignment One Tasks 1 and 6 along with the final data dictionary and refined sketches (https://github.com/RickySaidHi/cs424-project/commit/42cc642). In Assignment Two, he moved our charts into the Jupyter notebook and made the Task 3 and 4 visualizations (https://github.com/RickySaidHi/cs424-project/commit/a730866, https://github.com/RickySaidHi/cs424-project/commit/5ea8063). In Assignment Three he also designed the study in Task 2 (https://github.com/RickySaidHi/cs424-project/commit/4e2b407) and ran the first participant tests (https://github.com/RickySaidHi/cs424-project/commit/f924cbe). In Assignment Four, he worked on the final interface with the heatmap, scatterplot, and table bar chart for task 1. Task 1 (https://github.com/RickySaidHi/cs424-project/commit/68235c2).

Jake (jakejimenez1) wrote Assignment One Tasks 4 and 7 (https://github.com/RickySaidHi/cs424-project/commit/292d6af, https://github.com/RickySaidHi/cs424-project/commit/c94f565) and added his three sketches to Task 5. In Assignment Two he made the Task 6 refinements, including the measure toggle, and wrote Task 7 (https://github.com/RickySaidHi/cs424-project/commit/3fdc0ce). In Assignment Three he built the static and interactive scatterplots, ran the pilot, added participant results and combined them into one file (https://github.com/RickySaidHi/cs424-project/commit/6ba7985), and wrote the Task 3 column descriptions and the Task 5 reflection (https://github.com/RickySaidHi/cs424-project/commit/091c906). Jake also worked on task 2 for assignment 4, including the question analysis script (https://github.com/RickySaidHi/cs424-project/commit/fad1f2b), the written analysis of our questions (https://github.com/RickySaidHi/cs424-project/commit/b467f9a), and the interface screenshots (https://github.com/RickySaidHi/cs424-project/commit/b850950).

All three of us collected data during assigned weekly time slots and worked on all of the assignments together as a team. Our commit history runs from September 24 to November 16, and each member committed during every assignment.
