# Multi-File Operations Guide

## 🎯 Your Primary Use Case: Monthly Requirements Consolidation

### Problem Statement
Every month you receive a new requirements file, but you need to carry forward incomplete requirements from the previous month and create a consolidated sheet.

### Solution: Consolidate Monthly Reports Feature

---

## 📋 Step-by-Step: Monthly Consolidation

### Scenario
- **October file:** 150 requirements (120 complete, 30 incomplete)
- **November file:** 80 new requirements
- **Goal:** Create a consolidated file with 30 old incomplete + 80 new = 110 requirements

### Steps

1. **Prepare Your Files**
   - Have both month files ready (Excel or CSV)
   - Ensure both have a status column (e.g., "Status", "Progress", "Completion Status")
   - Common status values: "Complete", "Pending", "In Progress", "Not Started", "Done"

2. **Upload First File**
   - Click "Choose Excel or CSV File"
   - Select your **previous month's file** (October_Requirements.xlsx)
   - Wait for confirmation

3. **Upload Second File**
   - In the yellow "Multi-File Operations" box that appears
   - Click "Upload Second File"
   - Select your **current month's file** (November_Requirements.xlsx)
   - Wait for confirmation

4. **Configure Consolidation**
   - Scroll down to "🔄 Consolidate Monthly Reports" section
   - **Old Month File:** Select October_Requirements.xlsx
   - **New Month File:** Select November_Requirements.xlsx
   - **Status Column:** Select your status column name
   - **Incomplete Status Values:** Enter: `Pending, In Progress, Open, Not Started`
     - These are the statuses you want to carry forward
     - Leave empty to auto-detect (system will exclude: Complete, Done, Finished, Closed)

5. **Consolidate**
   - Click "Consolidate Files"
   - System will:
     - Filter incomplete items from October
     - Add all items from November
     - Combine them into one file
     - Remove any duplicates
     - Download automatically

6. **Result**
   - File name: `consolidated_November_Requirements.xlsx`
   - Contains all incomplete work from October + all November items
   - Ready for the new month's tracking!

---

## 📊 Other Multi-File Operations

### 1. Merge Two Files

**Use When:** You need to combine two lists

#### Vertical Merge (Append/Stack)
**Example:** Combine employee lists from two departments
- **Input:** 
  - Engineering_Team.xlsx (50 employees)
  - Sales_Team.xlsx (30 employees)
- **Output:** Combined list (80 employees)
- **How:**
  1. Upload both files
  2. Select "Merge Two Files"
  3. Choose both files
  4. Select "Stack Vertically (Append)"
  5. Click "Merge Files"

#### Horizontal Merge (VLOOKUP-style)
**Example:** Add salary data to employee list
- **Input:**
  - Employee_List.xlsx (Name, Department, Email)
  - Salary_Data.xlsx (Name, Salary, Grade)
- **Output:** Combined data (Name, Department, Email, Salary, Grade)
- **How:**
  1. Upload both files
  2. Select "Merge Two Files"
  3. Choose both files
  4. Select "Merge Horizontally (VLOOKUP)"
  5. Choose key column: "Name"
  6. Click "Merge Files"

**Key Column:** The common column that exists in both files (like "Employee ID", "Name", "Email")

---

### 2. Compare Two Files

**Use When:** You want to find differences between two lists

#### Example: Compare Last Month vs This Month Employees
- **Input:**
  - October_Employees.xlsx (500 employees)
  - November_Employees.xlsx (495 employees)
- **Output:** 3 files
  - `only_in_October_Employees.xlsx` - Employees who left (5)
  - `only_in_November_Employees.xlsx` - New employees (0)
  - `common_October_Employees.xlsx` - Continuing employees (495)

#### How to Use:
1. Upload both files
2. Select "Compare Two Files"
3. Choose File 1 (October)
4. Choose File 2 (November)
5. Select comparison column: "Employee_ID" or "Email"
6. Click "Compare Files"
7. Three files download automatically

#### Real HR Use Cases:
- **Training Compliance:** Compare mandatory training list vs completed training list
- **Form Submissions:** Compare all employees vs submitted forms
- **Department Changes:** Compare this quarter vs last quarter by department
- **Benefit Enrollment:** Compare eligible employees vs enrolled employees

---

### 3. Find Missing Items

**Use When:** You need to find what's missing from a master list

#### Example: Who Hasn't Submitted Annual Review?
- **Input:**
  - All_Employees.xlsx (Master list - 500 employees)
  - Submitted_Reviews.xlsx (Current list - 450 submitted)
