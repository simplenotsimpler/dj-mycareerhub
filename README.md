# Django MyCareerHub

Django-based full-stack web application that provides a single source of truth for my career data. It is a minimally viable product (MVP).

## Portfolio Site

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
- Simplifies development with a single repository, Django's built-in development server, and a minimally interactive front-end.
- Leverages Python's stable, developer-friendly ecosystem.
- Prioritizes long-term maintainability through intentional simplicity.
  - Reduces reliance on rapidly changing JavaScript frameworks.
  - Limits unnecessary complexity and tight coupling associated with React Server Components and Next.js.

## Technology

- **Python:** 3.12
- **Django:** 5.2
- **Operating System:** Ubuntu 24.04 LTS (WSL)
- **Databases:** SQLite

<!-- TODO: Add Getting Started instructions for environment setup, dependencies, migrations, sample data, and running the development server. -->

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

# License

This project is [MIT licensed](./LICENSE).
