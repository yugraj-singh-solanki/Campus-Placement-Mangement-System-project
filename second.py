# College Placement Management System
students = []

# ---------------- BST ----------------

class Node:
    def __init__(self, student):
        self.student = student
        self.left = self.right = None

class BST:
    def __init__(self):
        self.root = None

    def insert(self, student):
        if self.root is None:
            self.root = Node(student)
            return

        current = self.root
        while True:
            if student["roll"] < current.student["roll"]:
                if current.left is None:
                    current.left = Node(student)
                    return
                current = current.left
            else:
                if current.right is None:
                    current.right = Node(student)
                    return
                current = current.right

    def search(self, roll):
        current = self.root
        while current:
            if current.student["roll"] == roll:
                return current.student
            current = current.left if roll < current.student["roll"] else current.right
        return None

    def inorder(self, node):
        if node:
            self.inorder(node.left)
            show(node.student)
            self.inorder(node.right)


tree = BST()

# ---------------- Display ----------------

def show(s):
    print(f"{s['roll']} | {s['name']} | {s['branch']} | "
          f"CGPA: {s['cgpa']} | Eligible: {s['eligible']}")

# ---------------- Add Student ----------------

def add_student():
    try:
        roll = int(input("Roll number: "))
        if any(s["roll"] == roll for s in students):
            print("Roll number already exists!")
            return

        name = input("Name: ")
        branch = input("Branch: ")
        cgpa = float(input("CGPA: "))
        backlogs = int(input("Active backlogs: "))

        if not 0 <= cgpa <= 10 or backlogs < 0:
            print("Invalid CGPA or backlog count.")
            return

        s = {
            "roll": roll, "name": name, "branch": branch,
            "cgpa": cgpa,
            "eligible": cgpa >= 7 and backlogs == 0
        }

        students.append(s)
        tree.insert(s)
        print("Student added!")

    except ValueError:
        print("Enter valid numeric values.")

# ---------------- Display All ----------------

def display():
    if not students:
        print("No students registered.")
    for s in students:
        show(s)

# ---------------- Selection Sort ----------------

def sort_cgpa():
    n = len(students)

    for i in range(n):
        best = i
        for j in range(i + 1, n):
            if students[j]["cgpa"] > students[best]["cgpa"]:
                best = j
        students[i], students[best] = students[best], students[i]

    print("Sorted by CGPA:")
    display()

# ---------------- Linear Search ----------------

def linear_search():
    name = input("Student name: ").lower()
    found = False

    for s in students:
        if s["name"].lower() == name:
            show(s)
            found = True

    if not found:
        print("Student not found.")

# ---------------- Binary Search ----------------

def binary_search():
    try:
        roll = int(input("Roll number: "))
        data = sorted(students, key=lambda s: s["roll"])

        low, high = 0, len(data) - 1

        while low <= high:
            mid = (low + high) // 2

            if data[mid]["roll"] == roll:
                show(data[mid])
                return
            elif data[mid]["roll"] < roll:
                low = mid + 1
            else:
                high = mid - 1

        print("Student not found.")

    except ValueError:
        print("Enter a valid roll number.")

# ---------------- BST Operations ----------------

def bst_search():
    try:
        s = tree.search(int(input("Roll number: ")))
        show(s) if s else print("Student not found.")
    except ValueError:
        print("Enter a valid roll number.")


def bst_display():
    if tree.root:
        tree.inorder(tree.root)
    else:
        print("BST is empty.")

# ---------------- Eligible Students ----------------

def eligible_students():
    found = False
    for s in students:
        if s["eligible"]:
            show(s)
            found = True
    if not found:
        print("No eligible students.")

# ---------------- Menu ----------------

def main():
    while True:
        print("""
--- COLLEGE PLACEMENT MANAGEMENT ---
1. Add Student
2. Display Students
3. Sort by CGPA
4. Search by Name
5. Binary Search by Roll
6. Display BST
7. Search BST
8. Eligible Students
0. Exit
""")

        choice = input("Choice: ")

        if choice == "1":
            add_student()
        elif choice == "2":
            display()
        elif choice == "3":
            sort_cgpa()
        elif choice == "4":
            linear_search()
        elif choice == "5":
            binary_search()
        elif choice == "6":
            bst_display()
        elif choice == "7":
            bst_search()
        elif choice == "8":
            eligible_students()
        elif choice == "0":
            print("Goodbye!")
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()
