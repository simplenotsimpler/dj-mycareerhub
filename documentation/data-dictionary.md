# Data Dictionary

> **Note:** The `reports` app contains only proxy models for reporting and admin views. It does not define additional database tables, so it is not included in this data dictionary.

## App: core

### Model: ContactRelationship

| Field | Type | Null | Blank | Default | Related Model |
|-------|------|------|-------|---------|---------------|
| contact | ForeignKey | True | False | None | core.Contact |
| id | UUIDField(32) | False | False | uuid4 |  |
| name | CharField(50) | False | False | NOT_PROVIDED |  |
| order | PositiveIntegerField | False | False | NOT_PROVIDED |  |

### Model: EmploymentType

| Field | Type | Null | Blank | Default | Related Model |
|-------|------|------|-------|---------|---------------|
| job_emptype | ForeignKey | True | False | None | core.Job |
| id | UUIDField(32) | False | False | uuid4 |  |
| name | CharField(50) | False | False | NOT_PROVIDED |  |
| order | PositiveIntegerField | False | False | NOT_PROVIDED |  |

### Model: SalaryType

| Field | Type | Null | Blank | Default | Related Model |
|-------|------|------|-------|---------|---------------|
| job | ForeignKey | True | False | None | core.Job |
| id | UUIDField(32) | False | False | uuid4 |  |
| name | CharField(50) | False | False | NOT_PROVIDED |  |
| order | PositiveIntegerField | False | False | NOT_PROVIDED |  |

### Model: LocationType

| Field | Type | Null | Blank | Default | Related Model |
|-------|------|------|-------|---------|---------------|
| job | ForeignKey | True | False | None | core.Job |
| id | UUIDField(32) | False | False | uuid4 |  |
| name | CharField(50) | False | False | NOT_PROVIDED |  |
| order | PositiveIntegerField | False | False | NOT_PROVIDED |  |

### Model: Address

| Field | Type | Null | Blank | Default | Related Model |
|-------|------|------|-------|---------|---------------|
| org_addresses | ManyToManyField | True | False | None | core.Organization |
| orgaddress | ForeignKey | True | False | None | core.OrgAddress |
| basics | ForeignKey | True | False | None | core.Basics |
| id | UUIDField(32) | False | False | uuid4 |  |
| short_note | CharField(50) | False | True |  |  |
| address_line_1 | CharField(50) | False | True |  |  |
| address_line_2 | CharField(50) | False | True |  |  |
| address_line_3 | CharField(50) | False | True |  |  |
| city | CharField(50) | False | True |  |  |
| region | CharField(50) | False | False | NOT_PROVIDED |  |
| country_code | CharField(50) | False | True | US |  |
| postal_code | CharField(50) | False | True |  |  |

### Model: Highlight

| Field | Type | Null | Blank | Default | Related Model |
|-------|------|------|-------|---------|---------------|
| resume | ManyToManyField | True | False | None | resumes.Resume |
| id | UUIDField(32) | False | False | uuid4 |  |
| highlight_text | TextField(275) | False | True |  |  |
| job | ForeignKey | True | True | NOT_PROVIDED | core.Job |
| is_duty | BooleanField | False | False | False |  |
| notes | TextField | False | True |  |  |

### Model: Organization

| Field | Type | Null | Blank | Default | Related Model |
|-------|------|------|-------|---------|---------------|
| org_addresses | ForeignKey | True | False | None | core.OrgAddress |
| id | UUIDField(32) | False | False | uuid4 |  |
| name | CharField(100) | False | False | NOT_PROVIDED |  |
| short_name | CharField(50) | False | True |  |  |
| website | CharField(255) | False | True |  |  |
| notes | TextField | False | True |  |  |
| addresses | ManyToManyField | False | True | NOT_PROVIDED | core.Address |

### Model: OrgAddress

| Field | Type | Null | Blank | Default | Related Model |
|-------|------|------|-------|---------|---------------|
| contact | ForeignKey | True | False | None | core.Contact |
| contact_known_from_address_set | ForeignKey | True | False | None | core.Contact |
| education | ForeignKey | True | False | None | core.Education |
| job_employer_address | ForeignKey | True | False | None | core.Job |
| client_address | ForeignKey | True | False | None | core.Job |
| site_address | ForeignKey | True | False | None | core.Job |
| id | UUIDField(32) | False | False | uuid4 |  |
| org | ForeignKey | False | False | NOT_PROVIDED | core.Organization |
| address | ForeignKey | False | False | NOT_PROVIDED | core.Address |
| is_closed | BooleanField | False | False | False |  |
| notes | TextField(275) | False | True |  |  |

