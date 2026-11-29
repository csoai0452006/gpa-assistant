# GPA ASSISTANT
# Project 01 - Student Grade Management

import json
import os

FILE_NAME = "subjects.json"


# ---------- 1. LUU / DOC DU LIEU ----------
def load_subjects():
    """Doc danh sach mon hoc tu file JSON. Neu chua co file thi tra ve list rong."""
    if not os.path.exists(FILE_NAME):
        return []
    try:
        with open(FILE_NAME, "r", encoding="utf-8") as f:
            return json.load(f)
    except (json.JSONDecodeError, OSError):
        print("Khong doc duoc file du lieu, bat dau voi danh sach rong.")
        return []


def save_subjects(subjects):
    """Ghi danh sach mon hoc ra file JSON."""
    with open(FILE_NAME, "w", encoding="utf-8") as f:
        json.dump(subjects, f, ensure_ascii=False, indent=4)


# ---------- 2. NHAP DU LIEU AN TOAN ----------
def input_int(prompt, min_value, max_value):
    while True:
        try:
            value = int(input(prompt))
            if min_value <= value <= max_value:
                return value
            print(f"Vui long nhap so tu {min_value} den {max_value}.")
        except ValueError:
            print("Gia tri khong hop le, hay nhap so nguyen.")


def input_float(prompt, min_value, max_value):
    while True:
        try:
            value = float(input(prompt))
            if min_value <= value <= max_value:
                return value
            print(f"Vui long nhap so tu {min_value} den {max_value}.")
        except ValueError:
            print("Gia tri khong hop le, hay nhap mot so.")


def input_name(prompt):
    while True:
        name = input(prompt).strip()
        if name:
            return name
        print("Ten mon hoc khong duoc de trong.")


# ---------- 3. TINH TOAN ----------
def calculate_gpa(subjects):
    total_credits = sum(s["credits"] for s in subjects)
    if total_credits == 0:
        return 0.0
    total_points = sum(s["grade"] * s["credits"] for s in subjects)
    return total_points / total_credits


def classify(gpa):
    """Xep loai theo thang 4."""
    if gpa >= 3.6:
        return "Xuat sac"
    if gpa >= 3.2:
        return "Gioi"
    if gpa >= 2.5:
        return "Kha"
    if gpa >= 2.0:
        return "Trung binh"
    return "Yeu"


def find_subject(subjects, name):
    """Tim mon hoc theo ten (khong phan biet hoa thuong). Tra ve vi tri hoac -1."""
    for i, s in enumerate(subjects):
        if s["name"].lower() == name.lower():
            return i
    return -1


# ---------- 4. CAC CHUC NANG ----------
def show_subjects(subjects):
    if not subjects:
        print("Chua co mon hoc nao.")
        return
    print(f"\n{'STT':<5}{'Ten mon':<25}{'Tin chi':<10}{'Diem':<6}")
    print("-" * 46)
    for i, s in enumerate(subjects, start=1):
        print(f"{i:<5}{s['name']:<25}{s['credits']:<10}{s['grade']:<6}")
    print("-" * 46)
    print("Tong tin chi:", sum(s["credits"] for s in subjects))


def add_subject(subjects):
    name = input_name("Nhap ten mon hoc: ")
    if find_subject(subjects, name) != -1:
        print("Mon hoc da ton tai.")
        return
    credits = input_int("Nhap so tin chi (1-10): ", 1, 10)
    grade = input_float("Nhap diem (0-4): ", 0, 4)
    subjects.append({"name": name, "credits": credits, "grade": grade})
    save_subjects(subjects)
    print("Da them mon hoc.")


def edit_subject(subjects):
    show_subjects(subjects)
    if not subjects:
        return
    name = input_name("Nhap ten mon can sua: ")
    index = find_subject(subjects, name)
    if index == -1:
        print("Khong tim thay mon hoc.")
        return
    subjects[index]["credits"] = input_int("Tin chi moi (1-10): ", 1, 10)
    subjects[index]["grade"] = input_float("Diem moi (0-4): ", 0, 4)
    save_subjects(subjects)
    print("Da cap nhat mon hoc.")


def delete_subject(subjects):
    show_subjects(subjects)
    if not subjects:
        return
    name = input_name("Nhap ten mon can xoa: ")
    index = find_subject(subjects, name)
    if index == -1:
        print("Khong tim thay mon hoc.")
        return
    confirm = input(f"Xoa '{subjects[index]['name']}'? (y/n): ").lower()
    if confirm == "y":
        subjects.pop(index)
        save_subjects(subjects)
        print("Da xoa mon hoc.")
    else:
        print("Da huy.")


def show_gpa(subjects):
    if not subjects:
        print("Chua co mon hoc de tinh GPA.")
        return
    gpa = calculate_gpa(subjects)
    print(f"\nGPA hien tai: {gpa:.2f}")
    print("Xep loai:", classify(gpa))


def show_ranking(subjects):
    if not subjects:
        print("Chua co mon hoc nao.")
        return
    ranked = sorted(subjects, key=lambda s: s["grade"], reverse=True)
    print("\nMon hoc sap xep theo diem (cao -> thap):")
    for i, s in enumerate(ranked, start=1):
        print(f"{i}. {s['name']} - {s['grade']}")
    print("Diem cao nhat:", ranked[0]["name"], ranked[0]["grade"])
    print("Diem thap nhat:", ranked[-1]["name"], ranked[-1]["grade"])


def predict_gpa(subjects):
    """Du doan GPA neu hoc them 1 mon moi."""
    credits = input_int("So tin chi mon du kien (1-10): ", 1, 10)
    grade = input_float("Diem du kien (0-4): ", 0, 4)
    total_credits = sum(s["credits"] for s in subjects) + credits
    total_points = sum(s["grade"] * s["credits"] for s in subjects) + grade * credits
    print(f"GPA du doan: {total_points / total_credits:.2f}")


# ---------- 5. MENU CHINH ----------
def show_menu():
    print("\n===== GPA ASSISTANT =====")
    print("1. Xem danh sach mon hoc")
    print("2. Them mon hoc")
    print("3. Sua mon hoc")
    print("4. Xoa mon hoc")
    print("5. Xem GPA va xep loai")
    print("6. Xep hang mon hoc theo diem")
    print("7. Du doan GPA")
    print("0. Thoat")


def main():
    print("================================")
    print("       GPA ASSISTANT")
    print("  Student Grade Management")
    print("================================")
    subjects = load_subjects()

    while True:
        show_menu()
        choice = input("Chon chuc nang: ").strip()
        if choice == "1":
            show_subjects(subjects)
        elif choice == "2":
            add_subject(subjects)
        elif choice == "3":
            edit_subject(subjects)
        elif choice == "4":
            delete_subject(subjects)
        elif choice == "5":
            show_gpa(subjects)
        elif choice == "6":
            show_ranking(subjects)
        elif choice == "7":
            predict_gpa(subjects)
        elif choice == "0":
            print("Tam biet!")
            break
        else:
            print("Lua chon khong hop le.")


if __name__ == "__main__":
    main()
