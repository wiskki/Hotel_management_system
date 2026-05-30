def menus():
    print("-------酒店管理系统-------" ,end="\n")
    print("""
    房间管理：1.查看所有房间 2.筛选指定房间 3.按类型筛选房间 4.房间维护 5.恢复房间可用
    预约管理：6.预定 7.取消订单 8.入住统计 9.退房
    查询管理：10.按顾客查房 11.查酒店运营统计
    系统管理：12.退出系统
""")

rooms = [
    {"room_number": "101", "type": "单人间", "price": 200, "status": "可用","CheckIn":False, "customer_Name": None,"customerPhone":"","bookDays":""},
    {"room_number": "102", "type": "单人间", "price": 200, "status": "可用", "CheckIn":False,"customer_Name": None,"customerPhone":"","bookDays":""},
    {"room_number": "103", "type": "单人间", "price": 200, "status": "可用", "CheckIn":False,"customer_Name": None,"customerPhone":"","bookDays":""},
    {"room_number": "201", "type": "豪华间", "price": 500, "status": "可用", "CheckIn":False,"customer_Name": None,"customerPhone":"","bookDays":""},
    {"room_number": "202", "type": "豪华间", "price": 500, "status": "可用", "CheckIn":False,"customer_Name": None,"customerPhone":"","bookDays":""},
    {"room_number": "203", "type": "豪华间", "price": 500, "status": "可用", "CheckIn":False,"customer_Name": None,"customerPhone":"","bookDays":""},
    {"room_number": "301", "type": "至尊豪华间", "price": 800, "status": "可用", "CheckIn":False,"customer_Name": None,"customerPhone":"","bookDays":""},
    {"room_number": "302", "type": "至尊豪华间", "price": 800, "status": "可用", "CheckIn":False,"customer_Name": None,"customerPhone":"","bookDays":""},
    {"room_number": "303", "type": "至尊豪华间", "price": 800, "status": "可用", "CheckIn":False,"customer_Name": None,"customerPhone":"","bookDays":""},
]

def show_all_rooms():
    print("--------所有房间信息：---------")
    for room in rooms:
        customer = room['customer_Name'] if room['customer_Name'] else "无"   # 修正拼写
        print(f"房间号：{room['room_number']}，类型：{room['type']}，价格：{room['price']}，状态：{room['status']}，顾客：{customer}")

def filter_rooms_by_status(status):
    """根据房间状态筛选并打印房间信息"""
    print(f"--------筛选指定房间（状态：{status}）---------")
    found = False
    for room in rooms:
        if room["status"] == status:
            customer = room['customer_Name'] if room['customer_Name'] else "无"
            print(f"房间号：{room['room_number']}，类型：{room['type']}，价格：{room['price']}，状态：{room['status']}，顾客：{'customer_Name'}")
            found = True
    if not found:
        print(f"没有找到状态为【{status}】的房间。")

def filter_rooms_by_type(type):
    print(f"--------筛选房间类型：{type}---------")
    for room in rooms:
        if room["type"]==type:
            text_CheckIn=""
            if room["CheckIn"] == False:
                text_CheckIn="未入住"
            else:
                text_CheckIn="已入住"
            print(f"房间号：{room['room_number']}，类型：{room['type']}，价格：{room['price']}，状态：{room['status']}，顾客：{'customer_Name'},是否入住{text_CheckIn}")
       
def reset_room(id):
    for room in rooms:
        if room["room_number"]==id:
         room["customer_Name"]==""
         room["customerPhone"]==""
         room["bookDays"]==0
         room["CheckIn"]==False
         room["status"]=="可用"
def book_room(id,customer_Name,customerPhone,bookDays):
    for room in rooms:
        if  room["room_number"]==id:
            room["customer_Name"]=customer_Name
            room["customerPhone"]=customerPhone
            room["bookDays"]=bookDays
            room["status"]="已预定"
            print("预定成功")
            save_massage()
        else:
           print(f"房间 {id} 当前状态为【{room['status']}】，无法预订。")

           

