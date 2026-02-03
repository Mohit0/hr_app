# HR Excel/CSV Operations Tool

A comprehensive web-based tool designed specifically for HR departments to efficiently manage and process employee data, applicant records, and HR spreadsheets.

## Tech Stack
- **Backend:** Python Flask
- **Frontend:** HTML, CSS, JavaScript
- **Data Processing:** Pandas

## Features

### 🧹 Data Cleaning Operations
1. **Remove Duplicate Rows** - Eliminate duplicate entries from employee records
2. **Remove Empty Rows** - Clean up rows where all cells are empty
3. **Trim Extra Spaces** - Remove leading and trailing spaces from all cells

### 👥 HR Operations
4. **Distribute Rows to Team Members** - Add an 'Assigned to' column and distribute candidates/tasks equally among HR team members
5. **Split by Department/Status** - Split data into multiple files based on column values (e.g., by department, location, hiring status)
6. **Filter Employee Data** - Filter rows based on specific criteria (department, status, location, etc.)

### 🔧 Data Manipulation
7. **Sort Data** - Sort all rows by any column (name, date, department, salary, etc.)
8. **Merge Columns** - Combine multiple columns into one (e.g., First Name + Last Name = Full Name)
9. **Add New Column** - Add new columns with default values (e.g., Status, Notes, Year)

### ✏️ Text Formatting
10. **Capitalize/Format Text** - Format text in selected columns (UPPERCASE, lowercase, Title Case)
11. **Find and Replace** - Find and replace text in specific columns or entire file

### 📊 Statistics & Analysis
12. **View Data Statistics** - Get comprehensive statistics:
    - Total rows and columns
    - Missing values per column
    - Duplicate row count
    - Memory usage
    - Top values distribution per column

## Installation

1. **Install dependencies:**
```bash
pip install -r requirements.txt
```

2. **Run the application:**
```bash
python app.py
```

3. **Open your browser:**
Navigate to `http://localhost:5000`

## Usage

1. **Upload File:** Click "Choose Excel or CSV File" and select your file (.xlsx, .xls, or .csv)
2. **View File Info:** See row count, column count, and column names
3. **Select Operation:** Choose from various HR-specific operations organized by category
4. **Process Data:** Click the operation button to process your data
5. **Download Result:** Processed file automatically downloads

## Use Cases for HR Department

- **Recruitment:** Distribute job applications among recruiters
- **Onboarding:** Organize new hire data by department or location
- **Data Management:** Clean and standardize employee records
- **Reporting:** Filter and sort data for HR reports
- **Name Formatting:** Standardize employee name formatting across systems
- **Department Analysis:** Split employee data by department for analysis
- **Data Quality:** Identify missing values and duplicates in HR databases

## File Support
- Excel files (.xlsx, .xls)
- CSV files (.csv)
- Maximum file size: 16MB

## Output Files
All operations create new files with descriptive prefixes:
- `no_duplicates_` - Files with duplicates removed
- `distributed_` - Files with assigned team members
- `filtered_` - Filtered data
- `sorted_` - Sorted data
- `merged_` - Files with merged columns
- `trimmed_` - Files with trimmed spaces
- `formatted_` - Files with formatted text
- `cleaned_` - Files with empty rows removed
- `added_column_` - Files with new columns added
- `replaced_` - Files with find/replace applied
- `split_[value]_` - Individual files from split operation

## Security Note
This tool is designed for local/internal use. For production deployment, consider adding:
- User authentication
- File encryption
- Input validation
- Rate limiting
- Secure file storage

## Requirements
- Python 3.7+
- Flask 2.3.0+
- Pandas 2.0.0+
- openpyxl 3.1.2+

## License
Internal HR Department Tool

---
*Developed for HR Department - Employee Data Management* 
