# DATA ENTRY STANDARDS

## REASONS FOR DATA ENTRY STANDARDS

- Reduce duplicate records
- Promote uniform data entry
- Produce accurate reports and other output
- Provide for standardization for edge cases

## STANDARDS PER RELEVANT MODEL
**NOTE:** unless specified otherwise, items are sorted alphabetically in the admin

### Contact

- Individual persons.
- Departments used for background checks, e.g. HR.
- Not to be used for contact information for organizations as a whole (this can be found via their website).

### Address

- Search to make sure the address has not been entered previously.
- Enter according to official mailing / location information as provided by the entity or its website.
- For US Regions, e.g. States, it is recommended to stick with USPS postal abbreviations.
- If an address is shared (e.g. shared office building), make sure to provide detailed address information such as Suite #, etc.
- Enter additional information, such as Suite #, etc. on address_line_2 and not in the address_line_1.
- For locations such as university buildings, do not include the building name. This is helpful only for physically visiting a location but not for career record keeping.
- Connect addresses to **ONE** organization **_unless_** the address including details such as suite # (or lack thereof) is **_shared_** by multiple organizations.

### Organization

- Search to make sure the organization has not been used previously.
- For businesses that have branch locations, enter just the top level organization and differentiate branches via the related addresses.
- For educational institutions that have multiple locations:
  - If the location has unique location names and/or website addresses, enter it as a separate organization, e.g. State University City1, SU City2.
  - If the location maintains the general name of the institution, only enter the general name of the institution, e.g. Community College.

### Education

**NOTE:** sorted newest to oldest in admin

- It is recommended to only enter senior high school and higher institutions.
- However, lower level educational institutions can be entered if a complete educational history is desired.
- If the lower level educational institution does not have an official graduation ceremony and does not grant an official degree as a result, enter "Not Applicable" for the degree which is a required field.

### Job

**NOTE:** sorted newest to oldest in admin

#### Position

- Create a separate record for each distinct position held.
  - When a position changes substantially, e.g., promotion or transfer to a different role, create a separate record.
- Enter the official position title in **Position** as provided by the employer.
- Use **Position supplement** when the official position title is unclear and needs additional clarification.

#### Employer, Client, and Work Site

- Reuse existing **Employer Address**, **Client Address**, and **Site Address** records whenever possible. Each is based on an Organization Address record linking an Organization to an Address. Create the Organization, Address, and corresponding Organization Address record as needed.
- **Employer Address** identifies the organization employing you. The **Employer** field is populated automatically based on the selected address.
- **Client Address** identifies the organization receiving services when working on behalf of another organization. The **Client** field is populated automatically based on the selected address.
- **Site Address (if different than employer or client)** identifies the actual work location when different from the employer or client address.
- Enter employer and client division and department information when applicable.
- Only select **Okay to show client?** or **Okay to show site?** when disclosure is permitted and no confidentiality agreement prohibits it.

#### Employment Dates

- Enter employment start and end dates based on available records.
- When only the month and year are known, use available information, such as a final paystub, and the circumstances of the position to make an educated estimate of the exact date.
- For current positions, check **I currently work here**. This disables the **End date** field.
- For previous positions, leave **I currently work here** unchecked and enter the **End date**.

#### Summary and Highlights

- Use **Summary** for a brief overview of the position and its general responsibilities.
- Enter individual duties and accomplishments in the associated **Highlights** records.
  - Use **Is duty?** to distinguish routine job responsibilities from accomplishments.
  - Keep highlights specific and avoid unnecessary duplication between the summary and individual highlights.

#### Additional Employment Details

- Use the existing **Employment type** and **Location type** lookup values when applicable.
- Enter **Salary from**, **Salary to**, and **Salary per** when reliable information is available.
- Enter **Reason for leaving** when applicable.
- Check **Okay to contact?** when the employer may be contacted.
- Use **Notes** for additional information that doesn't belong in the other fields.
