# Employee Analytics Dashboard

A simple, interactive dashboard built with **Streamlit** and **Plotly**. It shows employee data as KPIs and charts, with a department filter and a navy theme.

**Live app:** [Open the dashboard](https://emp-dashboard-1.streamlit.app/)

> **Note:** All data in this project is **randomly generated sample data**. It does not come from a real company, and none of the numbers represent real people or salaries.

## Screenshots

<img width="931" height="349" alt="image" src="https://github.com/user-attachments/assets/516f4e5e-461f-4dc3-b484-47b39acfc926" />




## About the Data

The data is created in the code with NumPy random numbers (`np.random.seed(42)`, so the values are the same every time). It contains 100 employees with these columns:

| Column | Description |
|---|---|
| Employee Id | Number from 1 to 100 |
| Experience years | Random value from 2 to 14 |
| Salary | Random value from 50,000 to 99,999 |
| Age | Random value from 20 to 39 |
| Department | HR, IT, Finance or Marketing |
| Gender | Male or Female |
| Performance Rating | Random rating from 1 to 5 |

## KPIs Used

| KPI | What it shows |
|---|---|
| Total Employees | Number of employees in the selected departments |
| Average Salary | Mean salary |
| Highest Salary | The largest salary |
| Total Payroll | Sum of all salaries |
| Average Experience (Years) | Mean years of experience |
| Average Age | Mean age of employees |
| Average Performance | Mean performance rating (1 to 5) |
| Female Employees | Percentage of female employees |

## Charts Used

- Scatter plot: salary vs experience, coloured by department
- Histogram: employee count by department
- Pie chart: employee share by department
- Bar chart: average salary by department
- Box plot: salary spread by department
- Histogram: age distribution
- Bar chart: performance rating counts
- Department summary table and raw data table

## Interactivity

- A department filter in the sidebar. Every KPI, chart and table updates when you change it.
- Hover over any chart to see exact values.

## Tools Used

- Python
- Streamlit
- Plotly Express
- Pandas
- NumPy

## How to Run Locally

1. Install the packages:
   ```
   pip install streamlit plotly pandas numpy
   ```
2. Start the app:
   ```
   streamlit run employee_dashboard.py
   ```
3. The dashboard opens in your browser.

## What I Learned

- How to build a web dashboard in Python with Streamlit, without writing any HTML or JavaScript.
- How to create sample data with Pandas and NumPy, and why setting a random seed keeps results the same each time.
- How to calculate KPIs such as averages, totals, maximums and percentages from a DataFrame.
- How to make different charts with Plotly Express (scatter, bar, pie, histogram, box plot) and choose a chart that fits the question.
- How to use `groupby` in Pandas to summarise data by department.
- How to add a sidebar filter with `st.sidebar.multiselect` and filter a DataFrame so the whole page updates.
- How to arrange a page with `st.columns` and `st.metric`.
- How to change the look of the app, such as a navy background, with a bit of CSS.
- How to handle an empty selection with `st.warning` and `st.stop`.
- How to use Git and GitHub to store a project, and how a `requirements.txt` file tells a hosting service which packages to install.
- How to deploy an app on Streamlit Community Cloud and fix a `ModuleNotFoundError` caused by a missing requirements file.

## Possible Improvements

- Replace the random data with a real dataset loaded from a CSV file.
- Add more filters, such as salary or age ranges.
- Add a download button for the filtered data.
