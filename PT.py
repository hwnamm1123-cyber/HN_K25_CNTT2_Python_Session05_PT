print('Hệ thống đánh giá sĩ số lơp học')

# nhập sl chi nhánh
total_banche = int(input('Nhập số lượng chi nhánh: '))

# số lợp ở mỗi chi nhánh
class_banch = 2

# duyệt từng chi nhánh
for banch_index in range(1, total_banche + 1):
    print(f'Chi nhánh {banch_index}: ')
    # duyệt từng lớp
    for class_index in range(1, class_banch + 1): 
        # sử dụng while để xử lí các bẫy
        while True:
            students = int(input('Nhập số lượng học viên: '))
            if students >= 0:
                break
            print('Số lượng học viên không hợp lệ, số lượng học viên phải >= 0')

        # sử lí bẫy 2
        if students == 0: 
            print('Lớp vắng toàn bộ')
        elif students >= 20:
            print(f'Chi nhấn {banch_index} lớp học đi đầy đủ')
        else:
            print(f'Chi nhánh {banch_index} Chi nhánh cần được theo dõi nhắc nhở')

        print('Hoàn thành tiến trình')