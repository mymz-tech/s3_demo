
# AWS ETL S3 Automation Project

## Introduction

This project was created to explore how Python can be used to interact with AWS services, specifically Amazon S3. The aim was to automate common cloud storage tasks such as creating buckets, uploading files, and deleting files.

Rather than performing these actions manually through the AWS Console, the project uses Python and Boto3 to automate the process. This demonstrates key Data Engineering concepts including cloud storage management, automation, modular programming, and error handling.

---

## Project Goal

The main goals of this project are:

* Create an S3 bucket using Python
* Upload files from a local machine to S3
* Transform the raw data into clean valid data
* Upload transfromed data back to S3
* Delete files from S3
* Implement error handling using try/except blocks
* Organise the code using reusable functions
* Gain hands-on experience with AWS cloud services

---

## Tech Stack

| Tool       | Why                                                                  |
|------------|----------------------------------------------------------------------|
| Python     | Simple, widely used in Data Engineering, strong cloud integration.   |
| Boto3      | Official AWS SDK for Python; enables programmatic AWS interactions.  |
| Amazon S3  | Scalable, durable cloud object storage for data and ML workloads.    |
| AWS IAM    | Provides secure authentication and permission control.               |
| VS Code    | Lightweight, powerful development environment with rich extensions.  |


## Project Structure

<img width="807" height="217" alt="image" src="https://github.com/user-attachments/assets/e0a75579-52d1-4956-9fce-6043555ed6d7" />

---

## Application Workflow

<img width="1631" height="311" alt="image" src="https://github.com/user-attachments/assets/b772ddab-fcd2-47b4-8360-f6fbaa81105a" />


---

## Function Breakdown

### main()

| Section       | Details |
|---------------|---------|
| **Function**  | `main()` |
| **Purpose**   | Acts as the application's entry point and orchestrates the workflow. |
| **Why Useful**| Centralises execution logic, making the application easier to maintain and scale. |
| **Process**   | Create Bucket → Upload File → Delete File |


### 🪣 create_bucket()

| Section       | Details |
|---------------|---------|
| **Function**  | `create_bucket(bucket_name)` |
| **Purpose**   | Creates a new Amazon S3 bucket in the specified AWS region. |
| **Why Useful**| Automates infrastructure creation instead of manually using the AWS Console. |
| **Process**   | Bucket Name → AWS S3 → New Bucket Created |


 ### Screenshot
 
<img width="1867" height="446" alt="image" src="https://github.com/user-attachments/assets/a36dfd7e-10ba-4398-88db-0542d42d107f" />

---

### 📤 upload_file()

| Section       | Details |
|---------------|---------|
| **Function**  | `upload_file(bucket_name, file_path, object_key)` |
| **Purpose**   | Uploads a file from the local machine into an S3 bucket. |
| **Why Useful**| Common in data pipelines where datasets must be stored in cloud storage before processing. |
| **Process**   | Local File → Python Script → Amazon S3 Bucket |


### Screenshots (Before)

<img width="1113" height="362" alt="image" src="https://github.com/user-attachments/assets/9155cc60-98cb-47f3-adbf-1de57d5e77ba" />


### Screenshots (After Transformation Upload)

<img width="533" height="66" alt="image" src="https://github.com/user-attachments/assets/5adff9f7-a894-408b-ac98-8a853a317b4a" />

<img width="1126" height="278" alt="image" src="https://github.com/user-attachments/assets/d4171959-f73b-4167-a8a6-cd9f0987f6eb" />


---

### 🗑 delete_file()

| Section       | Details |
|---------------|---------|
| **Function**  | `delete_file(bucket_name, object_key)` |
| **Purpose**   | Deletes a file from Amazon S3. |
| **Why Useful**| Automates cleanup, archival, and reduces manual effort. |
| **Process**   | S3 Object → Delete Request → Object Removed |


### After


<img width="571" height="122" alt="image" src="https://github.com/user-attachments/assets/14537eab-40e7-4419-8c0f-0dcca21a8c8a" />


<img width="1378" height="516" alt="image" src="https://github.com/user-attachments/assets/5eedfb60-542f-43be-9edd-58a7fb3093b1" />


---

## Main Challenges Faced

### Challenge 1: Connecting Python to AWS

