# UPDATE: Update the Patient class to include a history stack
class Patient:
    def __init__(self, patient_id, name, ailment):
        self.patient_id = patient_id
        self.name = name
        self.ailment = ailment
        self.history = []  # Using a Python list as a Stack (LIFO) [1]

    def add_visit_note(self, note):
        # "Push" the latest note onto the stack
        self.history.append(note)
        print(f"Added history for {self.name}: {note}")

    def get_latest_note(self):
        # "Pop" the latest note (Invalid input check: empty stack) [2]
        if not self.history:
            return "No medical history found."
        return self.history.pop()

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
    
class PatientQueue:
    def __init__(self, capacity):
        self.capacity = capacity
        self.queue = [None] * capacity
        self.front = -1
        self.rear = -1

    # Add a patient to the waiting list (Enqueue)
    def enqueue(self, patient):
        # Check if the circular queue is full (Overflow)
        if ((self.rear + 1) % self.capacity == self.front):
            print("Error: The waiting room is at full capacity!")
            return False
        
        if (self.front == -1): # First patient arriving
            self.front = 0
            self.rear = 0
        else:
            self.rear = (self.rear + 1) % self.capacity
            
        self.queue[self.rear] = patient
        print(f"Success: {patient.name} is now in the waiting list.")
        return True

    # Remove a patient to see the doctor (Dequeue)
    def dequeue(self):
        # Check if the queue is empty (Underflow)
        if (self.front == -1):
            print("Error: No patients are currently waiting.")
            return None
        
        patient = self.queue[self.front]
        if (self.front == self.rear): # Only one patient was in the queue
            self.front = -1
            self.rear = -1
        else:
            self.front = (self.front + 1) % self.capacity
        return patient
    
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

# Initialize a small queue (capacity of 3) to easily test overflow
waiting_room = PatientQueue(3)

print("--- STARTING QUEUE TESTS ---")

# TEST 1: Valid Enqueue (Normal Input)
p1 = Patient(101, "Shedrack", "Flu")
p2 = Patient(102, "Osteen", "Cold")
waiting_room.enqueue(p1)
waiting_room.enqueue(p2)

# TEST 2: Invalid Input - Overflow (Wait-room Full)
p3 = Patient(103, "Brown", "Fever")
p4 = Patient(104, "George", "Injury")
waiting_room.enqueue(p3) # Should succeed
waiting_room.enqueue(p4) # Should fail/trigger error message [1]

# TEST 3: Valid Dequeue
seen = waiting_room.dequeue()
print(f"Doctor is seeing: {seen.name}")

# TEST 4: Circular Logic Verification
# Now that 1 spot is free, let's see if we can add George again
waiting_room.enqueue(p4) # Should now succeed due to circular reuse [2]

# TEST 5: Invalid Input - Underflow
empty_test = PatientQueue(2)
empty_test.dequeue() # Should trigger "No patients waiting" message [1]

print("\n--- STARTING STACK TESTS (Medical History) ---")
# TEST 1: Valid Input (Adding and retrieving history)
p1 = Patient(101, "Cynthia", "Flu")
p1.add_visit_note("2026-05-01: Prescribed Paracetamol")
p1.add_visit_note("2026-05-08: Patient recovered")

print(f"Latest record: {p1.get_latest_note()}") # Should show the May 8th note

# TEST 2: Invalid/Empty Input (Underflow)
pnew = Patient(105, "New Patient", "None")
print(f"History Check: {pnew.get_latest_note()}") # Should show 'No medical history found'