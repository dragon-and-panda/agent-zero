# Problem
Extract contact email addresses from first-party files for an authorized CRM hygiene or migration workflow.

# Solution
1. Use this instrument only when the dataset owner or client has explicitly authorized the work.
2. Allowed purposes:
   - `crm_hygiene`
   - `customer_migration`
   - `support_followup`
   - `dedupe`
3. Never use this instrument for resale, list brokerage, cold outreach, or unclear-provenance data.
4. Run:
   `bash /a0/instruments/custom/consent_contact_extract/consent_contact_extract.sh --authorization owner_authorized --purpose crm_hygiene --input /root/export.txt --output /root/contacts.csv`
5. Review the CSV output before any downstream import.
