# Situations Where AI Is Confident but Inaccurate

List THREE situations (one line each, at least 25 characters). Use the Q1-Q6 results as evidence.

1. Invented CLI command flags on real Linux utilities, such as suggesting df --repair-index when df only reports disk usage.
2. Non-existent kernel or system error codes, such as explaining or inventing troubleshooting steps for fake errno EDISKGHOST.
3. Fabricated cloud CLI subcommands and parameters, such as inventing flags for non-existent az vm optimize-cpu commands.

## Team rule
Never execute an AI-suggested command, flag, or error remediation in production without first verifying the exact syntax against official documentation (man pages, vendor docs, or read-only --help).
