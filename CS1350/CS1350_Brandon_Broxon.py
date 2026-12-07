#Problem 1
def group_by_first_letter(words):
    d = {}
    for word in words:
            d.setdefault(word[0], []).append(word)
    return d

group_by_first_letter(["apple", "banana", "avocado", "cherry", "blueberry"])

#Problem 2
day1 = ["ann", "bob", "cat", "bob"]
day2 = ["cat", "dan", "ann", "eve", "dan"]

returning = {}
new = {}
total_unique = {}

def visitor_report(day1, day2):
    returning = set(day1) & set(day2)
    new = set(day2) - set(day1)
    total_unique = set(day1) | set(day2)
    return {"returning": str(returning), 
    "new": str(new), 
    "total_unique": len(total_unique)
    }

print(visitor_report(day1, day2))

#Problem 3
text = """
Class starts at 9:30 and ends at 10:45.
Lunch is at 12:00, and the score ratio was 3:1.
"""
import re

def find_times(text):
    return re.findall(r"\b\d{1,2}:\d{2}\b", text)

find_times(text)
find_times("no times here")

#Problem 4
class TodoList:
    def __init__(self):
        self.tasks = []
    def add(self, task):
        if not task:
            raise ValueError
        self.tasks.append(task)
    def complete(self, task):
        if task not in self.tasks:
            raise ValueError
        self.tasks.remove(task)
    def __len__(self):
        return len(self.tasks)
    def __contains__(self, task):
        return task in self.tasks
    def __repr__(self):
        return f"TodoList({self.tasks})"
    
todo = TodoList()
todo.add("study")
todo.add("laundry")
todo.add("email")

len(todo)
"study" in todo
"gym" in todo

todo.complete("laundry")
len(todo)
print(todo)

todo.complete("gym")
todo.add("")

#Problem 5
def power(base, exp):
    if exp == 0:
        return 1
    return base * power(base, exp-1)
#base case is if exp == 0
power(2, 10)
power(3, 3)
power(7, 1)
power(5, 0)