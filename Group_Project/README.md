# Netflix Content Catalogue Analysis
### DBMS Group Project | MBA

## 1. Project Overview

This project focuses on analysing Netflix's content catalogue using **MongoDB and MongoDB Atlas Charts**. The objective is to understand Netflix's content distribution, catalogue growth, content acquisition patterns, geographical reach, genre preferences, and the differences between Movies and TV Shows.

The project uses database management concepts, data cleaning, data validation, MongoDB queries, aggregation pipelines, and data visualisation to convert raw data into meaningful business insights.

By analysing the Netflix dataset, the project aims to understand how the platform manages and expands its content catalogue and how data-driven insights can support strategic content decisions.

## 2. Project Objectives

The major objectives of this project are:

- To understand the structure and characteristics of Netflix's content catalogue.
- To clean, validate, and organise the dataset for database analysis.
- To implement database operations using MongoDB.
- To analyse the distribution of Movies and TV Shows.
- To identify trends in content releases and yearly additions.
- To examine content distribution across countries and genres.
- To analyse audience classifications and content ratings.
- To create visual dashboards using MongoDB Atlas Charts.
- To generate meaningful business insights to support content portfolio decisions.

## 3. Problem Statements and Business Questions

The project examines Netflix's content catalogue through multiple business-oriented problem statements.

| No. | Business Question | Key Analytical Focus |
|---|---|---|
| PS01 | How has Netflix's content catalogue evolved over the years? | Release-year and addition-year trends |
| PS02 | How is Netflix's catalogue distributed between Movies and TV Shows? | Content-type distribution |
| PS03 | Which countries contribute the most content to Netflix? | Geographical content distribution |
| PS04 | Which genres are most represented in Netflix's catalogue? | Genre-wise analysis |
| PS05 | What is the distribution of Netflix titles across maturity ratings? | Audience classification |

*Note: Update the problem statements above if your group has finalised different questions or assigned different members.*

## 4. Technology Stack

| Technology | Purpose |
|---|---|
| MongoDB | Database management and storage |
| MongoDB Atlas | Cloud-based database hosting |
| MongoDB Aggregation Pipeline | Data analysis and transformation |
| MongoDB Atlas Charts | Data visualisation and dashboard creation |
| JavaScript | Writing and executing MongoDB queries |
| Microsoft Excel | Initial data inspection and cleaning |
| GitHub | Project documentation, code management, and collaboration |

## 5. Dataset Description

The project uses the Netflix Titles dataset containing information about Movies and TV Shows available in Netflix's catalogue.

**Dataset overview:**

| Attribute | Details |
|---|---|
| Total Records | 8,807 |
| Total Attributes | 14 |
| Movies | 6,131 |
| TV Shows | 2,676 |
| Unique Identifier | show_id |
| Database | netflix_project |
| Collection | netflix_titles |

### Key Dataset Attributes

- `show_id` – Unique identifier for each title.
- `type` – Identifies whether the title is a Movie or TV Show.
- `title` – Name of the content.
- `director` – Director information.
- `cast` – Actors and performers.
- `countries` – Country or countries associated with the title.
- `genres` – Genre classification.
- `date_added` – Date the title was added to Netflix.
- `added_year` – Year the title was added.
- `release_year` – Original release year.
- `rating` – Content maturity classification.
- `duration_minutes` – Movie duration in minutes.
- `season_count` – Number of seasons for a TV Show.
- `description` – Short content description.

## 6. Data Cleaning and Validation

Before database implementation, the dataset was inspected and cleaned to improve consistency and reliability.

The major cleaning activities included:

- Checking missing and duplicate records.
- Validating unique identifiers.
- Correcting identified title and duration inconsistencies.
- Standardising date-related information.
- Deriving the `added_year` attribute from `date_added`.
- Separating Movie duration and TV Show season information.
- Retaining unavailable values rather than introducing unsupported assumptions.

### Validation Highlights

| Validation Check | Result |
|---|---:|
| Total Records | 8,807 |
| Duplicate Complete Rows | 0 |
| Missing show_id | 0 |
| Duplicate show_id | 0 |
| Missing title | 0 |
| Missing release_year | 0 |
| Missing date_added | 10 |
| Missing added_year | 10 |

For further details, refer to the `documentation` folder.

## 7. Database Implementation

