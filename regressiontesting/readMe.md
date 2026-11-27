## 6. Installation Process

### Step 6: Install Playwright Browser

After installing Playwright and Pytest, install the Chromium browser required for automated testing.

Open the VS Code terminal and execute the following command:

```bash
python -m playwright install chromium
```

Wait until the browser installation is completed.

Verify the installation by executing:

```bash
pytest --version
```

Expected output:

```text
pytest x.x.x
```

The installation of Playwright, Pytest, and Chromium is now completed.

## 7. Browser Configuration

Playwright supports browser automation using Chromium, Google Chrome, and Brave.

### Option 1: Use Playwright Chromium

Playwright Chromium is the default browser provided by Playwright. It is recommended for beginners because it does not require a separate browser installation.

Use the following browser configuration in the Python program:

```python
browser = p.chromium.launch(headless=False)
```

### Option 2: Use Google Chrome

To perform regression testing using Google Chrome, install Google Chrome on your computer.

Use the following browser configuration:

```python
browser = p.chromium.launch(
    channel="chrome",
    headless=False
)
```

### Option 3: Use Brave Browser

To perform regression testing using Brave, install Brave on your computer.

Use the following browser configuration:

```python
browser = p.chromium.launch(
    executable_path="C:/Program Files/BraveSoftware/Brave-Browser/Application/brave.exe",
    headless=False
)
```

If Brave is installed in a different location, provide the actual path of the `brave.exe` file.

### Note

The `headless=False` setting opens the browser window during test execution. This allows the tester to observe the automated testing process.