### Model: Contact

| Field | Type | Null | Blank | Default | Related Model |
|-------|------|------|-------|---------|---------------|
| id | UUIDField(32) | False | False | uuid4 |  |
| current_reference | BooleanField | False | False | False |  |
| background_check | BooleanField | False | False | False |  |
| is_retired | BooleanField | False | False | False |  |
| is_deceased | BooleanField | False | False | False |  |
| name | CharField(125) | False | False | NOT_PROVIDED |  |
| position | CharField(125) | False | True |  |  |
| contact_employer_address | ForeignKey | True | True | NOT_PROVIDED | core.OrgAddress |
| phone | CharField(128) | False | True |  |  |
| fax | CharField(128) | False | True |  |  |
| email | CharField(254) | False | True |  |  |
| linkedin | CharField(255) | False | True |  |  |
| website | CharField(255) | False | True |  |  |
| known_since | DateField | True | True | None |  |
| known_from_address | ForeignKey | True | True | NOT_PROVIDED | core.OrgAddress |
| relationship | ForeignKey | True | True | NOT_PROVIDED | core.ContactRelationship |
| relationship_is_former | BooleanField | False | False | False |  |
| notes | TextField(275) | False | True |  |  |

### Model: Education

| Field | Type | Null | Blank | Default | Related Model |
|-------|------|------|-------|---------|---------------|
| resume | ManyToManyField | True | False | None | resumes.Resume |
| id | UUIDField(32) | False | False | uuid4 |  |
| institution_address | ForeignKey | False | False | NOT_PROVIDED | core.OrgAddress |
| degree | CharField(125) | False | False | NOT_PROVIDED |  |
| courses_only | BooleanField | False | False | False |  |
| field_of_study | CharField(125) | False | False | NOT_PROVIDED |  |
| concentration_minor | CharField(125) | False | True |  |  |
| start_date | DateField | False | False | NOT_PROVIDED |  |
| end_date | DateField | True | True | None |  |
| is_current | BooleanField | False | False | False |  |
| score | FloatField | True | True | NOT_PROVIDED |  |
| field_of_study_score | FloatField | True | True | NOT_PROVIDED |  |
| scale | FloatField | True | True | 4.0 |  |
| awards | TextField(275) | False | True |  |  |
| notes | TextField(275) | False | True |  |  |

### Model: Job

| Field | Type | Null | Blank | Default | Related Model |
|-------|------|------|-------|---------|---------------|
| highlights | ForeignKey | True | False | None | core.Highlight |
| id | UUIDField(32) | False | False | uuid4 |  |
| position | CharField(125) | False | False | NOT_PROVIDED |  |
| position_supplement | CharField(125) | False | True |  |  |
| summary | TextField(275) | False | True |  |  |
| employer_address | ForeignKey | False | False | NOT_PROVIDED | core.OrgAddress |
| client_address | ForeignKey | True | True | NOT_PROVIDED | core.OrgAddress |
| site_address | ForeignKey | True | True | NOT_PROVIDED | core.OrgAddress |
| okay_show_client | BooleanField | False | False | False |  |
| okay_show_site | BooleanField | False | False | False |  |
| employer_division | CharField(150) | False | True |  |  |
| employer_department | CharField(150) | False | True |  |  |
| client_division | CharField(150) | False | True |  |  |
| client_department | CharField(150) | False | True |  |  |
| employment_type | ForeignKey | True | True | NOT_PROVIDED | core.EmploymentType |
| start_date | DateField | False | False | NOT_PROVIDED |  |
| end_date | DateField | True | True | None |  |
| is_current | BooleanField | False | False | False |  |
| salary_from_currency | CharField(3) | True | False | USD |  |
| salary_from | DecimalField | True | True | NOT_PROVIDED |  |
| salary_to_currency | CharField(3) | True | False | USD |  |
| salary_to | DecimalField | True | True | NOT_PROVIDED |  |
| salary_per | ForeignKey | True | True | NOT_PROVIDED | core.SalaryType |
| location_type | ForeignKey | True | True | NOT_PROVIDED | core.LocationType |
| reason_for_leaving | CharField(125) | False | True |  |  |
| okay_to_contact | BooleanField | False | False | False |  |
| notes | TextField(275) | False | True |  |  |

### Model: Basics

> Note: Singleton model (application-enforced, max 1 row)

