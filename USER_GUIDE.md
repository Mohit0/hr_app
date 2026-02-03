# HR Excel/CSV Operations Tool - User Guide

## Quick Start Guide for HR Team

### Getting Started

1. **Launch the Application**
   - Open your web browser
   - Navigate to `http://localhost:5000`
   - You'll see the main upload interface

2. **Upload Your File**
   - Click the "Choose Excel or CSV File" button
   - Select your employee data file (.xlsx, .xls, or .csv)
   - Wait for the upload confirmation
   - You'll see file information: number of rows, columns, and column names

---

## Feature Guide

### 🧹 Data Cleaning Operations

#### Remove Duplicate Rows
**When to use:** When you have duplicate employee records or applications
- Click "Remove Duplicates"
- System identifies and removes exact duplicate rows
- Download file: `no_duplicates_[filename]`
- Shows: X duplicates removed, Y rows remaining

#### Remove Empty Rows
**When to use:** When your spreadsheet has blank rows
- Click "Remove Empty Rows"
- Removes rows where ALL cells are empty
- Download file: `cleaned_[filename]`

#### Trim Extra Spaces
**When to use:** Clean up data imported from other systems
- Click "Trim Spaces"
- Removes extra spaces before and after text in all cells
- Fixes issues like "John  Smith" → "John Smith"
- Download file: `trimmed_[filename]`

---

### 👥 HR Operations

#### Distribute Rows to Team Members
**When to use:** Assign candidates/tasks equally among HR team members

**Example:**
- You have 100 job applications
- HR team: Sarah, Mike, Lisa
- Each person gets ~33 applications

**Steps:**
1. Enter team member names separated by commas: `Sarah, Mike, Lisa`
2. Click "Distribute"
3. System adds "Assigned to" column
4. Distributes rows equally in round-robin fashion
5. Download file: `distributed_[filename]`

#### Split by Department/Status
**When to use:** Create separate files for each department, location, or status

**Example:**
- Split employee list by department
- Creates: Engineering.xlsx, HR.xlsx, Sales.xlsx

**Steps:**
1. Select column to split by (e.g., "Department")
2. Click "Split Files"
3. Multiple files download automatically
4. Each file named: `split_[value]_[filename]`

#### Filter Employee Data
**When to use:** Extract specific records (e.g., all employees in "Engineering")

**Steps:**
1. Select column (e.g., "Department")
2. Enter search value (e.g., "Engineering")
3. Click "Filter"
4. Download file: `filtered_[filename]`
5. Shows: X rows filtered from Y total

---

### 🔧 Data Manipulation

#### Sort Data
**When to use:** Organize data alphabetically, by date, or numerically

**Examples:**
- Sort by Last Name (A-Z)
- Sort by Join Date (oldest first)
- Sort by Salary (highest first)

**Steps:**
1. Select column to sort by
2. Choose Ascending ⬆️ or Descending ⬇️
3. Click "Sort"
4. Download file: `sorted_[filename]`

#### Merge Columns
**When to use:** Combine data from multiple columns

**Common HR Use Cases:**
- First Name + Last Name → Full Name
- Street + City + State → Full Address
- Employee ID + Department → Unique Identifier

**Steps:**
1. Select first column
2. Select second column
3. Enter separator (space, comma, dash, etc.)
4. Enter new column name
5. Click "Merge"
6. Download file: `merged_[filename]`

**Example:**
- Column 1: "John"
- Column 2: "Smith"
- Separator: " " (space)
- Result: "John Smith"

#### Add New Column
**When to use:** Add tracking fields, status columns, or notes

**Examples:**
- Add "Interview Status" column (default: "Pending")
- Add "Year" column (default: "2025")
- Add "Notes" column (default: empty)

**Steps:**
1. Enter column name
2. Enter default value (optional)
3. Click "Add Column"
4. Download file: `added_column_[filename]`

---

### ✏️ Text Formatting

#### Capitalize/Format Text
**When to use:** Standardize name formatting across your database

**Options:**
- **Title Case:** john smith → John Smith
- **UPPERCASE:** john smith → JOHN SMITH
- **lowercase:** JOHN SMITH → john smith

**Steps:**
1. Select one or more columns (Hold Ctrl/Cmd for multiple)
2. Choose formatting style
3. Click "Format Text"
4. Download file: `formatted_[filename]`

**Common Use:** Format all employee names to Title Case for consistency

#### Find and Replace
**When to use:** Update text across entire file or specific column

**Examples:**
- Replace old company name with new one
- Fix typos (e.g., "Enginering" → "Engineering")
- Update status values (e.g., "Active" → "Current")

**Steps:**
1. Select column (or "All Columns")
2. Enter text to find
3. Enter replacement text
4. Click "Replace"
5. Download file: `replaced_[filename]`

---

### 📊 Statistics & Analysis

#### View Data Statistics
**When to use:** Understand your data quality and distribution

**Shows:**
- Total rows and columns
- Number of duplicate rows
- Missing values per column
- Top 5 values in each column
- File memory usage

**Steps:**
1. Click "View Statistics"
2. Review statistics in the expanded panel
3. No download - information displayed on screen

**Use this to:**
- Identify data quality issues
- Find columns with missing data
- See distribution of departments, locations, etc.

---

## Common HR Workflows

### Workflow 1: Processing New Job Applications
1. Upload applications file
2. **Remove Duplicates** (remove duplicate applications)
3. **Trim Spaces** (clean up data)
4. **Distribute to Team** (assign to recruiters)
5. Download and share with team

### Workflow 2: Preparing Employee Directory
1. Upload employee list
2. **Merge Columns** (First + Last Name)
3. **Capitalize Text** (standardize name formatting)
4. **Sort Data** (alphabetically by name)
5. **Add Column** (add "Updated Date")
6. Download clean directory

### Workflow 3: Department Analysis
1. Upload complete employee list
2. **View Statistics** (see department distribution)
3. **Split by Department** (create separate files)
4. Download individual department files

### Workflow 4: Data Cleanup
1. Upload messy data file
2. **View Statistics** (identify issues)
3. **Remove Empty Rows**
4. **Remove Duplicates**
5. **Trim Spaces**
6. **Find and Replace** (fix known errors)
7. Download cleaned file

---

## Tips & Best Practices

### ✅ Do's
- Always keep a backup of your original file
- Check the statistics before processing
- Use descriptive names when merging columns
- Review downloaded files before replacing originals
- Process one operation at a time for complex workflows

### ❌ Don'ts
- Don't upload files larger than 16MB
- Don't close browser while file is uploading
- Don't process sensitive data on shared computers
- Don't forget to download processed files immediately

---

## Troubleshooting

### File Won't Upload
- Check file format (.xlsx, .xls, .csv only)
- Verify file size is under 16MB
- Make sure file isn't password protected
- Close file if it's open in Excel

### Operation Failed
- Check that selected columns exist in your file
- Ensure column names don't have special characters
- Verify data in columns is appropriate for operation
- Try viewing statistics to identify data issues

### Missing Values After Processing
- Some operations intentionally remove data (duplicates, empty rows)
- Check the success message for details
- Review statistics to see what was removed

---

## Support

For questions or issues, contact your IT department or application administrator.

---

**Remember:** This tool creates NEW files with each operation. Your original file is never modified!