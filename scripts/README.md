# Analysis pipeline — planned

To be implemented in the approved EC2 environment after verifying the actual Jobs_2026 schemas.

Proposed units:
1. Inspect files/tables and record lineage.
2. Verify industry and employer join keys.
3. Validate NAICS 5132 employers (do not rely on substring names).
4. Filter Product & Data Analytics roles with documented criteria.
5. Normalize salary, years of experience, location, remote status, and skills.
6. Export audit reports and public-safe aggregate tables.
7. Compute baseline, skill-gap and final evaluation outputs.

The website should reference reviewed results rather than executing the full Spark pipeline in GitHub Actions.
