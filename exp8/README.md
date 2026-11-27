# Experiment No. 8
# Security Testing of a Web Application Using Docker

## Requirements

- Windows 10 or Windows 11
- Docker Desktop
- Google Chrome
- Internet connection

No separate installation of Python, OWASP ZAP, or OWASP Juice Shop is required.

---

## Step 1: Start Docker Desktop

1. Open Docker Desktop.
2. Wait until Docker Desktop shows that it is running.
3. Open Windows PowerShell.

Verify Docker installation:

    docker --version

    docker compose version

---

## Step 2: Create the Experiment Folder

Open PowerShell and execute:

    mkdir STAA_Experiment8

    cd STAA_Experiment8

Create a folder for security reports:

    mkdir reports

---

## Step 3: Download OWASP Juice Shop

Download the Docker image:

    docker pull bkimminich/juice-shop

Wait until the download is completed.

---

## Step 4: Run OWASP Juice Shop

Execute:

    docker run -d --name juice-shop -p 127.0.0.1:3000:3000 bkimminich/juice-shop

Check the running container:

    docker ps

Verify that the container named `juice-shop` is running.

---

## Step 5: Open the Web Application

Open Google Chrome.

Enter the following URL:

    http://localhost:3000

The OWASP Juice Shop homepage should appear.

Take a screenshot of the homepage.

Save the screenshot as:

    Experiment8_Application.png

---

## Step 6: Download OWASP ZAP Docker Image

Open PowerShell in the experiment folder.

Execute:

    docker pull ghcr.io/zaproxy/zaproxy:stable

Wait until the image download is completed.

---

## Step 7: Perform the Baseline Security Scan

Execute the following command in PowerShell:

    docker run --rm -t -v "${PWD}/reports:/zap/wrk/:rw" ghcr.io/zaproxy/zaproxy:stable zap-baseline.py -t http://host.docker.internal:3000 -r security-report.html

Wait until the scan is completed.

The report will be saved inside the `reports` folder.

---

## Step 8: Perform the Full Security Scan

Execute:

    docker run --rm -t -v "${PWD}/reports:/zap/wrk/:rw" ghcr.io/zaproxy/zaproxy:stable zap-full-scan.py -t http://host.docker.internal:3000 -r full-security-report.html

Wait until the scan is completed.

This scan may take several minutes.

Use this command only against your local OWASP Juice Shop training application.

---

## Step 9: Open the Security Reports

Execute:

    explorer reports

Open the following files in Google Chrome:

    security-report.html

    full-security-report.html

Review the security alerts.

Record the following information:

- Alert name
- Risk level
- Affected URL
- Evidence
- Recommended solution

Take a screenshot of the security report.

Save it as:

    Experiment8_Security_Report.png

---

## Step 10: Perform Manual Security Testing

Open the application:

    http://localhost:3000

Perform the following test cases.

| Test Case | Test Activity | Expected Result |
|---|---|---|
| ST-02 | Enter invalid login credentials | Login rejected |
| ST-04 | Submit registration with empty fields | Validation message displayed |
| ST-05 | Enter invalid email | Invalid email rejected |
| ST-07 | Access protected page without login | Access denied |
| ST-08 | Logout and revisit account page | Session access denied |
| ST-17 | Enter harmless HTML test input | Input handled safely |
| ST-29 | Inspect response headers | Appropriate security settings |

Record the actual result and status of each test case.

---

## Step 11: Prepare the Security Testing Report

Record the following details in the practical file:

- Application name: OWASP Juice Shop
- Testing tool: OWASP ZAP
- Execution environment: Docker Desktop
- Total test cases executed
- Number of passed test cases
- Number of failed test cases
- Number of blocked test cases
- Identified security vulnerabilities
- Severity of vulnerabilities
- Recommended corrective actions

Calculate the pass percentage:

    Pass Percentage =
    (Passed Test Cases / Executed Test Cases) * 100

Use the actual results from your testing.

---

## Step 12: Verify the Final Folder Structure

The experiment folder should contain:

    STAA_Experiment8/
    |
    |-- reports/
    |   |
    |   |-- security-report.html
    |   |
    |   |-- full-security-report.html
    |
    |-- Experiment8_Application.png
    |
    |-- Experiment8_Security_Report.png

---

## Step 13: Stop the Application

After completing the experiment, execute:

    docker stop juice-shop

Remove the container:

    docker rm juice-shop

The security reports will remain inside the experiment folder.

---

## Expected Output

1. OWASP Juice Shop runs successfully in Docker.
2. OWASP ZAP performs security scans inside Docker.
3. Security alerts are displayed in the generated reports.
4. Manual security test cases are executed.
5. Security testing reports are generated in HTML format.
6. Practical screenshots and observations are recorded.

---

## Troubleshooting

### Docker command not recognized

Open Docker Desktop and verify that Docker is running.

### Juice Shop page does not open

Check the container:

    docker ps

If the container is not running:

    docker start juice-shop

### Port 3000 is already in use

Stop the application using port 3000 or use another available port.

### ZAP cannot connect to Juice Shop

Verify that Juice Shop is running and use:

    http://host.docker.internal:3000

Do not use `localhost:3000` from inside the ZAP container.

### Report file is not generated

Verify that the `reports` folder exists and that the Docker command includes the correct volume mapping.

---

## Conclusion

Security testing of the OWASP Juice Shop web application was performed using Docker containers. OWASP ZAP was used to scan the application, identify security alerts, and generate HTML security reports. Manual security test cases were also executed and their results were recorded.

The experiment demonstrates Docker-based security testing without separately installing OWASP ZAP, OWASP Juice Shop, or Python on Windows.