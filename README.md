# Microsoft Learn Certification Exporter

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)

Extract and export Microsoft Learn certification data from transcript pages to CSV format using automated web scraping with Playwright. Perfect for team certification tracking, compliance reporting, and certification analytics.

## ✨ Features

- 🎯 **Automated Extraction** - Scrapes certification data from Microsoft Learn transcript URLs
- 📊 **CSV Export** - Clean, structured output with all certification details
- 👥 **Batch Processing** - Process multiple user transcripts in a single run
- 🔍 **Smart Detection** - Automatically identifies user names and certification tables
- 🛡️ **Respectful Scraping** - Built-in delays and error handling for responsible web scraping
- 📈 **Complete Data** - Captures certification titles, numbers, earned dates, and expiration dates
- 🎨 **Browser Automation** - Uses Playwright for reliable, headless browser automation

## 📋 Table of Contents

- [Quick Start](#quick-start)
- [Prerequisites](#prerequisites)
- [Installation](#installation)
- [Configuration](#configuration)
- [Usage](#usage)
- [Output Format](#output-format)
- [Troubleshooting](#troubleshooting)
- [Repository Structure](#repository-structure)
- [Contributing](#contributing)
- [License](#license)

## 🚀 Quick Start

```bash
# 1. Clone the repository
git clone https://github.com/yourusername/certification-exporter.git
cd certification-exporter

# 2. Install dependencies
pip install playwright pandas

# 3. Install browser
playwright install

# 4. Configure URLs (edit get_certifications_playwright.py)
# Add your Microsoft Learn transcript URLs to the urls list

# 5. Run the exporter
python scripts/get_certifications_playwright.py

# 6. Check results
# Output saved to certifications-output/active-certifications.csv
```

## 📦 Prerequisites

- **Python 3.8+** - Required for async/await support and modern features
- **pip** - Python package installer
- **Internet Connection** - Required to access Microsoft Learn
- **Valid Transcript URLs** - Microsoft Learn certification transcript URLs

## ⚙️ Installation

### 1. Clone Repository

```bash
git clone https://github.com/yourusername/certification-exporter.git
cd certification-exporter
```

### 2. Install Python Dependencies

```bash
pip install playwright pandas
```

### 3. Install Playwright Browsers

```bash
playwright install
```

This installs Chromium, Firefox, and WebKit browsers for reliable automation.

### 4. Verify Installation

```bash
python -c "import playwright, pandas; print('✅ Dependencies installed successfully')"
```

## 🔧 Configuration

### Transcript URLs

Edit the `urls` list in `get_certifications_playwright.py`:

```python
# List of transcript URLs
urls = [
    'https://learn.microsoft.com/en-us/users/username/transcript/xxxxx',
    'https://learn.microsoft.com/en-gb/users/another-user/transcript/yyyyy',
    # Add more URLs here as needed
]
```

**Finding Transcript URLs:**
1. Navigate to your Microsoft Learn profile
2. Go to "Achievements" → "View transcript"
3. Copy the URL from your browser's address bar
4. Add to the `urls` list

### Browser Configuration

The script runs in non-headless mode by default for transparency:

```python
browser = await p.chromium.launch(headless=False)  # Set to True for headless
```

**Configuration Options:**
- `headless=False` - Shows browser window during execution (default)
- `headless=True` - Runs silently in background
- `wait_for_timeout(5000)` - 5-second delay between pages (respectful scraping)

## 🎯 Usage

### Basic Usage

```bash
python get_certifications_playwright.py
```

### Advanced Usage

#### Custom Output File

Modify the output filename in the script:

```python
df.to_csv('your-custom-filename.csv', index=False)
```

#### Headless Mode

For server environments, enable headless mode:

```python
browser = await p.chromium.launch(headless=True)
```

#### Custom Wait Times

Adjust delays between page loads:

```python
await page.wait_for_timeout(3000)  # 3 seconds instead of 5
```

### Processing Multiple Users

The script processes each URL sequentially:

1. **Page Load** - Navigates to transcript URL
2. **User Detection** - Extracts user name from page title/header
3. **Table Location** - Finds the "Active certifications" table
4. **Data Extraction** - Parses certification rows
5. **CSV Export** - Appends all data to output file

**Expected Output:**
```
Extracting certifications for: John Doe
Extracting certifications for: Jane Smith
Exported all active certifications to certifications-output/active-certifications.csv
```

## 📊 Output Format

### CSV Structure

The script generates `certifications-output/active-certifications.csv` with the following columns:

| Column | Description | Example |
|--------|-------------|---------|
| **Name** | User's display name | John Doe |
| **Certification title** | Full certification name | Microsoft Certified: Azure Solutions Architect Expert |
| **Certification number** | Unique certification ID | ABC-123456 |
| **Earned on** | Date certification was earned | 2024-01-15 |
| **Expires on** | Date certification expires | 2027-01-15 |

### Sample Output

```csv
Name,Certification title,Certification number,Earned on,Expires on
John Doe,Microsoft Certified: Azure Solutions Architect Expert,ABC-123456,2024-01-15,2027-01-15
John Doe,Microsoft Certified: Azure Administrator Associate,DEF-789012,2023-06-20,2026-06-20
Jane Smith,Microsoft Certified: Azure AI Engineer Associate,GHI-345678,2024-03-10,2027-03-10
```

### Data Processing

- **Only Active Certifications** - Expired certifications are not included
- **Automatic Deduplication** - No duplicate entries
- **UTF-8 Encoding** - Supports international characters
- **Clean Formatting** - All whitespace trimmed, consistent formatting

## 🔍 Troubleshooting

### Common Issues

#### "Could not find the Active certifications table"

**Cause:** Transcript page structure may have changed or URL is invalid
**Solution:**
- Verify the URL is correct and accessible
- Check if the transcript is public
- Microsoft may have updated their page layout (in which raise an issue so I can investigate!)

### Debug Mode

Enable verbose output by modifying the script:

```python
print(f"Processing URL: {url}")
print(f"Found {len(tables)} tables on page")
print(f"User name detected: {user_name}")
```

### Performance Tips

- **Batch Size** - Process 5-10 URLs at a time to avoid rate limiting
- **Timing** - Keep the 5-second delay to be respectful to Microsoft's servers
- **Network** - Use a stable internet connection for reliable scraping

## 🏗️ Repository Structure

```
certification-exporter/
├── get_certifications_playwright.py     # Main extraction script
├── get_certifications_playwright-test.py # Test file with sample URLs
├── scripts/                             # Test scripts folder
├── certifications-output/               # Output directory
│   └── active-certifications.csv        # Generated output (not committed)
├── README.md                            # This documentation
└── .gitignore                          # Git ignore rules
```

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Make your changes
4. Test thoroughly with real transcript URLs
5. Update documentation if needed
6. Commit your changes (`git commit -m 'Add amazing feature'`)
7. Push to the branch (`git push origin feature/amazing-feature`)
8. Open a Pull Request

### Development Guidelines

- **Test with Real Data** - Always test with actual Microsoft Learn URLs
- **Respect Rate Limits** - Include appropriate delays in automation
- **Error Handling** - Gracefully handle network issues and page changes
- **Documentation** - Update README for any new features
- **Security** - Never commit real transcript URLs or personal data

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## ⚠️ Important Notes

- **Respectful Usage** - This tool is for personal and organizational use only
- **Microsoft Terms** - Ensure compliance with Microsoft's Terms of Service
- **Rate Limiting** - Built-in delays prevent overwhelming Microsoft's servers
- **Data Privacy** - Only extracts publicly available certification information
- **No Authentication** - Works with public transcript URLs only

## 🙏 Acknowledgments

Built with:
- **[Playwright](https://playwright.dev/)** - Modern web automation framework
- **[Pandas](https://pandas.pydata.org/)** - Data manipulation and CSV export
- **Microsoft Learn** - For providing certification transcripts

---

**Questions or Issues?** Open an issue or check the troubleshooting section above.