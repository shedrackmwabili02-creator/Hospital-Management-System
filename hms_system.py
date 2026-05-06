# 1. Class to represent the data (Records)
class Patient:
    def __init__(self, patient_id, name, ailment):
        self.patient_id = patient_id
        self.name = name
        self.ailment = ailment

    def __str__(self):
        return f"ID: {self.patient_id} | Name: {self.name} | Ailment: {self.ailment}"

# 2. Class to represent the structure (Pointer-based implementation)
class Node:
    def __init__(self, patient):
        self.patient = patient
        self.left = None
        self.right = None

# 3. Class for the logic (Tree implementation)
class PatientBST:
    def __init__(self):
        self.root = None

    def insert(self, patient):
        if self.root is None:
            self.root = Node(patient)
        else:
            self._insert_recursive(self.root, patient)

    def _insert_recursive(self, current, patient):
        if patient.patient_id < current.patient.patient_id:
            if current.left is None:
                current.left = Node(patient)
            else:
                self._insert_recursive(current.left, patient)
        elif patient.patient_id > current.patient.patient_id:
            if current.right is None:
                current.right = Node(patient)
            else:
                self._insert_recursive(current.right, patient)

    def search(self, patient_id):
        return self._search_recursive(self.root, patient_id)

    def _search_recursive(self, current, patient_id):
        if current is None or current.patient.patient_id == patient_id:
            return current.patient if current else None
        
        if patient_id < current.patient.patient_id:
            return self._search_recursive(current.left, patient_id)
        return self._search_recursive(current.right, patient_id)
    
    # Create the system
hms = PatientBST()

# TEST 1: Valid Input (Adding patients)
p1 = Patient(101, "Shem", "Flu")
hms.insert(p1)
print("Added Shem successfully.")

# TEST 2: Valid Search
found = hms.search(101)
print(f"Search Result: {found}")

# TEST 3: Invalid/Non-existent Search (Testing robustness)
not_found = hms.search(999)
if not_found is None:
    print("Test Passed: System correctly handled non-existent patient ID 999.")