# Market News Viewer

This project is a simple, elegant webpage that displays the latest news about mutual funds and key U.S. economic indicators from the FRED database.

It is built with a secure architecture that includes:
1.  **Frontend:** A static HTML, CSS, and JavaScript page.
2.  **Backend:** A Python serverless function that runs in the cloud to securely handle API keys.

This project is designed for easy deployment with a free **Vercel** account.

## How to Deploy (The Secure Way)

Follow these steps exactly to get your project live. This process ensures your API keys remain secret.

### Step 1: Upload to GitHub

1.  **Create a new GitHub Repository:**
    *   Log in to your GitHub account.
    *   Create a new **public** repository (e.g., `market-news-viewer`).

2.  **Upload the Files:**
    *   In your new repository, click "Add file" -> "Upload files".
    *   Drag and drop the **entire** `market-news-viewer` folder contents into the upload area. This includes `index.html`, `style.css`, `script.js`, `requirements.txt`, and the `api` folder with `get_data.py` inside it.
    *   Commit the files directly to the `main` branch.

### Step 2: Deploy with Vercel

1.  **Sign Up for Vercel:**
    *   Go to [https://vercel.com/signup](https://vercel.com/signup).
    *   Sign up for a free "Hobby" account. The easiest way is to sign up using your GitHub account.

2.  **Create a New Vercel Project:**
    *   Once you are on your Vercel dashboard, click **"Add New..."** -> **"Project"**.
    *   Under "Import Git Repository", find and select your `market-news-viewer` repository and click **"Import"**.
    *   You can leave all "Project Settings" as they are. Vercel will automatically detect that this is a Python project with a serverless function.

3.  **Add Your Secret API Keys:**
    *   Before you deploy, expand the **"Environment Variables"** section.
    *   You need to add two variables here. These are your secret keys.
    *   **Variable 1:**
        *   **Name:** `NEWS_API_KEY`
        *   **Value:** Paste your NewsAPI key (`9124be1...`)
    *   **Variable 2:**
        *   **Name:** `FRED_API_KEY`
        *   **Value:** Paste your FRED API key (`bdc2ff5...`)
    *   Make sure the names are spelled exactly as above.

4.  **Deploy:**
    *   Click the **"Deploy"** button.
    *   Vercel will now build and deploy your project. It might take a minute or two. You'll see it installing the Python requirements from your `requirements.txt` file.

### Step 3: View Your Live Site

*   After deployment is complete, Vercel will show you a screenshot of your new site and provide you with the public URL (e.g., `market-news-viewer.vercel.app`).
*   Click the link to visit your live, working, and secure Market News Viewer!
