product_list = [
    {
        "product_id": "SP001",
        "product_name": "Áo polo nam",
        "price": 299000,
        "quantity": 20,
        "sold": 5
    },
    {
        "product_id": "SP002",
        "product_name": "Quần kaki nam",
        "price": 399000,
        "quantity": 8,
        "sold": 3
    },
    {
        "product_id": "SP003",
        "product_name": "Váy công sở nữ",
        "price": 459000,
        "quantity": 3,
        "sold": 7
    }
]

while True:
    print("===== HỆ THỐNG VẬN HÀNH CỬA HÀNG YODY =====")
    print("1. Hiển thị danh sách sản phẩm và cảnh báo tồn kho")
    print("2. Bán sản phẩm cho khách hàng")
    print("3. Nhập thêm hàng vào kho")
    print("4. Xem báo cáo doanh thu")
    print("5. Thoát chương trình")
    print("===========================================")
    choice = input("Nhập lựa chọn của bạn: ")

    match choice:
        case "1":
            if (len(product_list) == 0):
                print("Danh sách sản phẩm trống")
                break
            
            print("Danh sách sản phẩm hiện tại:")

            for index,product in enumerate(product_list, start=1):
                if (product.get('quantity') == 0):
                    product["status"] = "Hết hàng"
                elif (product.get('quantity') <= 5):
                    product["status"] = "Sắp hết hàng"
                else:
                    product["status"] = "Còn hàng"

                print(f"{index}. Mã SP: {product.get('product_id')} | Tên: {product.get('product_name')} | Giá: {product.get('price')} | Tồn kho: {product.get('quantity')} | Đã bán: {product.get('sold')} | Trạng thái: {product.get('status')}")
        case "2":
            buy_id = input("Nhập mã sản phẩm khách mua: ").strip().upper()
            quantity_purchased = int(input("Nhập số lượng khách mua: "))

            found = False


            for product in product_list:
                if(product.get('product_id') == buy_id):

                    found = True

                    while quantity_purchased <= 0 or quantity_purchased > product.get('quantity'):
                        print(f"\nSố lượng mua không hợp lệ (1 -> {product.get('quantity')})")
                        quantity_purchased = int(input("Nhập số lượng khách mua: "))

                    product['quantity'] -= quantity_purchased
                    product['sold'] += quantity_purchased

                    payment_amount = product.get('price') * quantity_purchased

                    print("\nBán hàng thành công!")
                    print(f"Số tiền khách cần thanh toán: {payment_amount:,} VND")

                    break

            if (found == False):
                print("\nKhông có mã sản phẩm trong danh sách!\n")
        case "3":
            new_product_id = input("Nhập mã sản phẩm cần nhập thêm: ").strip().upper()

            found = False
            
            while True:
                new_quantity = int(input("Nhập số lượng nhập thêm: "))

                if (new_quantity > 0):
                    break

                print("Số lượng phải > 0")

            for product in product_list:
                if (product.get('product_id') == new_product_id):

                    found = True

                    product["quantity"] += new_quantity

                    print("\nĐã thêm số lượng thành công\n")

                    break

            if (found == False):
                print("\nKhông có mã sản phẩm trong danh sách!\n")

        case "4":
            total_revenue = 0
            total_sold = 0
            best_seller = None

            print("===== BÁO CÁO DOANH THU CỬA HÀNG YODY =====")
            for index, product in enumerate(product_list, start=1):

                revenue = product.get('price') * product.get('sold')

                print(f"{index}. {product.get('product_name')} | Đã bán: {product.get('sold')} | Doanh thu: {revenue}")

                total_revenue += revenue
                total_sold = product.get('sold')

                if best_seller is None or product["sold"] > best_seller["sold"]:
                    best_seller = product

            if total_sold == 0:
                print("Chưa có doanh thu phát sinh.")
            else:
                print(f"\nTổng doanh thu: {total_revenue}")
                print(f"Sản phẩm bán chạy nhất: {best_seller.get('product_name')}\n")
        case "5":
            print("Thoát chương trình")
            break
        case _:
            print("Lỗi: Lựa chọn không hợp lệ")