# Problem
Extract only explicitly consented contacts from a first-party csv export.

# Solution
1. Use this instrument only on owner-provided or client-authorized csv files.
2. The csv must include:
   - an email column such as `email` or `email_address`
   - a consent column such as `consent`, `opt_in`, `marketing_consent`, or `subscribed`
3. Dry-run the workflow with the synthetic sample:
   - `bash instruments/custom/consent_contact_extract/consent_contact_extract.sh instruments/custom/consent_contact_extract/sample_opt_in_contacts.csv /tmp/consented_contacts.csv`
4. Run on a real export:
   - `bash instruments/custom/consent_contact_extract/consent_contact_extract.sh <input.csv> <output.csv>`
5. The output keeps only rows with explicit positive consent and removes duplicates.
6. Do not use this instrument for scraped, purchased, or third-party data.
