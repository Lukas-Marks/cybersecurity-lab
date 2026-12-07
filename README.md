# Cybersecurity Lab

A collection of Python projects for defensive cybersecurity, focused on log analysis, detection rules, and security monitoring.

The goal is to turn raw events into alerts that are easy to investigate. Each project explains what it detects, how to reproduce the results, and where the detection can fail.

## Project roadmap

- **Login log analyzer:** Flag repeated failed logins within a time window without alerting on an isolated typo.
- **File integrity monitor:** Compare file hashes against a baseline to identify unexpected changes.
- **Alert triage report:** Summarize related events and include the log entries that explain why each alert fired.

## Data and scope

Projects use synthetic logs or public datasets. Do not publish real credentials, internal logs, or personally identifiable information.

## Status

Projects will be added one at a time, with setup instructions, sample outputs, and tests where applicable.
