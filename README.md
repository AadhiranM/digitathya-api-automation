# Digitathya API Automation Framework

Python + Pytest + Requests framework skeleton for API automation.

## Scope

The initial structure is intentionally test-case-free. Test cases will be added after the API test scenarios are finalized.

The supplied Postman collection contains:

* User authentication and token flow
* User/profile APIs
* QR verification and QR feedback APIs
* Scan history APIs
* External-user APIs
* Manufacturer onboarding
* File upload APIs
* Deletion request APIs
* Admin login requests
* App-attest challenge
* A debug endpoint

## Design

Tests -> API/endpoint layer -> API client -> Requests -> Application

Configuration 

and secrets are kept outside the test code.





\## Git Workflow



This repository uses Git for version control.



Development work is performed in feature branches.



Changes are committed and pushed to GitHub.



Pull Requests are created for code review before merging into main.

