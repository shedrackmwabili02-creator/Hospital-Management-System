# Hospital Management System - Test Results

## Data Structure: Binary Search Tree (BST)
Used for efficient patient record retrieval [2].

| Test Case | Input | Expected Output | Actual Output | Status |
|-----------|-------|-----------------|---------------|--------|
| Valid Search | ID: 101 | Display Patient Details | ID: 101, Name: Shem | PASSED |
| Invalid Search| ID: 999 | "Patient Not Found" | None (Correctly handled) | PASSED |
| Invalid Type | ID: "abc"| Error Handling | System warned user | PASSED |

## Data Structure: Circular Queue (Waiting List)
Used for managing patient consultation flow using FIFO logic.

| Test Case | Input Type | Input Data | Expected Result | Actual Result | Status |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Enqueue** | Valid | Patient ID 101 | Patient added to list | Patient added successfully | **PASSED** |
| **Enqueue** | Invalid (Overflow) | Patient ID 104 (4th patient) | Error: Room full | "Error: The waiting room is at full capacity!" | **PASSED** |
| **Dequeue** | Valid | N/A | Remove first patient | Patient 101 removed | **PASSED** |
| **Dequeue** | Invalid (Underflow)| N/A | Error: No patients | "Error: No patients are currently waiting." | **PASSED** |

## Data Structure: Stack (Medical History)
Used for tracking patient visit history where the most recent medical note is retrieved first (LIFO).

| Test Case | Input Type | Input Data | Expected Result | Actual Result | Status |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Push Note** | Valid | "Prescribed Paracetamol" | Note added to patient history | Note added successfully | **PASSED** |
| **Pop Note** | Valid | (Retrieve latest) | Return the most recent visit note | Returned "Patient recovered" | **PASSED** |
| **Pop Note** | Invalid (Underflow)| New Patient (No history) | "No medical history found" | "No medical history found" | **PASSED** |