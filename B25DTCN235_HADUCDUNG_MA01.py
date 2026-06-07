import json
import os

DB_FILE = "data.json"
students = []

if os.path.exists(DB_FILE):
    try:
        with open(DB_FILE, "r", encoding="utf-8") as file:
            students = json.load(file)
    except:
        students = []

def save_data():
    with open(DB_FILE, "w", encoding="utf-8") as file:
        json.dump(students, file, ensure_ascii=False, indent=4)

def get_rank(gpa):
    if gpa < 5.0: return "Yeu"
    if gpa < 7.0: return "TB"
    if gpa < 8.0: return "Kha"
    return "Gioi"

def input_score(msg):
    while True:
        try:
            val = float(input(msg))
            if 0 <= val <= 10: return val
            print("Diem phai tu 0 den 10!")
        except:
            print("Sai dinh dang!")

while True:
    print("\n--- MENU ---")
    print("1. Hien thi danh sach")
    print("2. Them moi")
    print("3. Cap nhat")
    print("4. Xoa")
    print("5. Tim kiem")
    print("6. Sap xep")
    print("7. Thong ke diem TB")
    print("8. Liet ke Max/Min DTB")
    print("9. Phan loai hoc luc")
    print("10. Thoat")
    
    choice = input("Chon chuc nang (1-10): ")
    
    if choice == "1":
        if not students:
            print("Danh sach trong!")
        else:
            print(f"{'ID':<10}{'Ten':<20}{'Toan':<8}{'Ly':<8}{'Hoa':<8}{'DTB':<8}{'Xep Loai':<10}")
            print("-" * 72)
            for item in students:
                print(f"{item['id']:<10}{item['ten']:<20}{item['diem_toan']:<8.1f}{item['diem_ly']:<8.1f}{item['diem_hoa']:<8.1f}{item['diem_tb']:<8.2f}{item['xep_loai']:<10}")
                
    elif choice == "2":
        while True:
            s_id = input("Nhap Ma SV: ").strip()
            if any(item['id'] == s_id for item in students):
                print("Ma SV da ton tai!")
            else:
                break
        name = input("Nhap Ten SV: ").strip()
        math = input_score("Diem Toan: ")
        phys = input_score("Diem Ly: ")
        chem = input_score("Diem Hoa: ")
        gpa = round((math + phys + chem) / 3, 2)
        rank = get_rank(gpa)
        students.append({"id": s_id, "ten": name, "diem_toan": math, "diem_ly": phys, "diem_hoa": chem, "diem_tb": gpa, "xep_loai": rank})
        save_data()
        print("Them thanh cong!")
        
    elif choice == "3":
        s_id = input("Nhap Ma SV can sua: ").strip()
        found = None
        for item in students:
            if item['id'] == s_id:
                found = item
                break
        if found:
            found['diem_toan'] = input_score("Diem Toan moi: ")
            found['diem_ly'] = input_score("Diem Ly moi: ")
            found['diem_hoa'] = input_score("Diem Hoa moi: ")
            found['diem_tb'] = round((found['diem_toan'] + found['diem_ly'] + found['diem_hoa']) / 3, 2)
            found['xep_loai'] = get_rank(found['diem_tb'])
            save_data()
            print("Cap nhat thanh cong!")
        else:
            print("Khong tim thay sinh vien!")
            
    elif choice == "4":
        s_id = input("Nhap Ma SV can xoa: ").strip()
        found = None
        for item in students:
            if item['id'] == s_id:
                found = item
                break
        if found:
            confirm = input("Ban co chac muon xoa? (y/n): ").strip().lower()
            if confirm == 'y':
                students.remove(found)
                save_data()
                print("Xoa thanh cong!")
        else:
            print("Khong tim thay sinh vien!")
            
    elif choice == "5":
        kw = input("Nhap Ten hoac Ma SV can tim: ").strip().lower()
        res = [item for item in students if kw in item['id'].lower() or kw in item['ten'].lower()]
        if res:
            for item in res:
                print(f"ID: {item['id']} | Ten: {item['ten']} | DTB: {item['diem_tb']} | XL: {item['xep_loai']}")
        else:
            print("Khong tim thay!")
            
    elif choice == "6":
        print("1. Sap xep theo Diem TB giam dan")
        print("2. Sap xep theo Ten tang dan (A-Z)")
        opt = input("Chon (1-2): ")
        if opt == "1":
            students.sort(key=lambda x: x['diem_tb'], reverse=True)
            print("Da sap xep theo DTB!")
        elif opt == "2":
            students.sort(key=lambda x: x['ten'].split()[-1] if x['ten'] else "")
            print("Da sap xep theo Ten!")
            
    elif choice == "7":
        stat = {"Gioi": 0, "Kha": 0, "TB": 0, "Yeu": 0}
        for item in students:
            stat[item['xep_loai']] = stat.get(item['xep_loai'], 0) + 1
        for k, v in stat.items():
            print(f"Loai {k}: {v} sinh vien")
            
    elif choice == "8":
        if not students:
            print("Danh sach trong!")
        else:
            max_gpa = max(item['diem_tb'] for item in students)
            min_gpa = min(item['diem_tb'] for item in students)
            print("--- Cao nhat ---")
            for item in students:
                if item['diem_tb'] == max_gpa:
                    print(f"ID: {item['id']} | Ten: {item['ten']} | DTB: {item['diem_tb']}")
            print("--- Thap nhat ---")
            for item in students:
                if item['diem_tb'] == min_gpa:
                    print(f"ID: {item['id']} | Ten: {item['ten']} | DTB: {item['diem_tb']}")
                    
    elif choice == "9":
        if not students:
            print("Danh sach trong!")
        else:
            for item in students:
                print(f"ID: {item['id']} | Ten: {item['ten']} | DTB: {item['diem_tb']} -> XL: {item['xep_loai']}")
                
    elif choice == "10":
        print("Thoat chuong trinh.")
        break
    else:
        print("Chuc nang khong hop le!")