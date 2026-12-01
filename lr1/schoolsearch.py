import time
import json

class Student:
    def __init__(self, st_last, st_first,  grade, classroom, bus, t_last, t_first):
        self.st_last = st_last
        self.st_first = st_first
        self.grade = grade
        self.classroom = classroom
        self.bus = bus
        self.t_last = t_last
        self.t_first = t_first

students = []


start = time.perf_counter()
with open("students.txt") as f:
    for line in f:
        parts = line.strip().split(",")
        s = Student(parts[0], parts[1], int(parts[2]), int(parts[3]), int(parts[4]), parts[5], parts[6])
        students.append(s)
t = time.perf_counter() - start
print(len(students))
print(f"Час завантаження: {t * 1000:.3f}")

while True:
    cmd = input("> ").strip()
    if cmd == "Q" or cmd == "Quit":
        break
    if cmd == "I" or cmd == "Info":
        teachers = set()
        for s in students:
            teachers.add((s.t_last, s.t_first))
        print("Студентів:", len(students))
        print("Викладачів:", len(teachers))
        continue
    if ":" not in cmd: continue
    words = cmd.split(":")
    key = words[0].strip()
    surname = words[1].strip()
    try:
        if key == "S" or key =="Student":
            found = []
            start = time.perf_counter()
            p = surname.split(" ")
            for s in students:
                if s.st_last == p[0]:
                    found.append(s)
            t = time.perf_counter() - start
            for s in found:
                if len(p) == 2:
                    print(s.st_last, s.st_first, s.bus)
                else:
                    print(s.st_last, s.st_first, s.grade, s.classroom, s.t_last, s.t_first)
            print(f"Час пошуку: {t * 1000:.3f}")
        if key == "T" or key =="Teacher":
                found = []
                start = time.perf_counter()
                for s in students:
                    if surname == s.t_last:
                        found.append(s)
                t = time.perf_counter() - start
                for s in found:
                    print(s.st_last, s.st_first)
                print(f"Час пошуку: {t * 1000:.3f}")
        if key == "C" or key =="Classroom":
                found = []
                start = time.perf_counter()
                for s in students:
                    if int(surname) == s.classroom:
                        found.append(s)
                t = time.perf_counter() - start
                for s in found:
                    print(s.st_last, s.st_first)
                if not found:
                    print("Щось не то")
                print(f"Час пошуку: {t * 1000:.3f}")
        if key == "B" or key =="Bus":
            found = []
            start = time.perf_counter()
            for s in students:
                if int(surname) == s.bus:
                    found.append(s)
            t = time.perf_counter() - start
            for s in found:
                print(s.st_last, s.st_first, s.grade, s.classroom)
            print(f"Час пошуку: {t * 1000:.3f}")
        if key == "G" or key =="Grade":
            found = []
            start = time.perf_counter()
            for s in students:
                if int(surname) == s.grade:
                    found.append(s)
            t = time.perf_counter() - start
            for s in found:
                print(s.st_last, s.st_first, s.grade, s.classroom)
            print(f"Час пошуку: {t * 1000:.3f}")
        if key == "D" or key == "Delete":
            p = surname.split(" ")
            found = []
            start = time.perf_counter()
            for s in students:
                if s.st_last == p[0] and s.st_first == p[1]:
                    found.append(s)
            for s in found:
                print(s.st_last, s.st_first, "видалено")
                students.remove(s)
            t = time.perf_counter() - start
            print(f"Час видалення): {t * 1000:.3f}")
        if key == "A" or key == "Add":
            print(len(students))
            found = []
            start = time.perf_counter()
            p = surname.split(" ")
            s = Student(p[0], p[1], int(p[2]), int(p[3]), int(p[4]), p[5], p[6])
            students.append(s)
            t = time.perf_counter() - start
            print(f"Час додавання: {t * 1000:.3f}")
            print(len(students))
        if key == "U" or key == "Update":
            p = surname.split(" ")
            start = time.perf_counter()
            for s in students:
                if s.st_last == p[0] and s.st_first == p[1]:
                    s.bus = int(p[2])
            t = time.perf_counter() - start
            print(f"Час оновлення: {t * 1000:.3f}")
        if key == "W" or key == "Write":
            start = time.perf_counter()
            if surname == "txt":
                with open("students_new.txt", "w") as f:
                    for s in students:
                        f.write(f"{s.st_last},{s.st_first},{s.grade},{s.classroom},{s.bus},{s.t_last},{s.t_first}\n")
            if surname == "json":
                with open("students.json", "w") as f:
                    json.dump([s.__dict__ for s in students], f)
            t = time.perf_counter() - start
            print(f"Збережено у {surname}")
            print(f"Час збереження: {t * 1000:.3f}")
    except (ValueError, IndexError):
        continue