| Field | Type | Null | Blank | Default | Related Model |
|-------|------|------|-------|---------|---------------|
| basics_emails | ForeignKey | True | False | None | core.BasicsEmail |
| basics_socials | ForeignKey | True | False | None | core.BasicsSocialProfile |
| portfolio | OneToOneField | True | False | None | portfolio.Portfolio |
| resumes | ForeignKey | True | False | None | resumes.Resume |
| id | UUIDField(32) | False | False | uuid4 |  |
| name | CharField(125) | False | True |  |  |
| public_display_name | CharField(125) | False | True |  |  |
| website | CharField(255) | False | True |  |  |
| address | ForeignKey | True | True | NOT_PROVIDED | core.Address |
| phone | CharField(128) | False | True |  |  |

### Model: Skill

| Field | Type | Null | Blank | Default | Related Model |
|-------|------|------|-------|---------|---------------|
| keywords | ForeignKey | True | False | None | core.Keyword |
| id | UUIDField(32) | False | False | uuid4 |  |
| name | CharField(125) | False | False | NOT_PROVIDED |  |

### Model: Keyword

| Field | Type | Null | Blank | Default | Related Model |
|-------|------|------|-------|---------|---------------|
| portfolio | ManyToManyField | True | False | None | portfolio.Portfolio |
| resume | ManyToManyField | True | False | None | resumes.Resume |
| id | UUIDField(32) | False | False | uuid4 |  |
| name | CharField(50) | False | False | NOT_PROVIDED |  |
| skill | ForeignKey | False | False | NOT_PROVIDED | core.Skill |

### Model: BasicsEmail

| Field | Type | Null | Blank | Default | Related Model |
|-------|------|------|-------|---------|---------------|
| portfolio | ForeignKey | True | False | None | portfolio.Portfolio |
| resume | ForeignKey | True | False | None | resumes.Resume |
| id | UUIDField(32) | False | False | uuid4 |  |
| basics | ForeignKey | True | True | NOT_PROVIDED | core.Basics |
| email | CharField(254) | False | True |  |  |
| notes | TextField(275) | False | True |  |  |

### Model: BasicsSocialProfile

| Field | Type | Null | Blank | Default | Related Model |
|-------|------|------|-------|---------|---------------|
| portfolio | ManyToManyField | True | False | None | portfolio.Portfolio |
| resume | ManyToManyField | True | False | None | resumes.Resume |
| id | UUIDField(32) | False | False | uuid4 |  |
| basics | ForeignKey | True | True | NOT_PROVIDED | core.Basics |
| network | CharField(50) | False | True |  |  |
| username | CharField(50) | False | True |  |  |
| url | CharField(255) | False | False | NOT_PROVIDED |  |

## App: portfolio

### Model: TwitterCardType

| Field | Type | Null | Blank | Default | Related Model |
|-------|------|------|-------|---------|---------------|
| seoconfig | ForeignKey | True | False | None | portfolio.SEOConfig |
| id | UUIDField(32) | False | False | uuid4 |  |
| name | CharField(25) | False | False | NOT_PROVIDED |  |
| order | PositiveIntegerField | False | False | NOT_PROVIDED |  |

### Model: SEOConfig

> Note: Singleton model (application-enforced, max 1 row)

| Field | Type | Null | Blank | Default | Related Model |
|-------|------|------|-------|---------|---------------|
| portfolio | OneToOneField | True | False | None | portfolio.Portfolio |
| id | UUIDField(32) | False | False | uuid4 |  |
| title | CharField(50) | False | False | NOT_PROVIDED |  |
| description | TextField | False | True |  |  |
| logo | FileField(100) | False | True | NOT_PROVIDED |  |
| favicon | FileField(100) | False | True | NOT_PROVIDED |  |
| og_type | CharField(120) | False | False | website |  |
| og_imgurl | CharField(200) | False | True |  |  |
| twitter_card_type | ForeignKey | True | True | NOT_PROVIDED | portfolio.TwitterCardType |

### Model: Quote

> Note: Singleton model (application-enforced, max 1 row)

| Field | Type | Null | Blank | Default | Related Model |
|-------|------|------|-------|---------|---------------|
| portfolio | OneToOneField | True | False | None | portfolio.Portfolio |
| id | UUIDField(32) | False | False | uuid4 |  |
| text | TextField | False | False | NOT_PROVIDED |  |
| author | CharField(125) | False | False | NOT_PROVIDED |  |
| cite_href | CharField(255) | False | True |  |  |
| cite_name | CharField(125) | False | True |  |  |
| quote_image | FileField(100) | True | True | NOT_PROVIDED |  |
| quote_image_alt_text | CharField(20) | False | True |  |  |

### Model: Navigation

> Note: Singleton model (application-enforced, max 1 row)