- **Output:** `missing_All_Employees.xlsx` (50 employees who haven't submitted)

#### How to Use:
1. Upload both files
2. Select "Find Missing Items"
3. Master list: All_Employees.xlsx
4. Current list: Submitted_Reviews.xlsx
5. Select ID column: "Employee_ID"
6. Click "Find Missing"
7. Download list of missing employees

#### Real HR Use Cases:
- **Document Submission:** Find who hasn't submitted I-9, tax forms, etc.
- **Training:** Find who hasn't completed mandatory training
- **Performance Reviews:** Find managers who haven't submitted reviews
- **Onboarding:** Find incomplete onboarding tasks
- **Exit Interviews:** Find departing employees who haven't completed exit interview

---

## 💡 Pro Tips

### For Monthly Consolidation

1. **Consistent Status Values**
   - Use the same status terms every month
   - Recommended: "Complete", "In Progress", "Pending", "Not Started"
   - Avoid variations like "Completed" vs "Complete"

2. **File Naming Convention**
   - Use: `YYYY_MM_Requirements.xlsx` (e.g., 2025_10_Requirements.xlsx)
   - Makes it easy to identify old vs new

3. **Backup Original Files**
   - Always keep copies of your original monthly files
   - The tool creates NEW files, never modifies originals

4. **Review Before Distributing**
   - Open the consolidated file
   - Verify the incomplete count makes sense
   - Check a few random rows to ensure correct carryover

### For File Comparisons

1. **Use Unique Identifiers**
   - Best: Employee ID, Email, Unique Reference Number
   - Avoid: Names (can have duplicates or spelling variations)

2. **Clean Data First**
   - Use "Trim Spaces" operation before comparing
   - Ensures "John Smith" matches "John Smith " (with trailing space)

3. **Column Names Must Match**
   - For horizontal merge, the key column name must be identical in both files
   - "Employee_ID" ≠ "EmployeeID" ≠ "Employee ID"

### For File Merging

1. **Vertical Merge (Stacking)**
   - Files should have similar columns
   - Extra columns in one file will have blank values for the other
   - Useful for combining similar datasets

2. **Horizontal Merge (VLOOKUP)**
   - Choose the right key column
   - Left file determines the final row count
   - Unmatched rows will have blank values

---

## 🔧 Troubleshooting

### "Consolidation shows 0 incomplete items"
- **Check:** Status column name is correct
- **Check:** Status values match what you entered
- **Try:** Leave "Incomplete Status Values" blank to auto-detect

### "Merge created duplicate columns"
- **Reason:** Column names exist in both files
- **Solution:** Rename columns in one file before merging, or they'll be suffixed with _x and _y

### "Comparison found 0 common items"
- **Check:** Comparison column name is spelled identically in both files
- **Check:** Data types match (numbers as numbers, not text)
- **Try:** Use "Trim Spaces" first to clean data

### "Key column not found for horizontal merge"
- **Check:** Key column exists in BOTH files
- **Check:** Column name spelling is identical
- **Check:** Case sensitivity - "Name" ≠ "name"

---

## 📅 Monthly Workflow Example

### Your Ongoing Monthly Process

**Week 1 of Each Month:**
1. Receive new requirements file from stakeholders
2. Open the tool
3. Upload last month's consolidated file
4. Upload this month's new requirements
5. Run "Consolidate Monthly Reports"
6. Review the consolidated file
7. Save as: `2025_11_Consolidated_Requirements.xlsx`
8. Distribute to team

**Throughout the Month:**
- Update statuses in the consolidated file
- Use single-file operations as needed:
  - Sort by priority
  - Filter by department
  - Distribute to team members

**End of Month:**
- This file becomes next month's "old file"
- Repeat the process!

---

## 🎯 Quick Reference Card

### Monthly Consolidation Checklist
```
□ Upload previous month file
□ Upload current month file
□ Select old file in dropdown
□ Select new file in dropdown
□ Choose status column
□ Enter incomplete values OR leave blank
□ Click "Consolidate Files"
□ Download and verify
□ Save with new month name
```

### File Comparison Checklist
```
□ Upload both files
□ Choose comparison operation
□ Select both files in dropdowns
□ Choose ID column (must exist in both)
□ Click operation button
□ Download result files
```

### Best Practices
```
✅ Keep original files as backup
✅ Use consistent naming conventions
✅ Use unique IDs for comparisons
✅ Trim spaces before comparing
✅ Review results before distributing
✅ Document your status value conventions
```

---

## Need Help?

Common questions answered:
- ✅ Files stay on server during your session only
- ✅ Can upload more than 2 files by re-uploading
- ✅ Maximum file size: 16MB
- ✅ Supports .xlsx, .xls, and .csv formats
- ✅ Original files are never modified
- ✅ All operations create NEW output files

---

**Remember:** This tool is specifically designed to solve your monthly consolidation problem while providing additional useful HR operations!