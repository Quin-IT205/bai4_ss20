import logging


logging.basicConfig(
    filename="roster_app.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


roster = [
    {
        "player_id": "P01",
        "name": "Faker",
        "role": "Mid Lane",
        "salary": 5000.0,
        "status": "Active"
    },
    {
        "player_id": "P02",
        "name": "Oner",
        "role": "Jungle",
        "salary": 3500.0,
        "status": "Active"
    },
    {
        "player_id": "P03",
        "name": "Ruler",
        "role": "ADC",
        "salary": 6000.0,
        "status": "Benched"
    }
]


def normalize_id(pid):
    return pid.strip().upper()


def find_player(roster_list, player_id):
    player_id = normalize_id(player_id)
    for p in roster_list:
        if p.get("player_id") == player_id:
            return p
    return None



def display_roster(roster_list):
    if not roster_list:
        print("Đội hình hiện đang trống.")
        return

    for p in roster_list:
        try:
            status = p.get("status", "Unknown")
            name_display = p.get("name", "Unknown")

            if status == "Benched":
                name_display += " [DỰ BỊ]"

            print(
                f"{p.get('player_id'):8} | "
                f"{name_display:20} | "
                f"{p.get('role'):15} | "
                f"{p.get('salary'):10,.1f} | "
                f"{status}"
            )

        except KeyError as e:
            logging.error(f"Missing key while displaying roster: {e}")

    logging.info("Coach viewed the team roster.")



def sign_player(roster_list):
    print("\n--- CHIÊU MỘ TUYỂN THỦ MỚI ---")

    player_id = normalize_id(input("Nhập mã tuyển thủ: "))
    if find_player(roster_list, player_id):
        print(f"Lỗi: Mã tuyển thủ {player_id} đã tồn tại.")
        logging.warning(f"Failed to sign player - Duplicate player ID {player_id}")
        return

    name = input("Nhập tên tuyển thủ: ").strip()
    role = input("Nhập vị trí thi đấu: ").strip()

    while True:
        try:
            salary = float(input("Nhập mức lương hàng tháng: "))

            if salary <= 0:
                print("Lương phải là số dương. Vui lòng nhập lại.")
                continue

            break

        except ValueError:
            logging.warning("Failed to sign player - Invalid salary input")
            print("Lương phải là số. Vui lòng nhập lại.")

    new_player = {
        "player_id": player_id,
        "name": name.title(),
        "role": role.title(),
        "salary": salary,
        "status": "Active"
    }

    roster_list.append(new_player)
    print(f"Thành công: Đã chiêu mộ tuyển thủ {name.title()}.")
    logging.info(f"Signed new player {name.title()} with salary {salary}")



def update_player_status(roster_list):
    print("\n--- CẬP NHẬT LƯƠNG & TRẠNG THÁI ---")

    player_id = normalize_id(input("Nhập mã tuyển thủ: "))
    player = find_player(roster_list, player_id)

    if not player:
        print(f"Không tìm thấy tuyển thủ mang mã {player_id}.")
        logging.warning(f"Failed to update player - Player ID {player_id} not found")
        return

    print(f"\nTuyển thủ: {player['name']}")
    print(f"Lương hiện tại: {player['salary']}")
    print(f"Trạng thái: {player['status']}")

    print("\n1. Cập nhật lương\n2. Cập nhật trạng thái")
    choice = input("Chọn (1-2): ")

    if choice == "1":
        old_salary = player["salary"]

        while True:
            try:
                new_salary = float(input("Nhập lương mới: "))
                if new_salary <= 0:
                    print("Lương phải > 0")
                    continue
                break
            except ValueError:
                print("Lương phải là số.")

        player["salary"] = new_salary
        print("Cập nhật thành công.")
        logging.info(f"Updated player {player_id} salary from {old_salary} to {new_salary}")

    elif choice == "2":
        print("1. Active\n2. Benched")
        status_choice = input("Chọn trạng thái: ")

        old_status = player["status"]

        if status_choice == "1":
            player["status"] = "Active"
        elif status_choice == "2":
            player["status"] = "Benched"

        print("Cập nhật thành công.")
        logging.info(f"Updated player {player_id} status from {old_status} to {player['status']}")



def generate_payroll_report(roster_list):
    print("\n--- BÁO CÁO QUỸ LƯƠNG ---")

    if not roster_list:
        print("Đội hình hiện đang trống. Tổng quỹ lương: 0.0")
        return

    total = 0

    try:
        for p in roster_list:
            salary = p["salary"]
            status = p.get("status", "Unknown")

            if status == "Active":
                total += salary
            elif status == "Benched":
                total += salary * 0.5 
            else:
                total += 0

    except KeyError as e:
        print("Lỗi: Một tuyển thủ đang bị thiếu dữ liệu.")
        logging.error(f"Missing key while generating payroll report: {e}")
        return

    print(f"Tổng quỹ lương hàng tháng: {total:,.1f}")
    logging.info(f"Generated monthly payroll report. Total: {total}")


def show_menu():
    print("""
1. Xem đội hình
2. Chiêu mộ tuyển thủ
3. Cập nhật thông tin
4. Báo cáo quỹ lương
5. Thoát
""")


def main():
    while True:
        show_menu()

        choice = input("Chọn chức năng (1-5): ")

        if choice == "1":
            display_roster(roster)
        elif choice == "2":
            sign_player(roster)
        elif choice == "3":
            update_player_status(roster)
        elif choice == "4":
            generate_payroll_report(roster)
        elif choice == "5":
            logging.info("System shutdown")
            print("Thoát chương trình.")
            break
        else:
            print("Lựa chọn không hợp lệ.")
            logging.warning("Invalid menu choice selected")


if __name__ == "__main__":
    main()