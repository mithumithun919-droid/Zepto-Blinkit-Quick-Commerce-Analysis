# Publish your Zepto vs Blinkit project on GitHub

## 1. Prepare the files

Extract the ZIP file. Open the extracted `zepto-blinkit-analytics` folder in VS Code. Verify you see `app.py`, `README.md`, `data`, `assets`, and `presentation` at the root. Run the website using the commands in README.md before publishing.

## 2. Create the GitHub repository

Sign in to GitHub and create a **new repository**.

- Repository name: `zepto-blinkit-quick-commerce-analysis`
- Description: `Excel and full-stack web dashboard for Zepto vs Blinkit quick-commerce sales, delivery, category and customer analytics.`
- Visibility: Public (for a portfolio) or Private (for personal review).
- If you will push through Git, do not initialise it with another README, licence or .gitignore; these project files are already prepared.

Only publish if you are allowed to share your workbook and dataset. The packaged workbook is synthetic academic data, but review the original file before publishing, particularly its external Excel links and any workbook metadata.

## 3. Upload using Git (recommended)

Install Git if `git --version` is not recognised. From the VS Code terminal in the project root:

```powershell
git init
git add .
git commit -m "Add Zepto vs Blinkit Excel analytics and full-stack dashboard"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/zepto-blinkit-quick-commerce-analysis.git
git push -u origin main
```

Replace `YOUR_USERNAME` with your own GitHub username. Authenticate using Git Credential Manager/browser sign-in when prompted. If Git asks for your author identity, configure your real preferred name and email with `git config --global user.name "YOUR NAME"` and `git config --global user.email "YOUR EMAIL"`.

Alternative: GitHub Desktop can add the extracted folder as a local repository, commit all files and publish it. You can also use GitHub's browser upload interface to upload the extracted files and folder structure. Do not upload only the ZIP if you want the repository README and screenshots to render directly.

## 4. Verify the repository

Check that the root README renders its four screenshots and that the `data/` workbook and `presentation/` file download. Confirm source code is visible in `app.py`, `analytics.py`, `templates/` and `static/`.

Suggested repository topics: `excel-dashboard`, `data-analytics`, `quick-commerce`, `python`, `fastapi`, `javascript`, `portfolio-project`.

## 5. Optional: deploy the Python website

GitHub stores the source code but does not run the Python backend. GitHub Pages alone cannot serve FastAPI. To obtain a public website URL, use a Python-compatible host and connect the GitHub repository. For example, configure a Render web service with:

- Build command: `pip install -r requirements.txt`
- Start command: `uvicorn app:app --host 0.0.0.0 --port $PORT`
- Health check path: `/health`

Verify the host's current plan, pricing and deployment settings before using it. When deployed successfully, use the URL assigned by the host and add it to your GitHub repository's About section and README. This package has not been published or deployed on your behalf.