| Field | Type | Null | Blank | Default | Related Model |
|-------|------|------|-------|---------|---------------|
| nav_items | ForeignKey | True | False | None | portfolio.NavItem |
| portfolio | OneToOneField | True | False | None | portfolio.Portfolio |
| id | UUIDField(32) | False | False | uuid4 |  |
| title | CharField(50) | False | False | Main Navigation |  |

### Model: NavItem

| Field | Type | Null | Blank | Default | Related Model |
|-------|------|------|-------|---------|---------------|
| about_hero | ForeignKey | True | False | None | portfolio.AboutHero |
| id | UUIDField(32) | False | False | uuid4 |  |
| navigation | ForeignKey | True | True | NOT_PROVIDED | portfolio.Navigation |
| title | CharField(15) | False | False | NOT_PROVIDED |  |
| slug | SlugField(10) | False | False | NOT_PROVIDED |  |
| order | PositiveIntegerField | False | False | NOT_PROVIDED |  |

### Model: AboutHero

> Note: Singleton model (application-enforced, max 1 row)

| Field | Type | Null | Blank | Default | Related Model |
|-------|------|------|-------|---------|---------------|
| portfolio | OneToOneField | True | False | None | portfolio.Portfolio |
| id | UUIDField(32) | False | False | uuid4 |  |
| headline | CharField(50) | False | False | NOT_PROVIDED |  |
| short_description | TextField(250) | False | True |  |  |
| cta_text | CharField(25) | False | True |  |  |
| cta_nav_item | ForeignKey | True | True | NOT_PROVIDED | portfolio.NavItem |
| hero_visual | FileField(100) | True | True | NOT_PROVIDED |  |
| hero_visual_alt_text | CharField(20) | False | True |  |  |

### Model: Portfolio

> Note: Singleton model (application-enforced, max 1 row)

| Field | Type | Null | Blank | Default | Related Model |
|-------|------|------|-------|---------|---------------|
| id | UUIDField(32) | False | False | uuid4 |  |
| is_active | BooleanField | False | False | False |  |
| navigation | OneToOneField | True | True | NOT_PROVIDED | portfolio.Navigation |
| seo_config | OneToOneField | True | False | NOT_PROVIDED | portfolio.SEOConfig |
| basics | OneToOneField | True | False | NOT_PROVIDED | core.Basics |
| show_email | BooleanField | False | False | False |  |
| email | ForeignKey | True | False | NOT_PROVIDED | core.BasicsEmail |
| about_hero | OneToOneField | True | False | NOT_PROVIDED | portfolio.AboutHero |
| quote | OneToOneField | True | False | NOT_PROVIDED | portfolio.Quote |
| contact_cta | TextField | False | True |  |  |
| notes | TextField(750) | False | True |  |  |
| social_profiles | ManyToManyField | False | True | NOT_PROVIDED | core.BasicsSocialProfile |
| keywords | ManyToManyField | False | True | NOT_PROVIDED | core.Keyword |

## App: resumes

### Model: JobHighlight

| Field | Type | Null | Blank | Default | Related Model |
|-------|------|------|-------|---------|---------------|
| resume | ManyToManyField | True | False | None | resumes.Resume |
| id | UUIDField(32) | False | False | uuid4 |  |
| highlight_text | TextField(275) | False | True |  |  |
| job | ForeignKey | True | True | NOT_PROVIDED | core.Job |
| is_duty | BooleanField | False | False | False |  |
| notes | TextField | False | True |  |  |

### Model: Resume

| Field | Type | Null | Blank | Default | Related Model |
|-------|------|------|-------|---------|---------------|
| id | UUIDField(32) | False | False | uuid4 |  |
| name | CharField(125) | False | False | NOT_PROVIDED |  |
| target_position | CharField(125) | False | False | NOT_PROVIDED |  |
| show_target_position | BooleanField | False | False | False |  |
| professional_profile | TextField(750) | False | True |  |  |
| is_public | BooleanField | False | False | False |  |
| basics | ForeignKey | True | False | NOT_PROVIDED | core.Basics |
| email | ForeignKey | True | True | NOT_PROVIDED | core.BasicsEmail |
| created_at | DateTimeField | False | True | NOT_PROVIDED |  |
| updated_at | DateTimeField | False | True | NOT_PROVIDED |  |
| social_profiles | ManyToManyField | False | True | NOT_PROVIDED | core.BasicsSocialProfile |
| keywords | ManyToManyField | False | True | NOT_PROVIDED | core.Keyword |
| job_highlights | ManyToManyField | False | True | NOT_PROVIDED | resumes.JobHighlight |
| educations | ManyToManyField | False | True | NOT_PROVIDED | core.Education |
