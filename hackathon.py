orders =[
    {
        "id": "OD001",
        "full_name": "Tran Minh Cuong",
        "order_value": 1500000,
        "distance" : 25,
        "costs": 40000,
        "total" : 1540000,
        "phan_loai": "Đường dài"
    },
    {
        "id": "OD002",
        "full_name": "Ho Xuan Hung",
        "order_value": 1000000,
        "distance" : 4,
        "costs": 15000,
        "total" : 1015000,
        "phan_loai": "Nội thành"
    },
    
]

def display_order(order):
    print("--- DANH SÁCH ĐƠN HÀNG ----")
    if not order:
        print("Danh sách đơn hàng rỗng!!!")
        return
    print(f"{"Mã":<5} | {"Tên Khách hàng":<15} | {"Gía trị":<10} | {"Khoảng cách(Km)":<15} | {"Phí vận chuyển":<15} | {"Tổng tiền":<10} | {"Phân loại":<10} ")
    print("-"*100)
    for o in order:
        print(f"{o['id']:<5} | {o["full_name"]:<15} | {o["order_value"]:<10} | {o["distance"]:<15} | {o["costs"]:<15} | {o["total"]:<10} | {o["phan_loai"]:<10} ")
    print("-"*100)
    # hàm check id
def check_id(order,order_id):
    return next((i for i,o in enumerate(order) if o["id"] == order_id ),None)   
 
#  hàm phân loại tính phí
def calculater_order(order_value,distance):
    
    phi_van_chuyen = 0
    if distance >= 50:
        phi_van_chuyen = 80000
        total_cod = order_value + phi_van_chuyen
        return phi_van_chuyen,"Hỏa tốc liên tỉnh", total_cod
    elif distance >= 15:
        phi_van_chuyen = 40000
        total_cod = order_value + phi_van_chuyen
        return phi_van_chuyen,"Đường dài",total_cod
    elif distance >= 5:
        phi_van_chuyen = 25000
        total_cod = order_value + phi_van_chuyen
        return phi_van_chuyen,"Nội vùng",total_cod
    else: 
        phi_van_chuyen = 15000
        total_cod = order_value + phi_van_chuyen
        return phi_van_chuyen,"Nội thành",total_cod

def add_order(order):
    if not order:
        print("Danh sách đơn hàng rỗng!!!")
        return
    order_id = input("Nhập mã ID đơn hàng mới : ").strip().upper()
    if not order_id:
        print("Không được để trống ID!!!")
        return
    if check_id(order, order_id) is not None:
        print("Mã đơn hàng đã tồn tại!!!")
        return
    
    full_name = input("Nhập tên khách hàng mới : ").strip()
    if not full_name:
        print("Tên khách hàng không được trống!!!")
        return
    while True:
        try : 
            order_value = float(input("Nhập giá trị đơn hàng: "))
            distance = float(input("Khoảng cách giao đơn hàng: "))
            if (order_value >= 0) and distance >0 :
                break
            else :
                print("Gía trị đơn hàng hoặc khoảng cách không hợp lệ!!!")
        except ValueError:
            print("Gía trị đơn hàng hoặc khoảng cách không hợp lệ!!!")
       
    costs,phan_loai, total =  calculater_order(order_value,distance)
    
    new_order ={
         "id": order_id,
        "full_name": full_name.capitalize(),
        "order_value": float(order_value),
        "distance" : float(distance),
        "costs": costs,
        "total" : total,
        "phan_loai": phan_loai
    }
    orders.append(new_order)
    print("Thêm đơn hành mới thành công!!!")
    
