# Django MyCareerHub

Django-based full-stack web application that provides a single source of truth for career data, generates ATS-compliant resumes, and builds a static portfolio site featuring pinned GitHub repositories. It is a minimally viable product (MVP).

## Portfolio Site

[Portfolio publishing repo](https://github.com/simplenotsimpler/simplenotsimpler.github.io)

[GitHub page](https://simplenotsimpler.github.io/)

[SimpleNotSimpler.com](https://simplenotsimpler.com/)

## Details

- Targets a single developer or IT professional who can modify and maintain the code.
  - Implements a singleton pattern for demographic data.
  - Keeps authentication intentionally simple.
- As an MVP, heavily uses the Django admin interface.
  - Focuses on data structure and functionality rather than backend aesthetics.
  - Skips adding an admin theme.
    - Available options do not consistently meet accessibility and semantic HTML requirements.
    - Additional dependencies, security risks, and maintenance overhead are minimized.
- Generates ATS-compliant resumes rather than supporting multiple templates.
- Generates the static, public-facing portfolio site.
- Uses ChatGPT for research and assistance with solving specific development problems.

**Note:** Leveraged external ETL processes and tools, including Power Query, to prepare personal career data. This repository includes sample data only.

## Why Django?

- Follows a mature, batteries-included approach that solves core issues, including administration and authentication, while allowing for flexible adaptation.
- Simplifies development with a single repository, Django's built-in development server, and a minimally interactive front-end.
- Leverages Python's stable, developer-friendly ecosystem.
- Prioritizes long-term maintainability through intentional simplicity.
  - Reduces reliance on rapidly changing JavaScript frameworks.
  - Limits unnecessary complexity and tight coupling associated with React Server Components and Next.js.

## Technology

- **Python:** 3.12
- **Django:** 6.1
- **Operating System:** Ubuntu 24.04 LTS (WSL)
- **Databases:** SQLite

## Getting Started

The instructions below assume Ubuntu 24.04 under WSL and Python 3.12. Run the commands from the repository root.

### Dependency Management

This project uses **pip** rather than **uv** for dependency management. Dependencies are organized into separate requirements files under `requirements/` to keep the different dependency categories distinct while using pip:

- **`django.txt`:** Django and its core dependencies.
- **`django-third-party.txt`:** Third-party Django applications and integrations.
- **`python.txt`:** Additional Python libraries used by the application.
- **`dev.txt`:** Development and maintenance tools.

The root `requirements.txt` includes all four files, providing a single entry point for installing the complete development environment.

### Set Up the Environment

Create and activate a virtual environment, then install the project dependencies:

```bash
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip==26.2.2
python -m pip install -r requirements.txt
```

### Configure Environment Variables

Copy the sample environment file and edit the local copy:

```bash
cp .env.sample .env
```

Generate a unique Django secret key with:

```bash
python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
```

Set `SECRET_KEY` in `.env` to the generated value.

**Choose the database configuration:**

- **Standard setup:** Set `USE_SAMPLE_DATA=False` to use the real-data database. Configure `REAL_LOCAL_DB_NAME` with the local SQLite database filename.
- **Sample setup:** Set `USE_SAMPLE_DATA=True` to use the sample database. Configure `SAMPLE_LOCAL_DB_NAME` with a local SQLite filename, such as `sample.sqlite3`. This keeps sample data separate from the real-data database.

Selecting the sample database does not automatically populate it with sample records. Data loading is handled separately through the project menu.

Keep the remaining entries from `.env.sample`, including settings for both database configurations. Backup, export, and static-site paths can remain placeholders for basic local development but must be set to valid locations before using their respective helper scripts.

Set `GH_TOKEN` to a valid GitHub token to enable retrieval of pinned repositories for the portfolio page.

### Apply Database Migrations

Create the local database and apply the migrations:

```bash
python manage.py migrate
```

### Load Lookup Tables and Optional Sample Data

After applying migrations, use the project menu to load the default lookup tables or optional sample data:

```bash
python menu.py
```

At the **Main Menu**, select `1` (Load data) to open the **Load Data Menu**.

The available options include:

- **A:** Load default lookup tables. Recommended when setting up a new database for entering your own data.
- **B–E:** Load individual components of the sample data.
- **F:** Load all sample data, including lookup tables, core career data, resume data, portfolio media, and portfolio data.

Loading sample data is optional. Choose `A` to load only the lookup tables, or `F` to populate the application with the complete sample dataset. The full sample-data option loads the components in the required order.

### Create an Admin User

Create a local superuser account for the Django admin:

```bash
python manage.py createsuperuser
```

### Run the Development Server

Start Django's development server:

```bash
python manage.py runserver
```

Open the portfolio site at <http://127.0.0.1:8000/> or the admin interface at <http://127.0.0.1:8000/admin/>.

## Apps

- **Core:** Stores foundational career data, including demographics, positions held, education, skills, and shared utilities.
- **Reports:** Generates printable career data reports such as contact lists, work history, education history, etc. Used when completing job applications and updating profiles, e.g., LinkedIn and Indeed.
- **Resume:** Generates ATS-compliant resumes from selected career data. Formats: print-friendly HTML, Word.
- **Portfolio:** Generates the public-facing portfolio site using selected career data and pinned GitHub repositories.

## Deployment details

- Local development using Django's built-in development server.
  - Avoids storing personal information in a cloud environment due to security and maintenance considerations.
  - Reduces reliance on third-party services that may change availability, features, or support over time.
  - Maintains a local Django instance for managing data, generating resumes, and publishing a static portfolio site via Django Distill.
- Includes helper scripts for common local development tasks.

## Publishing the Static Portfolio

After entering and reviewing the career and portfolio data in MyCareerHub, generate the static portfolio using Django Distill.

Before generating the site, configure the following paths in `.env`:

- **`DISTILL_DIR`:** Output directory for the generated static site. The sample configuration uses `<user>.github.io/docs` for a top-level GitHub Pages repository. Using the `docs` subdirectory prevents generated files from overwriting `.git` and other files in the repository root.
- **`STATIC_SITE_REPO_DIR`:** Top-level directory of the local GitHub Pages repository (e.g., `<user>.github.io`).
- **`STATIC_SITE_README`:** Source path to the portfolio README (`documentation/portfolio_docs/README.md`).
- **`STATIC_SITE_LICENSE`:** Source path to the portfolio license (`documentation/portfolio_docs/LICENSE`).

A valid `GH_TOKEN` is needed to retrieve pinned GitHub repositories for the portfolio.

Generate the static site and collect static files:

```bash
python manage.py runscript publish_to_github
```

When prompted, enter `yes` to copy the portfolio README and LICENSE into the GitHub Pages repository root, or `no` to skip copying them.

The script generates the static site and optionally copies the documentation files locally. It does not commit or push changes to GitHub. Review the generated files, then commit and push the changes from the local GitHub Pages repository.

# License

This project is [MIT licensed](./LICENSE).