| Section       | Details |
|---------------|---------|
| **Challenge** | Connecting Python to AWS |
| **Problem**   | The application needed a secure way to communicate with AWS services. |
| **Solution**  | Used Boto3 and configured AWS credentials locally. |
| **Code**      | `s3 = boto3.client("s3", region_name=region)` |
| **Outcome**   | Python successfully authenticated and interacted with Amazon S3. |


---

### Challenge 2: Understanding S3 Folder Structure

| Section       | Details |
|---------------|---------|
| **Challenge** | Understanding S3 Folder Structure |
| **Problem**   | Expected S3 folders to behave like Windows directories; deleted files but folders still appeared. |
| **Solution**  | Learned that S3 does not store folders physically; they are prefixes in object keys. |
| **Example**   | `se-data-folder/meera/test_demo.csv` |
| **Outcome**   | Folder disappears only when no objects remain under that prefix. |


---

### Challenge 3: Error Handling

| Section       | Details |
|---------------|---------|
| **Challenge** | Error Handling |
| **Problem**   | AWS operations may fail due to invalid bucket names, missing permissions, missing files, or network issues. |
| **Solution**  | Implemented try/except blocks around all AWS operations. |
| **Code**      | `try: ... except ClientError as e: ...` |
| **Outcome**   | Prevents crashes and provides useful error messages. |


---

## How The Challenges Were Solved

| Challenge         | Solution                                         |
| ----------------- | ------------------------------------------------ |
| AWS Connectivity  | Connected using Boto3                            |
| Bucket Creation   | Built reusable create_bucket() function          |
| File Uploads      | Built upload_file() function                     |
| File Deletion     | Built delete_file() function                     |
| Error Handling    | Implemented try/except blocks                    |
| Code Organisation | Split functionality into separate Python modules |

---
## Error Handling Output

<img width="962" height="291" alt="image" src="https://github.com/user-attachments/assets/545c3ef2-80c7-45ff-98f6-dbbf4f6ad661" />

---

## Finished Product

The final solution is a Python-based automation code is capable of:

* Creating S3 buckets
* Reading Raw files From Amazon S3
* Uploading Transformed files to Amazon S3
* Deleting files from Amazon S3
* Handling AWS errors gracefully
* Executing all operations through a single entry point

---

## Why This Is Useful For Companies

Many organisations process large volumes of files every day.

| Section       | Details |
|---------------|---------|
| **Topic**     | Why This Is Useful For Companies |
| **Data Engineering** | Uploading raw datasets to cloud storage before transformation and processing. |
| **Analytics** | Storing reports, dashboards, and processed datasets. |
| **Machine Learning** | Storing training datasets and model outputs. |
| **Backup & Archiving** | Automatically moving files into cloud storage for long‑term retention. |

---

## Skills Demonstrated

### Technical Skills

| Section       | Details |
|---------------|---------|
| **Technical Skills** | Python Programming, AWS S3, Boto3, Cloud Storage Management, Error Handling, Modular Development |
| **Data Engineering Skills** | Cloud Integration, Storage Automation, Data Pipeline Foundations, Infrastructure Interaction, Workflow Automation |

---

## Future Improvements

If I were to continue developing this project, I would add:

| Improvement Area | Details |
|------------------|---------|
| **Logging** | Replace print statements with Python logging for better monitoring and audit trails. |
| **Environment Variables** | Move configuration values into a `.env` file for security and flexibility. |
| **Batch Uploads** | Allow multiple files to be uploaded in a single execution. |
| **Folder Deletion** | Add functionality to delete all objects under a given S3 prefix. |
| **Automated Testing** | Add unit tests using pytest to improve reliability. |
| **CI/CD** | Automate deployment using GitHub Actions or AWS CodePipeline. |
| **DataBricks** | Connection with data bricks to do analysis on the transformed data and connect with the either power BI or AI tool. |

---

## What I Would Do Differently

If I repeated this project, I would design it using a dedicated S3 service class from the beginning rather than creating individual scripts for each operation.

This would improve maintainability and make it easier to add additional functionality such as downloads, folder management, and batch processing.

---

## Conclusion

This project provided practical experience working with AWS S3 and Python. It demonstrated how cloud storage operations can be automated using Boto3 and reinforced key Data Engineering concepts such as cloud integration, automation, error handling, and modular code design.

The skills developed during this project are directly applicable to real-world Data Engineering roles where cloud storage and automated workflows form a core part of modern data platforms.