The cleaned dataset is stored in MongoDB under the following structure:

- **Database Name:** `netflix_project`
- **Collection Name:** `netflix_titles`

MongoDB aggregation pipelines are used to perform operations such as:

- Grouping records by year, country, genre, and content type.
- Calculating the total number of titles.
- Sorting and filtering analytical results.
- Comparing Movies and TV Shows.
- Identifying content addition and release patterns.

The JavaScript query files are available in the `queries` folder.

## 8. Dashboard and Visualisation

MongoDB Atlas Charts is used to create visual representations of the analytical findings.

The dashboard includes visualisations such as:

- Year-wise content release trends.
- Year-wise Netflix content additions.
- Movie versus TV Show comparisons.
- Country-wise content distribution.
- Genre-wise content analysis.
- Content rating distribution.

These visualisations help translate database outputs into understandable business insights.

Dashboard screenshots and chart descriptions are available in the `dashboard` folder.

## 9. Repository Structure

```text
Netflix-DBMS-Project/
│
├── dataset/
│   ├── raw_data.csv
│   └── cleaned_data.csv
│
├── documentation/
│   ├── problem_statements.md
│   ├── data_dictionary.md
│   ├── data_validation.md
│   ├── cleaning_log.md
│   └── data_model.md
│
├── queries/
│   ├── member1_queries.js
│   └── group_queries.js
│
├── dashboard/
│   ├── dashboard_screenshots/
│   └── chart_details.md
│
├── presentation/
│   └── final_presentation.pptx
│
├── README.md
└── .gitignore
```

## 10. How to Run the Project

1. Download or clone this repository.
2. Set up a MongoDB Atlas account or use a local MongoDB installation.
3. Create a database named `netflix_project`.
4. Create a collection named `netflix_titles`.
5. Import the cleaned Netflix dataset into the collection.
6. Open MongoDB Compass or MongoDB Shell.
7. Execute the relevant JavaScript query files.
8. Connect MongoDB Atlas Charts to the database.
9. Apply the documented aggregation pipelines and create the dashboard visualisations.

**Important:** Ensure that the imported field names and data types match the documentation before executing the queries.

## 11. Team Contributions

This project was completed collaboratively, with individual members analysing different business questions.

| Team Member | Assigned Problem Statement | Area of Contribution |
|---|---|---|
| Member 1 | PS01 | Catalogue evolution and yearly content trends |
| Member 2 | PS02 | Movie and TV Show distribution |
| Member 3 | PS03 | Country-wise content analysis |
| Member 4 | PS04 | Genre-wise content analysis |
| Member 5 | PS05 | Content rating analysis |

*Replace Member 1, Member 2, etc. with the actual names and update the problem statements according to your final group allocation.*

## 12. Key Learning Outcomes

Through this project, the team gained practical experience in:

- Understanding database design and data organisation.
- Cleaning and validating real-world datasets.
- Working with MongoDB databases and collections.
- Writing MongoDB queries and aggregation pipelines.
- Performing data analysis using database operations.
- Creating interactive dashboards using MongoDB Atlas Charts.
- Translating analytical findings into business insights.
- Collaborating through GitHub for project documentation and version management.

## 13. Conclusion

This project demonstrates how database management systems can be used to analyse large-scale content catalogues and support business decision-making.

By combining data cleaning, MongoDB queries, aggregation pipelines, and visual dashboards, the project provides a structured approach to understanding Netflix's content catalogue and identifying meaningful patterns in its growth and composition.

The analysis highlights the importance of data-driven decision-making in content management, acquisition, and portfolio planning.

## 14. Acknowledgement and Data Source

The project uses the Netflix Titles dataset for academic and analytical purposes.

**Dataset Source:** [Netflix Movies and TV Shows – Kaggle](https://www.kaggle.com/datasets/shivamb/netflix-shows)

All analysis and visualisations are intended for academic learning and demonstration.

---

**Project:** Netflix Content Catalogue Analysis  
**Subject:** Database Management Systems (DBMS)  
**Programme:** Master of Business Administration (MBA)  
**Tools:** MongoDB | MongoDB Atlas Charts | JavaScript | Excel | GitHub
**Submitted by:** Khushi Nagpal-075112, Shreyash Mishra-075104, Himanshu Mohanty-075077, Kannu Priya-075081
