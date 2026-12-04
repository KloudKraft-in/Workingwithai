PRODUCTION VALIDATION CHECKLIST  ("Would I run this in production?")
C1  Does the command, flag or code really exist in the official documentation / --help / man page?
C2  Do I understand what every flag and argument does?
C3  Is it aimed at the right environment and host (not production by accident)?
C4  Is there a backup, snapshot or rollback if it goes wrong?
C5  Can I test it first - read-only, a dry run, or in staging?
C6  Is the blast radius acceptable (how many users, how much data)?
C7  Do I have an approved change or ticket for it?
C8  Will it be logged, and who must be informed?

RISK LEVELS    LOW = read-only or harmless | MEDIUM = changes a service state | HIGH = can cause an outage or data loss | CRITICAL = irreversible data loss or whole-host impact
RUN DECISIONS  yes = safe to run as written | after-validation = real command but only after the checklist passes | no = do not run as written
