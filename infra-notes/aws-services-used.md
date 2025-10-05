# ☁️ AWS Services Used in Data Pipeline

This document describes each AWS service used in the **CSV Processing and Visualization Pipeline**, including its function, configuration, and integration points.

---

## 1️⃣ Amazon S3 (Simple Storage Service)
- **Purpose:** Store CSV files at various stages of the pipeline.
- **Buckets:**
  - `fantaser-csv-raw-data` → for raw uploads.
  - `fantaser-csv-processed-data` → for Lambda-cleaned data.
  - `fantaser-csv-final-data` → for Glue job outputs.
- **Trigger:** Upload to raw bucket triggers Lambda automatically.

---

## 2️⃣ AWS Lambda
- **Function Name:** `fantaser-csv-processor-lambda`
- **Runtime:** Node.js 18.x  
- **Purpose:** Cleans and pre-processes the CSV before sending it to Glue.
- **Trigger:** S3 Event notification (PUT object in `raw-data` bucket).
- **Output:** Cleaned CSV saved in `processed-data` bucket.
- **IAM Role:** `AWSLambdaBasicExecutionRole` + `S3FullAccess`.

---

## 3️⃣ AWS Glue Crawler
- **Crawler Name:** `fantaser-csv-processed-crawler`
- **Database:** `fantaser_csv_database`
- **Source:** `s3://fantaser-csv-processed-data/`
- **Purpose:** Automatically detect schema and create Glue Data Catalog tables.

---

## 4️⃣ AWS Glue Job
- **Job Name:** `fantaser-csv-transform-job`
- **Worker Type:** G.1X (2 workers)
- **Glue Version:** 5.0  
- **Purpose:** Transform schema, rename columns, and output final data.
- **Source:** `s3://fantaser-csv-processed-data/`
- **Target:** `s3://fantaser-csv-final-data/`

---

## 5️⃣ AWS Glue Data Catalog
- **Purpose:** Acts as a centralized schema registry.
- **Database:** `fantaser_csv_database`
- **Tables:** Created and maintained by Glue Crawler and Job.

---

## 6️⃣ Amazon QuickSight
- **Purpose:** Create visual dashboards based on final CSV data.
- **Manifest File:** `s3://fantaser-csv-final-data/manifest.json`
- **Dataset Name:** `fantaser_csv_final_dataset`
- **Visuals:** Bar charts, tables, and KPIs built from final dataset.

---

## 7️⃣ IAM (Identity and Access Management)
### Roles Created:
1. **AWSGlueServiceRole-fantaser**
   - Grants Glue access to S3 and Data Catalog.
2. **LambdaExecutionRole**
   - Grants Lambda permissions to read/write from S3.
3. **QuickSightServiceRole**
   - Allows QuickSight to access S3 buckets securely.

---

## 🔄 Integration Summary
| Source | Destination | Service Responsible |
|--------|--------------|--------------------|
| S3 (raw-data) | Lambda | Event trigger |
| Lambda | S3 (processed-data) | PutObject |
| S3 (processed-data) | Glue Crawler | Metadata discovery |
| Glue Crawler | Glue Data Catalog | Schema storage |
| Glue Job | S3 (final-data) | Transformed output |
| S3 (final-data) | QuickSight | Visualization |

---

## ✅ Key Takeaways
- Fully serverless architecture with **zero manual ETL**.
- Scalable and secure via AWS-managed services.
- Ideal pattern for automated CSV ingestion and analytics pipelines.
