saving_accounts = [
    {
        "account_id": "STK001",
        "customer_name": "Nguyễn Văn An",
        "balance": 50000000,
        "term_months": 6,
        "interest_rate": 6.5,
        "status": "active"
    },
    {
        "account_id": "STK002",
        "customer_name": "Trần Thị Bình",
        "balance": 120000000,
        "term_months": 12,
        "interest_rate": 7.2,
        "status": "active"
    }
]

while True:
    print("\n===== HỆ THỐNG QUẢN LÝ TÀI KHOẢN TIẾT KIỆM TECHBANK =====")
    print("1. Xem danh sách sổ tiết kiệm")
    print("2. Mở sổ tiết kiệm mới")
    print("3. Cập nhật thông tin sổ tiết kiệm")
    print("4. Tất toán hoặc xóa sổ tiết kiệm")
    print("5. Tính lãi dự kiến khi đến hạn")
    print("6. Kiểm tra điều kiện rút trước hạn")
    print("7. Thoát chương trình")
    
    choice = input("Vui lòng chọn chức năng (1-7): ").strip()
    
    if choice not in ['1', '2', '3', '4', '5', '6', '7']:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại")
        continue

    if choice == '1':
        if not saving_accounts:
            print("Danh sách sổ tiết kiệm hiện đang trống")
        else:
            print("\nDanh sách sổ tiết kiệm:")
            for i, acc in enumerate(saving_accounts, 1):
                print(f"{i}. Mã sổ: {acc['account_id']} | Khách hàng: {acc['customer_name']} | "
                      f"Số tiền gửi: {acc['balance']} | Kỳ hạn: {acc['term_months']} tháng | "
                      f"Lãi suất: {acc['interest_rate']}%/năm | Trạng thái: {acc['status']}")

    elif choice == '2':
        acc_id = input("Nhập mã sổ tiết kiệm: ").replace(" ", "").upper()
        
        is_exist = False
        for a in saving_accounts:
            if a["account_id"] == acc_id:
                is_exist = True
                break
                
        if is_exist:
            print("Mã sổ tiết kiệm đã tồn tại!")
            continue
            
        name = input("Nhập tên khách hàng: ").strip()
        if not name:
            print("Tên khách hàng không được để trống")
            continue
            
        try:
            balance = int(input("Nhập số tiền gửi: "))
            term = int(input("Nhập kỳ hạn gửi theo tháng: "))
            if balance <= 0 or term <= 0:
                print("Số tiền gửi hoặc kỳ hạn không hợp lệ")
                continue
        except ValueError:
            print("Số tiền gửi hoặc kỳ hạn không hợp lệ")
            continue
            
        try:
            rate = float(input("Nhập lãi suất năm: "))
            if rate <= 0:
                print("Lãi suất không hợp lệ!")
                continue
        except ValueError:
            print("Lãi suất không hợp lệ!")
            continue
            
        new_account = {
            "account_id": acc_id,
            "customer_name": name,
            "balance": balance,
            "term_months": term,
            "interest_rate": rate,
            "status": "active"
        }
        saving_accounts.append(new_account)
        print("Mở sổ tiết kiệm thành công!")

    elif choice == '3':
        acc_id = input("Nhập mã sổ tiết kiệm cần cập nhật: ").replace(" ", "").upper()
        
        acc = None
        for a in saving_accounts:
            if a["account_id"] == acc_id:
                acc = a
                break
        
        if not acc:
            print("Không tìm thấy mã sổ tiết kiệm!")
            continue
            
        if acc["status"] == "closed":
            print("Không thể cập nhật sổ tiết kiệm đã tất toán!")
            continue
            
        name = input("Nhập tên khách hàng mới: ").strip()
        if not name:
            print("Tên khách hàng không được để trống")
            continue
            
        try:
            balance = int(input("Nhập số tiền gửi mới: "))
            term = int(input("Nhập kỳ hạn mới theo tháng: "))
            if balance <= 0 or term <= 0:
                print("Số tiền gửi hoặc kỳ hạn không hợp lệ")
                continue
        except ValueError:
            print("Số tiền gửi hoặc kỳ hạn không hợp lệ")
            continue
            
        try:
            rate = float(input("Nhập lãi suất năm mới: "))
            if rate <= 0:
                print("Lãi suất không hợp lệ!")
                continue
        except ValueError:
            print("Lãi suất không hợp lệ!")
            continue
            
        acc["customer_name"] = name
        acc["balance"] = balance
        acc["term_months"] = term
        acc["interest_rate"] = rate
        print("Cập nhật thông tin sổ tiết kiệm thành công!")

    elif choice == '4':
        acc_id = input("Nhập mã sổ tiết kiệm cần tất toán/xóa: ").replace(" ", "").upper()
        
        acc = None
        for a in saving_accounts:
            if a["account_id"] == acc_id:
                acc = a
                break
        
        if not acc:
            print("Không tìm thấy mã sổ tiết kiệm!")
            continue
            
        if acc["status"] == "closed":
            print("Sổ tiết kiệm này đã được tất toán từ trước!")
            continue
            
        acc["status"] = "closed"
        print(f"Đã tất toán sổ tiết kiệm {acc_id} thành công!")

    elif choice == '5':
        acc_id = input("Nhập mã sổ tiết kiệm cần tính lãi: ").replace(" ", "").upper()
        
        acc = None
        for a in saving_accounts:
            if a["account_id"] == acc_id:
                acc = a
                break
        
        if not acc:
            print("Không tìm thấy mã sổ tiết kiệm!")
            continue
            
        if acc["status"] == "closed":
            print("Không thể thao tác với sổ tiết kiệm đã tất toán")
            continue
            
        interest = acc["balance"] * acc["interest_rate"] / 100 * acc["term_months"] / 12
        total = acc["balance"] + interest
        
        print(f"Tiền lãi dự kiến: {interest:,.0f} VND")
        print(f"Tổng tiền nhận khi đến hạn: {total:,.0f} VND")

    elif choice == '6':
        acc_id = input("Nhập mã sổ tiết kiệm cần kiểm tra: ").replace(" ", "").upper()
        
        acc = None
        for a in saving_accounts:
            if a["account_id"] == acc_id:
                acc = a
                break
        
        if not acc:
            print("Không tìm thấy mã sổ tiết kiệm!")
            continue
            
        if acc["status"] == "closed":
            print("Không thể thao tác với sổ tiết kiệm đã tất toán")
            continue
            
        try:
            actual_months = int(input("Nhập số tháng thực gửi: "))
            if actual_months <= 0:
                print("Số tháng thực gửi không hợp lệ!")
                continue
        except ValueError:
            print("Số tháng thực gửi không hợp lệ!")
            continue
            
        if actual_months < acc["term_months"]:
            applied_rate = 0.5
            print("Khách hàng rút trước hạn. Áp dụng mức lãi suất không kỳ hạn: 0.5%/năm")
        else:
            applied_rate = acc["interest_rate"]
            print(f"Khách hàng rút đúng/sau hạn. Áp dụng mức lãi suất: {applied_rate}%/năm")
            
        interest = acc["balance"] * applied_rate / 100 * actual_months / 12
        total = acc["balance"] + interest
        
        print(f"Tiền lãi thực nhận: {interest:,.0f} VND")
        print(f"Tổng tiền thực nhận: {total:,.0f} VND")

    elif choice == '7':
        print("Đã thoát chương trình. Chúc bạn một ngày làm việc hiệu quả!")
        break