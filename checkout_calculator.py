store_dict = {
    "store_name": "DoLittle", 
    "tax_rate": 0.08,
    "free_bag_limit": 3,
    "is_store_open": True
}

first_name = input(f"What is your first name: ")
item_price = float(input(f"Price of item: "))
quantity = int(input(f"Number of items purchased: "))
member_status = input(f"Are you a loyalty member y/n: ").lower()


# Arithmetic operations
subtotal = item_price * quantity
tax_amount = subtotal * store_dict["tax_rate"]
total_cost = subtotal + tax_amount

# Falsy values for uninitialized variables
gets_free_bag = False
is_member = False
gets_discount = False

if quantity >= store_dict["free_bag_limit"]:
    gets_free_bag = True
if member_status == 'y':
    is_member = True
if is_member and subtotal >= 20:
    gets_discount = True

final_total = total_cost

if gets_discount == True:
    final_total = total_cost - 5

cash_tendered = float(input(f"Cash handed out: ") )

is_payment_enough = cash_tendered >= final_total

if is_payment_enough:
    change_due = cash_tendered - final_total
else:
    print("Not enough money")


starting_stock = 50
remaining_stock = starting_stock - quantity
needs_restock = remaining_stock < 10 or remaining_stock == 0
ready_for_next_customer = store_dict["is_store_open"] and remaining_stock > 0

print("****************")
print("Store receipt")
print("****************")
print(store_dict["store_name"])
print(f"Customer name: {first_name}")
print(f"This is your final total: {final_total:.2f}")
print(f"Did you get a free bag: {gets_free_bag}")
print(f"As a loyal member, you got a discount: {gets_discount}")
print(f"Balance due: {is_payment_enough}")
print(f"Your total change  is: {change_due:.2f}")

print("****************")
print("Manager Summary")
print("****************")
print(f"Remaining stock is: {remaining_stock}")
print(f"Restock needed: {needs_restock}")
print(f"Ready for next customer: {ready_for_next_customer}")

class Restaurant:
    def __init__(self, name):
        self.name = name
        self.menu_items = {}        # {item_name: price}
        self.book_table = {}        # {table_number: customer_name}
        self.customer_orders = {}   # {customer_name: [item_name, ...]}

    def add_item_to_menu(self, item, price):
        self.menu_items[item] = price

    def book_tables(self, table_number, customer):
        if table_number in self.book_table:
            print(f"Table {table_number} is already booked by {self.book_table[table_number]}.")
            return False
        self.book_table[table_number] = customer
        return True

    def customer_order(self, customer, items):
        unavailable = [i for i in items if i not in self.menu_items]
        if unavailable:
            print(f"Not on the menu for {customer}: {', '.join(unavailable)}")
        valid = [i for i in items if i in self.menu_items]
        self.customer_orders.setdefault(customer, []).extend(valid)

    def print_menu(self):
        print(f"\n--- {self.name} Menu ---")
        for item, price in self.menu_items.items():
            print(f"{item:<15} ${price:>6.2f}")

    def print_reservations(self):
        print("\n--- Table Reservations ---")
        for table, customer in sorted(self.book_table.items()):
            print(f"Table {table}: {customer}")

    def print_orders(self):
        print("\n--- Customer Orders ---")
        for customer, items in self.customer_orders.items():
            total = sum(self.menu_items[i] for i in items)
            print(f"{customer}: {', '.join(items)} (Total: ${total:.2f})")

class Inventory:
    def __init__(self):
        # {item_id: {"item_name": str, "stock_count": int, "price": float}}
        self.items = {}

    def add_item(self, item_id, item_name, stock_count, price):
        if item_id in self.items:
            raise ValueError(f"Item ID {item_id} already exists.")
        self.items[item_id] = {"item_name": item_name,
                               "stock_count": stock_count,
                               "price": price}

    def update_item(self, item_id, item_name=None, stock_count=None, price=None):
        if item_id not in self.items:
            raise KeyError(f"Item ID {item_id} not found.")
        item = self.items[item_id]
        if item_name is not None:
            item["item_name"] = item_name
        if stock_count is not None:
            item["stock_count"] = stock_count
        if price is not None:
            item["price"] = price

    def check_item_details(self, item_id):
        item = self.items.get(item_id)
        if item is None:
            return f"Item ID {item_id} not found."
        return (f"ID: {item_id} | {item['item_name']} | "
                f"Stock: {item['stock_count']} | Price: ${item['price']:.2f}")


class Student:
    def __init__(self, student_id, name):
        self.student_id = student_id
        self.name = name
        self._grades = {}  # {course_code: score}

    def add_grade(self, course_code, score):
        if isinstance(score, bool) or not isinstance(score, (int, float)):
            raise ValueError("Score must be a number.")
        if score < 0 or score > 100:
            raise ValueError(f"Score must be between 0 and 100, got {score}.")
        self._grades[course_code] = score

    def get_grades(self):
        """Read-only copy so _grades stays protected."""
        return dict(self._grades)

    def get_average(self):
        if not self._grades:
            return 0.0
        return sum(self._grades.values()) / len(self._grades)

    def __repr__(self):
        return f"ID: {self.student_id} | {self.name} | GPA Avg: {self.get_average():.1f}%"


class Course:
    def __init__(self, course_code, title):
        self.course_code = course_code
        self.title = title
        self.enrolled_students = []  # list of Student objects

    def enroll(self, student):
        if student in self.enrolled_students:
            raise ValueError(f"{student.name} is already enrolled in {self.course_code}.")
        self.enrolled_students.append(student)

    def is_enrolled(self, student):
        return student in self.enrolled_students

    def get_course_average(self):
        scores = [s.get_grades()[self.course_code]
                  for s in self.enrolled_students
                  if self.course_code in s.get_grades()]
        return sum(scores) / len(scores) if scores else 0.0

    def __repr__(self):
        names = ", ".join(s.name for s in self.enrolled_students) or "none"
        return f"{self.course_code}: {self.title} | Enrolled: {names}"
