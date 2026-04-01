# -*- coding: utf-8 -*-
"""
AI智能地址结构化解析系统
基于百度AI大模型NLP地址识别接口
前端界面显示：学号 + 姓名
"""
from aip import AipNlp
import tkinter as tk
from tkinter import ttk, messagebox

# ===================== 【必须修改】你的百度AI密钥 =====================
APP_ID = "你的APP_ID"
API_KEY = "你的API_KEY"
SECRET_KEY = "你的SECRET_KEY"

# ===================== 【必须修改】你的学号和姓名 =====================
STUDENT_ID = "2026001"  # 改成你的学号
STUDENT_NAME = "张三"    # 改成你的姓名

# ==============================================================
client = AipNlp(APP_ID, API_KEY, SECRET_KEY)

def ai_address_parse():
    text = input_box.get(1.0, tk.END).strip()
    if not text:
        messagebox.showwarning("提示","请输入地址文本")
        return
    try:
        res = client.address(text)
        result_box.delete(1.0, tk.END)
        output = f"""
✅ AI地址解析完成
================================
原文：{res.get('text')}

🏠 省：{res.get('province','无')}
🏙️ 市：{res.get('city','无')}
📮 区：{res.get('county','无')}
🛣️ 街道：{res.get('town','无')}
📍 详细地址：{res.get('detail','无')}

👤 姓名：{res.get('person','无')}
📞 电话：{res.get('phonenum','无')}
"""
        result_box.insert(tk.END, output)
    except Exception as e:
        messagebox.showerror("错误",str(e))

# ===================== GUI界面 =====================
root = tk.Tk()
root.title("AI地址结构化解析系统")
root.geometry("760x620")
root.configure(bg="#f5f5f5")

# 顶部信息栏（显示学号姓名）
top_frame = tk.Frame(root, bg="#4285F4", height=50)
top_frame.pack(fill=tk.X)

info_label = tk.Label(
    top_frame,
    text=f"学号：{STUDENT_ID}    姓名：{STUDENT_NAME}",
    font=("微软雅黑",14,"bold"),
    fg="white", bg="#4285F4"
)
info_label.place(relx=0.5, rely=0.5, anchor=tk.CENTER)

# 输入区域
tk.Label(root, text="输入地址文本（支持姓名+电话+地址）：", font=("微软雅黑",12), bg="#f5f5f4").place(x=20,y=70)
input_box = tk.Text(root, font=("微软雅黑",11), width=90, height=9)
input_box.place(x=20,y=100)
input_box.insert(tk.END,"广东省深圳市南山区科技园 李四 13812345678")

# 解析按钮
parse_btn = ttk.Button(root, text="🚀 AI智能解析地址", command=ai_address_parse)
parse_btn.place(x=20,y=270, width=200)

# 结果区域
tk.Label(root, text="AI解析结果：", font=("微软雅黑",12), bg="#f5f5f4").place(x=20,y=310)
result_box = tk.Text(root, font=("微软雅黑",11), width=90, height=18)
result_box.place(x=20,y=340)

root.mainloop()