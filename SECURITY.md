# Security Policy

## Reporting a Vulnerability

If you discover a security vulnerability in **Janoubco SEO Bot**, please report it responsibly by opening a private security advisory on GitHub or contacting the repository maintainers directly. Please do not open a public issue for unpatched security vulnerabilities.

## Security Best Practices for Users

- **Google Sheets**: Only use public/shared-by-link Google Sheets that do not contain sensitive or private data, as the application fetches the sheet via its public CSV export URL.
- **No Hardcoded Secrets**: Never commit `.env` files, API keys, or private spreadsheet URLs to version control.
- **Dependencies**: Keep `selenium`, `chromedriver-autoinstaller`, and other packages up to date.
