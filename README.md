# 🚀 Data Pipeline for Processing CSV Files using S3, Lambda, Glue, and QuickSight

## 📖 Project Overview
This serverless data pipeline automates the ingestion, processing, transformation, and visualization of CSV data files using **AWS S3**, **Lambda**, **Glue**, and **QuickSight**.

Whenever a new CSV file is uploaded to the `csv-raw-data` S3 bucket, the system automatically:
1. Triggers a Lambda function to preprocess the data.
2. Stores cleaned data in another S3 bucket.
3. Crawls the data schema using AWS Glue.
4. Transforms data via Glue Jobs.
5. Visualizes final data in Amazon QuickSight.

---

## 🧩 Architecture Diagram
📊 **(Refer to included diagram in repo or README visualization section)**

### Flow Summary:
1. **CSV Upload (S3 - Raw Data)**  
   User uploads a CSV file to the `csv-raw-data` S3 bucket, starting the pipeline.

2. **Lambda Preprocessing**  
   AWS Lambda is triggered automatically, performing basic data cleaning and schema formatting.

3. **Processed Data Storage (S3)**  
   Lambda stores the cleaned CSV files into the `csv-processed-data` bucket.

4. **Glue Crawler & Catalog**  
   AWS Glue Crawler scans `csv-processed-data` to infer schema and store metadata in **Glue Data Catalog**.

5. **Glue ETL Job**  
   AWS Glue Job performs transformations, schema changes, and outputs final cleaned data into `csv-final-data`.

6. **QuickSight Dashboard**  
   Amazon QuickSight connects to `csv-final-data` for visualization and dashboarding.

---

## 📸 Screenshots

### 🏗️ Architecture
![Architecture Diagram](./screenshos/dataarchitecture.png)

### ⚙️ Lambda Functions
![Lambda Overview](./screenshos/LambdaFunction_Trigger.png)

### 🌐 Amazon Glue Crawler
![Amazon Glue Crawler](./screenshos/Amazon_Glue_Crawler.png)

### 📬 Glue Job Run History
![Glue Job Run History](./screenshos/Glue_Job_runHistory.png)

### 🗂️ Raw Data File
![Raw Data File](./screenshos/Raw%20data%20input%20file.png)

### 🗂️ Processed Data File
![Processed Data File](./screenshos/processed_data_file.png)

### 🗂️ Final Output Data File
![Final Output Data File](./screenshos/final_output_datafile.png)

### 🗂️ QuickSight Dashboard
![QuickSight Dashboard](./screenshos/QuickSight_Dashboard.png)


## ⚙️ AWS Services Used
| Service | Purpose |
|----------|----------|
| **Amazon S3** | Stores raw, processed, and final datasets. |
| **AWS Lambda** | Preprocesses CSV files on upload. |
| **AWS Glue Crawler** | Detects schema and builds data catalog. |
| **AWS Glue Job** | Performs ETL (Extract, Transform, Load) operations. |
| **AWS Glue Data Catalog** | Central metadata repository for structured data. |
| **Amazon QuickSight** | Visualizes the final processed data. |

---

## 📂 Folder Overview
| Folder | Description |
|--------|-------------|
| **lambda/** | Contains the Lambda preprocessing function code. |
| **glue/** | Contains Glue Job script and crawler configuration. |
| **infra-notes/** | Documentation for architecture, IAM policies, and Glue job details. |
| **dashboard/** | Setup guide for Amazon QuickSight dashboards. |

---

## 🧠 Preprocessing Logic (Lambda)
- Triggered by S3 “ObjectCreated” event.
- Reads uploaded CSV from `csv-raw-data`.
- Cleans nulls, trims whitespace, and converts datatypes.
- Writes processed file to `csv-processed-data` bucket.

---

## 🧰 Glue Job Transformation
- Source: `csv-processed-data` via Glue Data Catalog.
- Cleans schema, renames columns, applies transformations.
- Output: Final transformed dataset in `csv-final-data`.

---

## 📊 Visualization (QuickSight)
- Dataset: S3 `csv-final-data` bucket.
- Use **QuickSight** to create interactive dashboards.
- Example visuals: bar charts, KPI summaries, data tables.

---

## 🧾 IAM Policies
Lambda needs permissions for:
- `s3:GetObject`, `s3:PutObject`
- `logs:CreateLogGroup`, `logs:CreateLogStream`, `logs:PutLogEvents`
- `glue:*` for invoking crawlers/jobs

See `infra-notes/lambda-policy.json` for policy details.

---

## 🚀 Deployment Steps
1. Create 3 S3 buckets:  
   - `csv-raw-data`  
   - `csv-processed-data`  
   - `csv-final-data`

2. Create Lambda function (`preprocess_lambda.js`) and attach IAM role.

3. Set S3 Event Notification on `csv-raw-data` to trigger Lambda.

4. Create Glue Crawler for `csv-processed-data`.

5. Create Glue Job using `glue_job_script.py` to transform and store results.

6. Connect Amazon QuickSight to `csv-final-data`.

---

## 🧪 Testing
- Upload sample CSV → `csv-raw-data`
- Monitor Lambda logs in CloudWatch
- Verify output in `csv-processed-data` bucket
- Check Glue crawler updates
- Run Glue job manually or schedule it
- Open QuickSight dashboard to visualize final output

---

## 📸 Recommended AWS Screenshots for Portfolio
Include the following visuals:
1. **S3 Buckets Overview** – show raw, processed, final buckets.
2. **Lambda Function Page** – code + trigger event.
3. **CloudWatch Logs** – proof of successful execution.
4. **Glue Crawler Results** – schema detection.
5. **Glue Job Script** – transformation logic.
6. **Glue Data Catalog** – metadata table preview.
7. **QuickSight Dashboard** – sample visualization.

---

## 📚 Tech Stack
- AWS Lambda (Node.js)
- AWS S3
- AWS Glue (ETL + Crawler)
- AWS Glue Data Catalog
- Amazon QuickSight
- CloudWatch (for monitoring)

---

## 🧑‍💻 Author
**Fantaser Tariq** – Cloud Engineer  
📧 [fantasertariq895@gmail.com]  


---

## 🏁 Outcome
This project demonstrates an **end-to-end serverless data processing pipeline**—from raw CSV upload to visualization—showcasing real-world **ETL automation** and **data analytics** workflows in AWS.

---
