

current_description = ""
current_keywords = []
discount_codes = []



def normalize_shop_name(name):
    name = name.strip().lower()
    name = "-".join(name.split())

    if not name.startswith("shop-"):
        name = "shop-" + name

    return name



def is_valid_discount(code):
    code = code.strip()

    if code == "":
        return False, "Mã không được rỗng"

    if " " in code:
        return False, "Không được chứa khoảng trắng"

    if not (6 <= len(code) <= 12):
        return False, "Độ dài từ 6-12 ký tự"

    if not code.isupper():
        return False, "Phải viết hoa toàn bộ"

    if not code.isalnum():
        return False, "Chỉ gồm chữ và số"

    if not code.startswith("SALE"):
        return False, "Phải bắt đầu bằng SALE"

    return True, "Hợp lệ"


def show_menu():
    print("\n===== MENU =====")
    print("1. Nhập sản phẩm & thống kê")
    print("2. Chuẩn hóa tên shop")
    print("3. Kiểm tra mã giảm giá")
    print("4. Tìm & thay thế từ khóa")
    print("5. Thoát")



while True:
    show_menu()

    choice_input = input("Chọn chức năng: ")

    # validate số
    if not choice_input.isdigit():
        print("Lựa chọn không hợp lệ")
        continue

    choice = int(choice_input)

    if choice < 1 or choice > 5:
        print("Chọn từ 1 đến 5")
        continue


    if choice == 1:
        shop_name = input("Tên shop: ")
        product_name = input("Tên sản phẩm: ")
        description = input("Mô tả: ")
        category = input("Danh mục: ")
        keywords = input("Keywords (cách nhau bởi ,): ")

        if shop_name.strip() == "":
            print("Tên shop không được bỏ trống")
            continue

        if description.strip() == "":
            print("Mô tả sản phẩm không được rỗng")
            continue

    
        shop_clean = shop_name.strip()
        product_clean = product_name.strip().title()
        description_clean = description.strip()
        category_clean = category.strip().lower()

        current_description = description_clean

        keyword_list = [k.strip() for k in keywords.split(",") if k.strip() != ""]
        current_keywords = keyword_list

        
        print("\n--- KẾT QUẢ ---")
        print("Shop:", shop_clean)
        print("Product:", product_clean)
        print("Description:", description_clean)
        print("Độ dài:", len(description_clean))
        print("Category:", category_clean)
        print("Keywords:", keyword_list)
        print("Số keyword:", len(keyword_list))
        print("Lower:", description_clean.lower())
        print("Upper:", description_clean.upper())

    
    elif choice == 2:
        shop_name = input("Nhập tên shop: ")

        if shop_name.strip() == "":
            print("Tên shop không được bỏ trống")
            continue

        normalized = normalize_shop_name(shop_name)

        print("Ban đầu:", shop_name)
        print("Chuẩn hóa:", normalized)

    elif choice == 3:
        code = input("Nhập mã giảm giá: ")

        valid, message = is_valid_discount(code)

        if valid:
            print("Mã hợp lệ")
            discount_codes.append(code)
            print("Danh sách mã:", discount_codes)
        else:
            print("Không hợp lệ:", message)


    elif choice == 4:
        if current_description == "":
            print("Chưa có mô tả")
            continue

        keyword = input("Từ khóa cần tìm: ")
        replace_word = input("Từ thay thế: ")

        if keyword in current_description:
            count = current_description.count(keyword)
            new_desc = current_description.replace(keyword, replace_word)

            print("Số lần xuất hiện:", count)
            print("Sau thay thế:", new_desc)

            current_description = new_desc
        else:
            print("Không tìm thấy từ khóa")

    
    elif choice == 5:
        print("Thoát chương trình")
        break