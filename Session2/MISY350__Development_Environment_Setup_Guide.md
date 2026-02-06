**Topic:** VS Code, Git, GitHub & First Commit  
**Est. Time:** 30-45 minutes  
**Goal:** Configure your laptop as a professional development machine.

---

## Overview: Managing Code Versions (Version Control)

In this course, you will learn how to control and manage versions of your code like a professional. Git lets you save checkpoints (“commits”) on your laptop, and GitHub stores them online so you can submit work and collaborate. This also makes it safer to try AI suggestions—you can always go back to a working version.

We are setting up three key tools:
1.  **VS Code:** Your editor (where you write code).
2.  **Git:** Your version control “time machine” (tracks changes over time).
3.  **GitHub:** Your cloud vault (backs up your work online).

### Quick Vocabulary (Git Words You Must Know)

- **Repository (repo):** a project folder Git tracks.
- **Stage (`git add`):** choose which files go into your next commit.
- **Commit:** save a checkpoint of your project *on your laptop*.
- **Push:** upload your commits to *GitHub* (so others/instructor can see them).
- **Clone:** download a repo (files + history) to your computer for the first time.
- **Pull:** download the newest changes from GitHub to your computer.

---

## Part 1: Install VS Code (The Editor)

If you haven't already:

1.  **Download:** Go to [code.visualstudio.com](https://code.visualstudio.com/).
2.  **Install:** Download the version for your OS (Windows or macOS) and install it.
3.  **Launch:** Open VS Code to ensure it works.

> **Tip:** On macOS, when you open the zip file, drag the "Visual Studio Code" application into your "Applications" folder so it doesn't stay in "Downloads".

---

## Part 2: Install Git (The Tracker)

### Windows
1.  Download **Git for Windows** from [git-scm.com](https://git-scm.com/).
2.  Run the installer.
3.  **Important:** You can click "Next" through almost all options.
4.  **Restart VS Code** after installation is complete so it can "see" the new tool.

### macOS
1.  Open **Terminal** (Press `Cmd+Space`, type "Terminal", hit Enter).
2.  Type `git --version` and press Enter.
3.  **Scenario A:** If it shows a version number (e.g., `git version 2.39.0`), you are good.
4.  **Scenario B:** If a popup asks to install "Command Line Developer Tools", click **Install** and wait for it to finish.

---

## Part 3: Configure Git Identity (One-Time Setup)

**Why?** Every time you save a snapshot of your code (a "commit"), Git stamps it with your name and email. If you don't do this, Git will block you from saving work.

1.  Open VS Code.
2.  Open the **Integrated Terminal**:
    *   Menu: `Terminal` > `New Terminal`
    *   Shortcut (default): ``Ctrl + ` `` (the backtick key under Esc; same key as `~`).
3.  Run these two commands exactly (replace the values with yours):

```bash
git config --global user.name "Your Name"
git config --global user.email "your.email@example.com"
```

*(Nothing will "happen" after you press Enter—no news is good news.)*

---

## Part 4: Connect VS Code to GitHub

**Why?** We want VS Code to be able to talk to GitHub automatically so you don't have to type your password every time you save your work.

1.  **Sign Up:** If you don't have an account, go to [github.com](https://github.com/) and create one.
2.  **VS Code Sign-in:**
    *   In VS Code, look for the **Accounts** icon (a generic person icon) in the bottom-left sidebar.
    *   Click it and select **Sign in with GitHub**.
    *   A browser window will open. Click **Authorize VisualStudioCode**.
    *   "Open Visual Studio Code?" -> Click **Open**.

**Sanity Check:** Click the Accounts icon again. It should now say "GITHUB (YourUsername)".

---

## Part 5: The "Hello World" Activity (Test Your Setup)

Let's verify everything works by creating a dummy project and uploading it.

### Step A: Create a Project Folder
1.  Create a folder on your desktop (or Documents) named `misy350-test-drive`.
2.  In VS Code, go to **File > Open Folder...** and select `misy350-test-drive`.

### Step B: Initialize Git (Turn on the tracker)
1.  Open your Terminal in VS Code (``Ctrl + ` ``).
2.  Run:
    ```bash
    git init
    ```
    *   *Result: You should see "Initialized empty Git repository in..."*
    *   *Note: Your file explorer files might turn green or U (Untracked).*

### Step C: Create a File
1.  In the left sidebar (Explorer), click the "New File" icon.
2.  Name it `test.txt`.
3.  Type "Hello GitHub!" inside and save (`Ctrl+S` / `Cmd+S`).

### Step D: Stage and Commit (Save a checkpoint)
1.  **Stage:** Tell Git *which* files to save.
    ```bash
    git add .
    ```
    *(The `.` means "everything in this folder".)*
2.  **Commit:** Save the snapshot.
    ```bash
    git commit -m "My first computer-to-cloud commit"
    ```

**Commit vs. Push (important):**
- **Commit** = saves a checkpoint *on your laptop* (local history).
- **Push** = uploads your commits to *GitHub* (so others/instructor can see them).

### Step E: Push (Upload to GitHub)
This is the "magic" step where we publish a local folder to the internet.

1.  Go to the **Source Control** tab (the icon with 3 dots connected by lines) on the left sidebar.
2.  You should see a button that says **Publish Branch** or **Publish to GitHub**.
3.  Click it.
4.  VS Code will ask: *"Publish to GitHub private repository?"* or *"public repository?"*
    *   Select **private repository** for this test.
5.  Wait a moment. A notification will appear at the bottom right: *"Successfully published to..."*
6.  Click **Open on GitHub** to see your code online!

---

## Part 6: Creating a Repository on GitHub.com (Manual Method)

Use this when VS Code publish isn’t available (or your instructor asks you to make the repo on the website).

1.  **Go to GitHub:** Log in to [github.com](https://github.com/).
2.  **New Repo:** Click the **+** icon in the top-right corner and select **New repository**.
3.  **Settings:**
    *   **Repository Name:** Give it a clear name (e.g., `misy350-project1`).
    *   **Public/Private:**
        *   **Public:** Anyone can see your code (good for portfolios).
        *   **Private:** Only you (and people you invite) can see it (required for some class assignments).
    *   **Initialize with included files:**
        *   Usually, leave "Add a README" **unchecked** if you already have code on your computer.
        *   Check it only if you are starting purely from the website.
4.  **Create:** Click **Create repository**.

After you create it, GitHub will show you the commands to connect your local folder and push (copy/paste the exact commands from the page).

---

## Part 7: Getting Code from GitHub

**Scenario:** Your instructor gives you a link to starter code (e.g., from GitHub Classroom) and asks you to get it onto your computer. There are two ways to do this.

### Option A: Cloning (Recommended/Professional)
**Definition:** Downloads the files *and* the Git history.

**Important:** Cloning does *not* automatically give you permission to push.  
You can only `git push` if you have **write access** to that repo (GitHub Classroom repos usually do; random public repos usually don’t).

1.  **Copy the URL:** On the GitHub page, click the green **Code** button -> Copy the **HTTPS** URL (ends in `.git`).
2.  **Run the Command:**
    *   Open VS Code Terminal (``Ctrl + ` ``).
    *   Navigate to the folder where you want to download the repo (example on macOS: `cd ~/Documents`).
    *   Run: `git clone PASTE_URL_HERE`
3.  **Open Folder:** Go to **File > Open Folder...** and select the new folder created by the clone command.

### Option B: Download ZIP (Manual/Simple)
**Definition:** Downloads just the files (snapshot). No Git history is attached. Use this if `git clone` fails or if you just want to look at the code.

1.  **Download:**
    *   On the GitHub page, click the green **Code** button.
    *   Select **Download ZIP**.
2.  **Extract (Crucial Step):**
    *   Find the ZIP file in your Downloads folder.
    *   **Windows:** Right-click -> **Extract All...** -> Extract.
    *   **macOS:** Double-click the file to unzip it.
3.  **Open in VS Code:**
    *   In VS Code, go to **File > Open Folder...**.
    *   Select the **unzipped folder** (ensure you are not trying to open the `.zip` file itself!).

**Note:** If you use Option B (ZIP) and want to save versions later, you must run `git init` manually inside that folder (see Part 5, Step B). Option A sets up Git history + the GitHub remote automatically.

---

## Part 8: The Daily Git Workflow (Every Lab)

Run this cycle every time you work:

1) **Pull** the latest version (start of work)
```bash
git pull
```

2) **Check what changed**
```bash
git status
```

3) **Stage** your changes
```bash
git add .
```

4) **Commit** (save a checkpoint with a message)
```bash
git commit -m "Describe what you changed"
```

5) **Push** to GitHub (submit/backup)
```bash
git push
```

---

## Part 9: Project Files

These files help your project run on different computers and avoid committing junk or secrets.

### 9.1 `.gitignore` (What it is, and why it matters)

**What it is:** A file that tells Git which files/folders to *not* track.  
**Use when:** your project generates files that shouldn’t be submitted (downloads, caches, build outputs, secrets).

**Common examples you should NOT commit:**
- Python environment folders: `.venv/`
- Python cache: `__pycache__/`, `*.pyc`
- Node dependencies: `node_modules/`
- Build output: `dist/`, `build/`
- Secrets/config: `.env`
- OS junk: `.DS_Store` (macOS), `Thumbs.db` (Windows)

**Important:** `.gitignore` only stops *new/untracked* files from being added.  
If you already committed a file (example: `.env`), adding it to `.gitignore` does *not* remove it from GitHub by itself.

### 9.2 Python Virtual Environments (`.venv`) (What/When)

**What it is:** A project-specific Python install + packages (keeps projects from interfering with each other).  
**Use when:** you install packages like `streamlit`, `pandas`, `requests`, etc.

**Create a virtual environment (run once per project):**
```bash
python -m venv .venv
```

If `python` doesn’t work on Windows, try:
```powershell
py -m venv .venv
```

**Activate it (run each time you open a new terminal):**

- macOS/Linux (zsh/bash):
```bash
source .venv/bin/activate
```

- Windows (PowerShell):
```powershell
.venv\Scripts\Activate.ps1
```

### 9.3 `requirements.txt` (Dependencies List)

**What it is:** A list of Python packages needed to run your project.  
**Use when:** you move to a new computer, your instructor grades your repo, or you deploy (ex: Streamlit Community Cloud).

**Install dependencies (fresh machine):**
```bash
pip install -r requirements.txt
```

**Update `requirements.txt` after you install something new:**
```bash
pip freeze > requirements.txt
```

**Example: Add Streamlit (a course dependency)**
```bash
# 1) Activate your virtual environment first (see 9.2 above)
# macOS/Linux:
source .venv/bin/activate
# Windows PowerShell:
# .venv\Scripts\Activate.ps1

# 2) Install a new package
pip install streamlit

# 3) Record dependencies for submission/deployment
pip freeze > requirements.txt
```

**Rules of thumb:**
- Commit `requirements.txt`
- Do **not** commit `.venv/`

**Streamlit note:** Streamlit Community Cloud reads `requirements.txt` to install your packages during deployment.

### 9.4 `.env` + Environment Variables (Secrets + Configuration)

**What it is:** Environment variables are key/value settings provided *outside* your code (ex: API keys).  
**Use when:** you need secrets (OpenAI key, database password) or settings that change by computer (dev vs. production).

**Golden rule:** never commit secrets.
- Don’t commit `.env`
- Do commit `.env.example` (a template with fake/blank values)

#### 9.4.1 Set an environment variable in your terminal (simple)

- macOS/Linux:
```bash
export API_KEY="paste_key_here"
```

- Windows PowerShell:
```powershell
$env:API_KEY="paste_key_here"
```

In Python, you can read it like this:
```python
import os

api_key = os.getenv("API_KEY")
```

#### 9.4.2 Use a local `.env` file (only if your project loads it)

**Note:** Python does *not* automatically read `.env` files. Many projects use a helper library (ex: `python-dotenv`) or framework settings to load it.

**Streamlit note:** In Streamlit Community Cloud, store secrets in the app’s Secrets settings (not in your repo). We will talk about this later.

### 9.5 Commit vs. Don’t Commit (Cheat Sheet)

**Commit these:**
- Your source code (`.py`, `.js`, `.jsx`, etc.)
- `requirements.txt` (Python) or `package.json` / `package-lock.json` (Node)
- `README.md` (how to run your project)

**Do NOT commit these:**
- `.venv/`, `__pycache__/`, `node_modules/`
- `.env` (anything with keys/passwords)
- Build output folders unless instructed (`dist/`, `build/`)

---

## Part 10: Pitfalls + Quick Fixes

### Quick Fixes for Common Mistakes

- **`git` not found**: Git isn’t installed (re-do Part 2).
- **“Author identity unknown”**: Run the two `git config --global ...` commands (Part 3).
- **Authentication failed / password rejected**: Sign into GitHub in VS Code again (Part 4).
- **Push rejected because the remote has changes**: Run `git pull` then try `git push` again.
- **Permission denied when pushing**: You cloned a repo you don’t have write access to—ask for the correct repo (GitHub Classroom) or push to your own repo instead.

#### “I accidentally committed something that should be ignored” (example: `.env`)

1) Add it to `.gitignore` (so it won’t be re-added)
2) Remove it from Git tracking (keeps your local file)
```bash
git rm --cached .env
git commit -m "Stop tracking .env"
git push
```

If the file contained a real secret, assume it’s exposed and rotate/regenerate that key.

#### “I accidentally committed `.venv/` or `node_modules/`”

1) Make sure it’s listed in `.gitignore`
2) Remove it from Git tracking
```bash
git rm -r --cached .venv
git rm -r --cached node_modules
git commit -m "Remove generated folders from repo"
git push
```

---

### Critical Warning (Edit Locally, NOT on GitHub)

**The Golden Rule:** Never edit code directly on the GitHub website if you are also working on your laptop.

**The Issue:**
1.  If you edit a file on GitHub (e.g., changing `README.md` in the browser), the "Cloud" version of your project changes.
2.  Your "Laptop" version does not know about this change.
3.  When you work on your laptop and try to `git push`, Git will **reject** your work because "the remote contains work you do not have."
    *   *Example error:* This causes "Merge Conflicts" which are painful to fix.

**The Correct Workflow:**
Always follow this one-way street:  
`Laptop Edit` -> `Push` -> `GitHub`

**If you MUST edit on the website:**
You must run `git pull` on your laptop **immediately** before doing any new work. This downloads the cloud changes to your machine so they are back in sync.

---

## Appendix: The AI Assistant (Copilot Chat)

Since this is an AI-assisted course, you need to know how to "drive" the AI properly in VS Code.

**1. Open the Chat Interface**
*   Click the **Chat Bubble icon** in the Sidebar (usually on the left or in a secondary right sidebar).
*   *Shortcut:* `Cmd + Ctrl + I` (Mac) or `Ctrl + Alt + I` (Windows).

**2. Model Selection (The "Brain")**
*   At the top of the chat window, you might see a dropdown (e.g., "Copilot", "GPT-4o", "Claude 3.5 Sonnet").
*   **What they mean:**
    *   **GPT-4o:** Fast, good at logic and general coding.
    *   **Claude 3.5 Sonnet:** Excellent at writing large chunks of code and following complex instructions.
*   *Tip: If you don't see this, you are on the default model, which is fine for now.*

**3. "Agents" & Context (@mentions)**
*   The AI doesn't automatically read your mind or every file. You must direct it using the `@` symbol:
    *   **`@workspace`**: "Read my entire project." Use this when asking about how files connect or when asking it to fix a bug that involves multiple files.
    *   **`@terminal`**: "Read my error message." Use this when a command fails.
    *   **`@vscode`**: "Help me configure the editor." Use this to find settings or learn shortcuts.

**4. Conversation Discipline**
*   **Adding New Conversations:** See the **`+` (Plus)** icon at the top of the chat? Click it often.
*   **Why?** If you switch topics (e.g., from "installing Git" to "writing Python"), the AI gets confused by the old history. **Always start a fresh chat for a fresh problem.**

---

### DISABLE Code Completions (Ghost Text)

**Important Rule:** There are *two* Copilots.
1.  **Copilot Chat:** The sidebar conversation. **(Maybe Allowed in Cases)**
2.  **Copilot "Ghost Text":** The tool that writes code in the editor *while you type*. **(DISABLED)**

**Why?**
We want to separate "thinking" from "typing". You should discuss logic in the Chat (which creates a record of your work), but you must type the code yourself to learn the syntax. "Ghost text" inserts code automatically, which often bypasses the learning process and can introduce bugs you don't notice.

**How to Disable It:**
1.  Look at the bottom status bar of VS Code (usually the bottom right corner).
2.  Find the small Copilot icon (it looks like a generic face or a GitHub logo).
3.  Click it and select **Disable Completions** (or "Disable Globally").
4.  Verify that the icon now has a \ (slash) through it or looks "off".

---

## Questions This Guide Answers

- What is **Git** and what is **GitHub** (and why do we use both)?
- What does “version control” mean in this course?
- How do I install **VS Code**?
- How do I install **Git** on Windows or macOS?
- How do I open the VS Code terminal?
- Why do I need to set `git config --global user.name` and `user.email` (and how do I do it)?
- How do I sign into GitHub from VS Code (and why does it matter)?
- How do I create a new repository on GitHub.com (manual method)?
- How do I do a first test project and publish it to GitHub?
- What does **stage** (`git add`) mean?
- What’s the difference between **commit** and **push**?
- What does **clone** mean, and when should I clone vs download a ZIP?
- Why can’t everyone push to every repo they clone (write access)?
- What should my “daily Git workflow” be (`pull → status → add → commit → push`)?
- What is `.gitignore`, and what files should never be committed?
- What is a Python virtual environment (`.venv`), and why don’t we commit it?
- What is `requirements.txt`, and how do I install/update dependencies?
- How do I add a new dependency (example: install Streamlit and update `requirements.txt`)?
- What are `.env` files / environment variables, and why are they treated as secrets?
- Why should I avoid editing code directly on the GitHub website?
- What should I try if `git push` is rejected because the remote has changes?
- How do I use Copilot Chat responsibly (and disable ghost text completions)?