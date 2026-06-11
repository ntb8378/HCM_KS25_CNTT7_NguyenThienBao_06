def menu():
    print("="*40)
    print("---- HỆ THỐNG QUẢN LÝ ĐẶT PHÒNG----")
    print("="*40)
    print("""1. Hiển thị danh sách lịch đặt
2. Đăng ký lịch đặt phòng mới
3. Cập nhật thông tin lịch hẹn
4. Hủy/Xóa lịch đặt phòng
5. Tìm kiếm lịch đặt phòng
6. Thống kê mật độ sử dụng
7. Phân loại khung giờ tự động
8. Thoát chương trình""")
    print("="*40)

def render_list(list_booking):
    if not list_booking:
        print("Danh sách đang rỗng!")
    else:
        print("--- DANH SÁCH TOÀN BỘ LỊCH ĐẶT PHÒNG ---")
        print(f"{'Mã BK':<10} | {'Tên phòng':<20} | {'Người đặt':<20} | {'Giờ bắt đầu':<15} | {'Giờ kết thúc':<15} | {'Thời lượng':<15} | {'Phân loại':<20}")
        print("-"*130)
        for item in list_booking:
            print(f"{item.get('id'):<10} | {item.get('name_room'):<20} | {item.get('name'):<20} | {item.get('time_on'):<15} | {item.get('time_out'):<15} | {item.get('sum_time'):<15} | {item.get('rank_time'):<20}")
        print("-"*130)

def check_str(prompt):
    while True:
        value= input(prompt).strip()
        try:
            if value == "":
                print("không được để trống!")
                continue
        except ValueError:
            print("sai định dạng")
        return value
    
def check_int(prompt):
    while True:
        try:
            value= int(input(prompt))
            if value <=0:
                print("phải lớn hơn 0!")
                continue
        except ValueError:
            print("sai định dạng")
        return value

def rank_time(time_using):
        if time_using < 2:
            return "Ngắn"
        elif time_using < 4:
            return "Tiêu chuẩn"
        elif time_using < 6:
            return "Dài"
        else:
            return "Quá tải (Cần xem xét lại)"

def add_new_booking(list_booking):
    input_id=check_str("Nhập mã BK:").upper()
    for item in list_booking:
        if (input_id.lower() == item.get("id").lower()):
            print("Mã phòng này đã có người đặt!")
            return
    else:
        input_room_name=check_str("Nhập tên phòng:")
        input_name=check_str("Nhập tên người đặt:")
        input_time_on=check_int("Nhập giờ bắt đầu:")
        input_time_out=check_int("Nhập giờ kết thúc:")
        time_using= input_time_out - input_time_on

        list_new={"id": input_id,
                "name_room": input_room_name,
                "name": input_name,
                "time_on": input_time_on,
                "time_out": input_time_out,
                "sum_time": time_using,
                "rank_time": rank_time(time_using)}
        list_booking.append(list_new)
        print("Đã đặt phòng thành công!")

def update_booking(list_booking):
    found = False
    search_id = check_str("Nhập mã BK cần cập nhật:").upper()
    for item in list_booking:
        if (search_id.lower() == item.get("id").lower()):
            found = True
            update_room_name = check_str("Nhập lại tên phòng:")
            update_time_on = check_int("Nhập lại thời gian bắt đầu:")
            update_time_out = check_int("Nhập lại thời gian kết thúc:")

            item["name_room"] = update_room_name
            item["time_on"] = update_time_on
            item["time_out"] = update_time_out

            time_using= update_time_out - update_time_on
            item["sum_time"] = time_using
            item["rank_time"] = rank_time(time_using)

            print("Cập nhật thành công!")
            break
    if found == False:
        print(f"Không Tìm thấy Phòng có mã BK là {search_id}")


def remove_booking(list_booking):
    found = False
    search_id = check_str("Nhập mã BK cần xóa:").upper()
    for item in list_booking:
        if (search_id.lower() == item.get("id").lower()):
            found = True
            confirm = input("bạn có muốn hủy lịch đặt phòng này không? (Y/N):").lower()
            if confirm.lower == "y":
                list_booking.remove(item)
                print("đã xóa!")
    if found == False:
        print(f"Không Tìm thấy Phòng có mã BK là {search_id}")

def search_booking(list_booking):
    found = False
    search_id = check_str("Nhập mã BK hoặc tên phòng cần tìm:").upper()
    for item in list_booking:
        if (search_id.lower() == item.get("id").lower() or search_id.lower() in item.get("name_room").lower()):
            found = True
            print("--- DANH SÁCH TOÀN BỘ LỊCH ĐẶT PHÒNG ---")
            print(f"{'Mã BK':<10} | {'Tên phòng':<20} | {'Người đặt':<20} | {'Giờ bắt đầu':<15} | {'Giờ kết thúc':<15} | {'Thời lượng':<15} | {'Phân loại':<20}")
            print("-"*130)
            for item in list_booking:
                print(f"{item.get('id'):<10} | {item.get('name_room'):<20} | {item.get('name'):<20} | {item.get('time_on'):<15} | {item.get('time_out'):<15} | {item.get('sum_time'):<15} | {item.get('rank_time'):<20}")
            print("-"*130)
    if found == False:
        print(f"Không Tìm thấy Phòng có mã BK là {search_id}")

def statistical(list_booking):
    short = 0
    standarn=0
    long = 0
    overload =0
    for item in list_booking:
        if item.get("rank_time") == "Ngắn":
            short += 1
        elif item.get("rank_time") == "Tiêu chuẩn":
            standarn +=1
        elif item.get("rank_time") == "Dài":
            long +=1
        else:
            overload +=1

    print(f"Số lượng đặt thuộc nhóm Ngắn: {short}")
    print(f"Số lượng đặt thuộc nhóm Tiêu chuẩn: {standarn}")
    print(f"Số lượng đặt thuộc nhóm Dài: {long}")
    print(f"Số lượng đặt thuộc nhóm Quá tải: {overload}")


def autofill_rank(list_booking):
    for item in list_booking:
        time_using= item.get("time_out") - item.get("time_on") 
        item["sum_time"] = time_using
        item["rank_time"] = rank_time(time_using)
    print("đã fill thành công!")

def main():
    list_booking=[{"id": "BK001", "name_room": "Phòng Thảo Luận A", "name": "Phòng Marketing", "time_on": 9, "time_out": 12, "sum_time": 3, "rank_time": "Tiêu chuẩn"}]
    while True:
        menu()
        choice = input("Mời bạn nhập lựa chọn:")
        match choice:
            case "1":
                render_list(list_booking)
            case "2":
                add_new_booking(list_booking)
            case "3":
                update_booking(list_booking)
            case "4":
                remove_booking(list_booking)
            case "5":
                search_booking(list_booking)
            case "6":
                statistical(list_booking)
            case "7":
                autofill_rank(list_booking)
            case "8":
                print("cảm ơn bạn đã sử dụng dịch vụ")
                print("đã kết thúc!")
                break
            case _:
                print("lựa chọn không hợp lệ")
main()
    