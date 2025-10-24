GROUP 7 (FULL STACK FALCONS) PROJECT WORK

PROJECT 7 - Team Skill Inventory
• Description: Database of team members' skills 
• Features: 
•	Add skills and proficiency levels 
•	Search for specific skills 
•	Visualize skill distribution 
• Skills: Data filtering, charts, form handling

 
PROJECT DOCUMENTATION CONTENTS
1.	Project Overview
2.	Objectives
3.	Tools and Libraries Used
4.	System Design and Implementation (Step-by-step explanation)
5.	Features
6.	Challenges Encountered
7.	Conclusion
 
1.	Project Overview

The Team Skill Inventory database software is a simple system designed to help our group (Full Stack Falcons) record, view, and manage the skills of our members. It allows us to add each member’s name, the specific skill they have learnt, and their level of proficiency. The project was developed using Streamlit to create an interactive and user-friendly interface.



2.	Objectives

The main objectives of our project are:
•	To build a simple Streamlit web database that performs basic CRUD (Create, Read, Update, Delete) operations.
•	To store and retrieve data using a CSV file.
•	To visualize the distribution of skills using interactive charts.
•	To practice using Python libraries for data handling and visualization.




3.	Tools and Libraries Used
•	Visual Studio Code (VS Code) — for writing and running the Python code.
•	Streamlit — for building the web-based interface.
•	Pandas — for handling and saving data.
•	Plotly — for generating interactive bar and pie charts.
•	CSV File — for storing the team skill data locally.



4.	System Design and Implementation

Step 1: Installed the required libraries using the terminal: 
>pip install streamlit pandas plotly

Step 2: Created a new Python file named group.py in VS Code.

Step 3: Imported the necessary libraries:
import streamlit as st
import pandas as pd
import plotly.express as px

Step 4: Defined functions to load and save data to a CSV file.
If the CSV file doesn’t exist, the system automatically creates one.

Step 5: Added input fields for:
	•	Group member’s name
	•	Skill selection
	•	Proficiency level (Beginner, Intermediate, Expert : 1 to 5)

Step 6: Added buttons for:
	•	Adding new entries
	•	Editing or deleting existing records

Step 7: Implemented data visualization:
	•	Bar chart to show the number of members per skill.
	•	Pie chart to show skill distribution by proficiency level.

Step 8: Included basic error handling and input validation to ensure users don’t enter empty fields.

Step 9: Saved the file and ran it in the terminal using:
streamlit run group.py


5.	Features
	•	Add, edit, or delete group member skills.
	•	Search or filter skills easily.
	•	Automatically saves all records to a CSV file.
	•	Displays bar and pie charts for better understanding of the team’s skill distribution.
	•	User-friendly interface designed with Streamlit.

6.	Challenges Encountered
•	Handling CSV files and ensuring the app updates without overwriting existing data.
•	Managing the edit and delete functionality properly.
•	Making sure the app looks simple but responsive for different screen sizes.
•	Installation of plotly to get the visualization part of the project.


7.	Conclusion
The Team Skill Inventory project helped me practice how to use Streamlit for building interactive data-driven applications. It also strengthened my understanding of how data can be collected, managed, and visualized effectively using Python. The project is lightweight, efficient, and can easily be expanded into a more advanced skill management system in the future.


