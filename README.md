# Django MyCareerHub

Django-based full-stack site that provides a single source of truth for my career data. It is a minimally viable product (MVP).

## Live Site

TBD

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
- Simplifies development with a single repository, server environment, and minimally interactive front-end.
- Leverages Python's stable, developer-friendly ecosystem.
- Prioritizes long-term maintainability through intentional simplicity.
  - Reduces reliance on rapidly changing JavaScript frameworks.
  - Limits unnecessary complexity and tight coupling associated with React Server Components and Next.js.

## Technology

- **Python:** 3.12
- **Django:** 5.2
- **Operating System:** Ubuntu 24.04 LTS (WSL)
- **Databases:** SQLite, PostgreSQL

## Apps

- **Core:** Stores foundational career data, including demographics, positions held, education, skills, and shared utilities.
- **Reports:** Generates printable career data reports such as contact lists, work history, education history, etc. Used when completing job applications and updating profiles, e.g., LinkedIn and Indeed.
- **Resume:** Generates ATS-compliant resumes in PDF and Word formats from selected career data.
- **Portfolio:** Generates the public-facing portfolio site using selected career data and pinned GitHub repositories.

## Deployment details

### Deployment Options

- Cloud deployments, such as VPS hosting, private cloud, etc.
- Local deployment.
  - Avoids storing personal information in a cloud environment due to security and maintenance considerations.
  - Reduces reliance on third-party services that may change availability, features, or support over time.
  - Maintains a local Django instance for managing data, generating resumes, and publishing a static portfolio site via Django Distill.

### Optional components

- Contact Form - project is intended to be compatible with both static deployments (e.g. Django Distill + GitHub Pages) and traditional Django server deployments. The contact form, email model, and SMTP settings are retained as an optional example for server-based deployments. They are not used when the site is published as a static site.
- Traditional server deployments use Gunicorn and PostgreSQL support through psycopg2.

# License

This project is [MIT licensed](./LICENSE).