def cancel_order(room_id):
    for room in rooms:
        if room["room_number"] == room_id:
            if room["status"] == "已预定":
                room["customer_Name"] = None
                room["customerPhone"] = ""
                room["bookDays"] = ""
                room["CheckIn"] = False
                room["status"] = "可用"
                print(f"房间 {room_id} 的订单已取消，房间恢复可用。")
                save_massage()
            else:
                print(f"房间 {room_id} 当前状态为【{room['status']}】，无法取消订单。")
            return
    print(f"房间号 {room_id} 不存在，请检查输入。")

import json
DATA_FILE="C:/Users/15462/Desktop/python_study/笔记/system.json"
def load_massage():
    try:
        with open(DATA_FILE, 'r', encoding='utf-8') as f:
            return json.load(f)
    except FileNotFoundError:
        return [
            {"room_number": "101", "type": "单人间", "price": 200, "status": "可用", "CheckIn": False, "customer_Name": None, "customerPhone": "", "bookDays": ""},
            {"room_number": "102", "type": "单人间", "price": 200, "status": "可用", "CheckIn": False, "customer_Name": None, "customerPhone": "", "bookDays": ""},
            {"room_number": "103", "type": "单人间", "price": 200, "status": "可用", "CheckIn": False, "customer_Name": None, "customerPhone": "", "bookDays": ""},
            {"room_number": "201", "type": "豪华间", "price": 500, "status": "可用", "CheckIn": False, "customer_Name": None, "customerPhone": "", "bookDays": ""},
            {"room_number": "202", "type": "豪华间", "price": 500, "status": "可用", "CheckIn": False, "customer_Name": None, "customerPhone": "", "bookDays": ""},
            {"room_number": "203", "type": "豪华间", "price": 500, "status": "可用", "CheckIn": False, "customer_Name": None, "customerPhone": "", "bookDays": ""},
            {"room_number": "301", "type": "至尊豪华间", "price": 800, "status": "可用", "CheckIn": False, "customer_Name": None, "customerPhone": "", "bookDays": ""},
            {"room_number": "302", "type": "至尊豪华间", "price": 800, "status": "可用", "CheckIn": False, "customer_Name": None, "customerPhone": "", "bookDays": ""},
            {"room_number": "303", "type": "至尊豪华间", "price": 800, "status": "可用", "CheckIn": False, "customer_Name": None, "customerPhone": "", "bookDays": ""},
        ]

def save_massage():
    with open(DATA_FILE, 'w', encoding='utf-8') as f:
        json.dump(rooms, f, ensure_ascii=False, indent=4)



while True: 
    menus()
    ch = input("请输入菜单服务编号：")
    if ch == '1':
        show_all_rooms()
    #
    # 
    #     
    if ch == '2':
        print("请选择房间状态：1.可用  2.已预定  3.已入住  4.未清洁")
        num = input("请输入数字(1-4)：")
        status_map = {"1": "可用", "2": "已预定", "3": "已入住", "4": "未清洁"}
        if num in status_map:
            filter_rooms_by_status(status_map[num])
        else:
            print("输入无效，请输入1-4之间的数字。")
    #
    #
    #
    if ch=='3':

        print('"请选择房间类型：1.单人间/2.豪华间/3.至尊豪华间" :')
        num= input("请输入（1-3）：")

        type=""
        if num=="1":
            type="单人间"
        if num=="2":
            type="豪华间"
        if num=="3":
            type="至尊豪华间"
        filter_rooms_by_type(type)
    #
    #
    if ch=='5':
        id=input("请输入房间号")
        reset_room(id)
    if ch=='6':
        id=input("请输入房间号")
        customer_Name=input("请输入姓名：")
        customerPhone=input("请输入手机：")
        bookDays=input("请输入天数：")
        book_room(id,customer_Name,customerPhone,bookDays)
    if ch=='7':
        room_id= input("请输入取消的订单号：")
        cancel_order(room_id)
    if ch == '12':
        break


#