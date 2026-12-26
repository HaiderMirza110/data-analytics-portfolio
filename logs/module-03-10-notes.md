# Course Notes: Modules 3 to 10

Concept summaries for the second half of Cisco Networking Academy's Data Analytics Essentials. Modules 1 and 2 are in `module-01-02-reflection.md`.

## Module 3: Preparing and Cleaning Data for Analysis
- Data comes from internal systems, public datasets, surveys, APIs and files; the source decides how much you can trust it and how much cleaning it needs.
- Structured data (CSV, spreadsheets, database tables) has a fixed schema; unstructured data (text, images, logs) needs extra work before it can be counted or compared.
- Preparation steps: remove duplicates, fix types and formats, handle missing values, standardize spellings and units, then document each change so the process is repeatable.

## Module 4: Transforming Data with Excel
- Sorting and filtering answer quick questions without changing the data; always keep a raw copy of the original sheet.
- Consistent formatting (dates, numbers, text case) prevents silent errors in later formulas.
- Calculated columns turn raw fields into measures (totals, rates, flags); relative vs absolute references decide whether a formula still works when copied.

## Module 5: Analyze the Data Using Statistics
- Descriptive statistics: mean, median, mode for the centre; range, variance and standard deviation for spread. Median is safer when outliers exist.
- Chart choice follows the question: comparison (bar), trend over time (line), share of a whole (pie, sparingly), relationship (scatter).
- Anomalies need a decision: error to fix, legitimate extreme value to keep, or something to investigate. Excel tools (sorting, conditional formatting, filters, simple formulas) help find them.

## Module 6: Introduction to Relational Databases and SQL
- A relational database stores data in tables of rows and columns, linked by keys.
- SQL basics: `SELECT` columns `FROM` a table, filter with `WHERE`, order with `ORDER BY`.
- Basic data management ideas: data types, primary keys, and why storing each fact once reduces inconsistency.

## Module 7: Introduction to Structured Queries
- Primary keys identify a row; foreign keys connect tables.
- `JOIN` combines tables on matching keys; the join type (inner vs left) changes which rows survive, so check row counts after joining.
- Aggregate functions (`COUNT`, `SUM`, `AVG`, `MIN`, `MAX`) with `GROUP BY` summarize data; `HAVING` filters groups.
- Other management features (such as creating and updating data) and alternatives to SQL exist, but querying is the core analyst skill.

## Module 8: Introduction to Tableau
- Tableau connects to a data source and separates dimensions (categories) from measures (numbers).
- Visualizations are built by placing fields on rows, columns and marks; choose the chart that matches the question.
- A dashboard combines several views with filters so a reader can explore one story; keep it focused and readable.

## Module 9: Ethics and Bias in Data
- Bias can enter at collection (who is missing), in cleaning (what is dropped), in analysis (what is compared) and in presentation (what is emphasized).
- Ethical use covers privacy, consent, security and honest reporting. Personal or proprietary data should be anonymized or excluded.
- Practical habit: state data sources and limits next to every result.

## Module 10: Take the Next Steps
- A good portfolio shows a clear question, the data and its source, the method, the result and its limits.
- Keep real or confidential data out of public work; use public or synthetic datasets.
- Next skills to grow: deeper SQL, Tableau or other BI tools, statistics, and a scripting language for repeatable analysis.
