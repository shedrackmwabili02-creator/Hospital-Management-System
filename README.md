# Hospital Management System - Test Results

## Data Structure: Binary Search Tree (BST)
Used for efficient patient record retrieval [2].

| Test Case | Input | Expected Output | Actual Output | Status |
|-----------|-------|-----------------|---------------|--------|
| Valid Search | ID: 101 | Display Patient Details | ID: 101, Name: Shem | PASSED |
| Invalid Search| ID: 999 | "Patient Not Found" | None (Correctly handled) | PASSED |
| Invalid Type | ID: "abc"| Error Handling | System warned user | PASSED |