def update_order(order):
    print("----- Sửa đơn hàng ------ ")
    if not order:
        print("Danh sách đơn hàng rỗng!!!")
        return
    order_id = input("Nhập mã ID đơn hàng cần cập nhật : ").strip().upper()
    if not order_id:
        print("Không được để trống ID!!!")
        return
    found_order = check_id(order,order_id)
    if found_order is  None:
        print("Mã đơn hàng không tồn tại!!!")
        return
    
    full_name = input("Nhập tên khách hàng mới : ").strip()
    if not full_name:
        print("Tên khách hàng không được trống!!!")
        return
    while True:
        try : 
            order_value = float(input("Nhập giá trị đơn hàng mới: "))
            distance = float(input("Khoảng cách giao đơn hàng mới: "))
            if (order_value >= 0) and distance >0 :
                break
            else :
                print("Gía trị đơn hàng hoặc khoảng cách không hợp lệ!!!")
        except ValueError:
            print("Gía trị đơn hàng hoặc khoảng cách không hợp lệ!!!")
       
    costs,phan_loai, total =  calculater_order(order_value,distance)
    order[found_order]["full_name"] = full_name.capitalize()
    order[found_order]["order_value"] = order_value
    order[found_order]["distance"] = distance
    order[found_order]["costs"] = costs
    order[found_order]["total"] = total 
    order[found_order]["phan_loai"] = phan_loai
    print("Cập nhật thành công!!!")
    
    
def delete_order(order):
    print("----  Xóa đơn hàng ------")
    if not order:
        print("Danh sách đơn hàng rỗng!!!")
        return
    order_id = input("Nhập mã ID đơn hàng cần xóa : ").strip().upper()
    if not order_id:
        print("Không được để trống ID!!!")
        return
    found_order = check_id(order,order_id)
    if found_order is  None:
        print("Mã đơn hàng không tồn tại!!!")
        return
    while True:
        choice = input("Bạn có chắc muốn hủy và xóa đơn hàng này không? (Y/N) : ").upper()
        if choice=="Y":
            orders.pop(found_order)
            print("Xóa thành công đơn hàng!!!")
            break
        elif choice == "N":
            print("Hủy thao tác xóa!!!")
            break
        else:
            print("Lựa chọn không hợp lệ!! Hãy nhập lại")    
            
            
def search_order(order):
    if not order:
        print("Danh sách đơn hàng rỗng!!!")
        return
    key_search = input("Nhập mã OD hoặc Tên khách hàng: ").strip()
    found_order =[]
    
    index_order = check_id(order,key_search.upper())
    if index_order is not None:
        found_order.append(order[index_order])
    else:
        for o in order:
            if key_search.lower() in o["full_name"].lower():
                found_order.append(o)
    if not found_order:
        print("Không tìm thấy đơn hàng thỏa mãn")
        return
    print(f"Danh sách đơn hàng thỏa mãn {key_search}")
    display_order(found_order)

def thong_ke(order):
    htlt = 0  # Hỏa tốc liên tỉnh,
    duong_dai = 0
    noi_vung =0
    noi_thanh = 0
    for o in order:
        if o["phan_loai"] == "Hỏa tốc liên tỉnh":
            htlt +=1
        elif o["phan_loai"] == "Đường dài":
            duong_dai+=1
        elif o["phan_loai"] == "Nội vùng":
            noi_vung+=1
        elif o["phan_loai"] == "Nội thành":
            noi_thanh+=1
            
    print("--- THỐNG KÊ PHÂN LOẠI TUYẾN GIAO ---")
    print(f"Hỏa tốc liên tỉnh : {htlt}")
    print(f"Đường dài         : {duong_dai}")
    print(f"Nội vùng          : {noi_vung}")
    print(f"Nội thành         : {noi_thanh}")
    
while True:
    choice = input("""
        ----- QUẢN LÍ ĐƠN HÀNG -----
        1. Hiển thị danh sách đơn hàng        
        2. Tiếp nhận đơn hàng mới     
        3. Cập nhật thông tin giao hàng
        4. Hủy đơn hàng
        5. Tìm kiếm đơn hàng
        6. Thống kê phân loại tuyến giao
        7. Thoát chương trình 
        => Nhập lựa chọn chức năng:  """)
    
    match choice:
        case '1':
            display_order(orders)
        case '2':
            add_order(orders)
        case '3':
            update_order(orders)
        case '4':
            delete_order(orders)
        case '5':
            search_order(orders)
        case '6':
            thong_ke(orders)
        case '7':
            print("Thoát chương trình!!! Hẹn gặp lại")
            break
        case _:
            print("Lựa chọn không hợp lệ!!!")