# Study Hours Calculator

Python and Flask calculate weekly study time. Enter 2.5 hours per day and 5 days to get 12.5 hours. The site needs no database.

## Run on Ubuntu

Open Terminal in the folder containing this README.

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m flask --app app run
```

Open http://127.0.0.1:5000. If creating the virtual environment fails because venv is missing, install it using `sudo apt install python3-venv`.

## Set up deployment once

1. In Chrome, [create an empty GitHub repository](https://github.com/new) called `study-hours`. Leave the README, license and .gitignore options unchecked.
2. In Ubuntu Terminal, check that `node --version` and `npm --version` work. Use Node.js 24 for this guide. From the project folder, run:

   ```bash
   npx --yes vercel@latest login
   npx --yes vercel@latest link
   cat .vercel/project.json
   ```

   Complete the login in your browser. In the link prompts, select your Vercel account, create a new project, accept the proposed Flask settings and use `./` as the code directory. If asked to connect a Git repository, skip that step. This project uses the GitHub Actions workflow for deployments.
3. [Create a Vercel token](https://vercel.com/account/tokens). Give it access to the scope where you created the project and choose an expiry after your evaluation.
4. In your GitHub repository, open **Settings → Secrets and variables → Actions → New repository secret**. Add these three repository secrets:

   | GitHub secret | Value |
   | --- | --- |
   | `VERCEL_TOKEN` | Your Vercel access token |
   | `VERCEL_ORG_ID` | The `orgId` from `.vercel/project.json` |
   | `VERCEL_PROJECT_ID` | The `projectId` from `.vercel/project.json` |

   Copy only the value inside the quotes for each ID. Keep the token out of code and screenshots.
5. Push the project from the same folder. Replace `YOUR-USERNAME` with your actual GitHub username:

   ```bash
   git init -b main
   git add .
   git commit -m "Add Flask app and Vercel deployment workflow"
   git remote add origin https://github.com/YOUR-USERNAME/study-hours.git
   git push -u origin main
   ```

   If Git asks you to set your name and email, set them using `git config user.name "Your Name"` and `git config user.email "Your GitHub email"`, then rerun the commit. For HTTPS authentication use GitHub CLI credentials or a GitHub token with permission to push code and workflow files.

## Verify the first deployment

1. Open your GitHub repository's **Actions** tab and wait for **Deploy Flask to Vercel** to show a green check.
2. In the Vercel project dashboard, open the production domain from **Domains**. Keep this same URL for the evaluation.
3. Confirm the page displays **Study Hours Calculator** and test that 2.5 hours for 5 days gives 12.5 hours.

## Demonstrate a change during the evaluation

Change the `TITLE` in `app.py` to whatever your instructor requests. For practice, try `TITLE = "Weekly Study Planner"`.

```bash
git add app.py
git commit -m "Update the homepage title"
git push
```

On GitHub, open the new Actions run and check that it belongs to your new commit. When it succeeds, refresh the same production domain. The page heading and browser tab should show the new title.

The workflow in `.github/workflows/deploy.yml` listens for pushes to `main`. It checks out the pushed commit and runs the Vercel CLI with `--prod`, which updates the project's production domain. Vercel's built-in Git deployment is disabled in `vercel.json` so the Actions run is what deploys the change.

If there is no Actions run, confirm the push went to `main` and the workflow file is visible under `.github/workflows/` in GitHub. If the run fails, open the failed step and check the three secrets and token scope. If the deployment succeeds but you still see the old title, check that you opened the production domain and that the run uses your latest commit.

References
- [Flask on Vercel](https://vercel.com/docs/frameworks/backend/flask)
- [Vercel CLI deployment](https://vercel.com/docs/cli/deploy)
- [GitHub repository secrets](https://docs.github.com/en/actions/how-tos/write-workflows/choose-what-workflows-do/use-secrets)
