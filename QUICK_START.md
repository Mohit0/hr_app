# Quick Start: Monthly Requirements Consolidation

## 🎯 Your Exact Use Case - Solved!

### What You Need
Every month you get a new requirements file, and you need to:
1. Keep incomplete items from last month
2. Add new items from this month
3. Create one consolidated file

### Solution in 6 Steps

```
Step 1: Upload Previous Month File
   └─ Click "Choose Excel or CSV File"
   └─ Select: October_Requirements.xlsx
   
Step 2: Upload Current Month File
   └─ Click "Upload Second File" (in yellow box)
   └─ Select: November_Requirements.xlsx
   
Step 3: Scroll to "Consolidate Monthly Reports"

Step 4: Configure
   └─ Old Month File: [Select October file]
   └─ New Month File: [Select November file]
   └─ Status Column: [Select your status column name]
   └─ Incomplete Values: Pending, In Progress, Open
      (or leave blank for auto-detect)
      
Step 5: Click "Consolidate Files"

Step 6: Download Result
   └─ File: consolidated_November_Requirements.xlsx
   └─ Contains: Old incomplete + New items
```

---

## 📊 Example

### Before Consolidation

**October_Requirements.xlsx (150 rows)**
| ID | Requirement | Status | Owner |
|----|-------------|---------|-------|
| R001 | Feature A | Complete | John |
| R002 | Feature B | Pending | Sarah |
| R003 | Feature C | Complete | Mike |
| R004 | Feature D | In Progress | Lisa |
| ... | ... | ... | ... |

Status Summary:
- Complete: 120
- Pending: 20
- In Progress: 10

**November_Requirements.xlsx (80 rows)**
| ID | Requirement | Status | Owner |
|----|-------------|---------|-------|
| R151 | Feature X | Not Started | John |
| R152 | Feature Y | Not Started | Sarah |
| R153 | Feature Z | Not Started | Mike |
| ... | ... | ... | ... |

### After Consolidation

**consolidated_November_Requirements.xlsx (110 rows)**
| ID | Requirement | Status | Owner |
|----|-------------|---------|-------|
| R002 | Feature B | Pending | Sarah |
| R004 | Feature D | In Progress | Lisa |
| ... [28 more incomplete from Oct] ... |
| R151 | Feature X | Not Started | John |
| R152 | Feature Y | Not Started | Sarah |
| R153 | Feature Z | Not Started | Mike |
| ... [77 more from Nov] ... |

Result: 30 incomplete from Oct + 80 new from Nov = 110 total

---

## 🔍 Status Values Guide

### What Gets Carried Forward (Incomplete)
✅ Pending
✅ In Progress  
✅ Not Started
✅ Open
✅ Todo
✅ Assigned
✅ Under Review
✅ Blocked
✅ On Hold

### What Gets Filtered Out (Complete)
❌ Complete
❌ Completed
❌ Done
❌ Finished
❌ Closed
❌ Resolved
❌ Delivered

### Two Ways to Configure

**Option 1: Specify Incomplete Values**
```
Incomplete Status Values: Pending, In Progress, Open, Not Started
```
Only items with these exact statuses will be carried forward.

**Option 2: Auto-Detect (Leave Blank)**
```
Incomplete Status Values: [leave empty]
```
System automatically excludes: Complete, Completed, Done, Finished, Closed

---

## 💡 Pro Tips

### File Organization
```
Monthly_Requirements/
  ├── 2025_10_Requirements.xlsx (original)
  ├── 2025_10_Consolidated.xlsx (after consolidation)
  ├── 2025_11_Requirements.xlsx (new month - original)
  └── 2025_11_Consolidated.xlsx (new consolidated)
```

### Monthly Routine
1. **Week 1:** Receive new requirements → Consolidate
2. **Weeks 2-4:** Work from consolidated file, update statuses
3. **Next Month:** Consolidated file becomes "old file" for next consolidation

### Best Practices
- ✅ Use consistent status values across months
- ✅ Keep one status column (don't split into multiple columns)
- ✅ Save consolidated file with month/year in filename
- ✅ Archive original monthly files for record-keeping
- ✅ Review consolidated file before distributing to team

---

## 🚨 Common Issues & Fixes

### Issue: "0 incomplete items found"
**Cause:** Status values don't match what you specified
**Fix:** 
1. Check your status column spelling
2. Try leaving "Incomplete Values" blank (auto-detect)
3. Check for extra spaces: "Pending " ≠ "Pending"

### Issue: "Too many items carried forward"
**Cause:** Auto-detect is including items you consider complete
**Fix:** Explicitly list incomplete values: `Pending, In Progress, Open`

### Issue: "Duplicate requirements in consolidated file"
**Cause:** Same requirement ID exists in both files
**Fix:** Tool automatically removes duplicates, but verify IDs are unique

### Issue: "Wrong status column selected"
**Cause:** Multiple status-related columns in file
**Fix:** Use the PRIMARY status column that determines completion

---

## 📞 Quick Help

### File Format Requirements
- ✅ Excel (.xlsx, .xls)
- ✅ CSV (.csv)
- ✅ Maximum size: 16MB
- ✅ Must have column headers

### Column Requirements
- ✅ Must have a status column
- ✅ Column names should be in first row
- ✅ Status values should be consistent

### What This Does NOT Do
- ❌ Does not modify your original files
- ❌ Does not delete any data
- ❌ Does not require internet (runs locally)
- ❌ Does not store files permanently

---

## 🎬 Video Tutorial (Text Version)

### 1. First Time Setup (2 minutes)
- Open application in browser
- Upload October file → Wait for green checkmark
- Upload November file → Wait for green checkmark
- Dropdowns populate automatically

### 2. Configure Consolidation (1 minute)
- Scroll to orange "Consolidate Monthly Reports" section
- Select October from "Old Month File"
- Select November from "New Month File"
- Select "Status" column
- Enter incomplete values OR leave blank

### 3. Execute & Download (30 seconds)
- Click "Consolidate Files"
- Wait for success message (shows counts)
- File downloads automatically
- Open and verify

**Total Time: Under 4 minutes!**

---

## 📋 Checklist for Your First Consolidation

```
Preparation:
□ Have last month's file ready
□ Have this month's file ready
□ Know your status column name
□ Know your incomplete status values

Execution:
□ Open tool in browser
□ Upload file 1 (old month)
□ Upload file 2 (new month)
□ Navigate to "Consolidate Monthly Reports"
□ Select old file from dropdown
□ Select new file from dropdown
□ Select status column
□ Enter incomplete values (or leave blank)
□ Click "Consolidate Files"

Verification:
□ Check success message counts
□ Download consolidated file
□ Open in Excel
□ Spot check a few incomplete items from last month
□ Spot check a few new items from this month
□ Verify total row count makes sense
□ Save with appropriate filename

Done!
□ Distribute to team
□ Start working from consolidated file
```

---

## 🎯 Success!

You now have a tool that:
- ✅ Solves your exact monthly consolidation problem
- ✅ Takes less than 5 minutes per month
- ✅ Eliminates manual copy-paste errors
- ✅ Provides consistent, repeatable results
- ✅ Includes 15+ other useful HR operations

**Next month:** Just repeat these same 6 steps!

---

*Need help? Check MULTI_FILE_GUIDE.md for detailed examples and troubleshooting.*