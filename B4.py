max_attemps = 5
status = False
corect_num = 3636
for i in range (1, 6):
    input_num = int(input(f"Lượt đoán {i}:"))
    if input_num < corect_num:
        print("[!] Goi y: So cua bạn nho hon so may ma!")
    elif input_num > corect_num:
        print("[!] Goi y: So cua ban lon hon so may man!")
    else:
        print("Chuc mung ! Ban da doan chinh xac so may man")
        status = True 
        break

if status == True :
    print('Chúc mừng! bạn đã đoán chính xác mã số may mắn')
else :
    print('Bạn đã hết lượt rùi huhu stupid then next')

print('Trò chơi kết thúc')