# -*- coding: utf-8 -*-
"""
百度AI地址识别工具 - 结构化提取省/市/区/街道/详细地址/姓名/电话
"""
from aip import AipNlp
import tkinter as tk
from tkinter import ttk, messagebox

# ===================== 替换为你的百度AI密钥 =====================
APP_ID = "122588686"
API_KEY = "c829Ujlp0uNHXJ7fnzJXAbuf"
SECRET_KEY = "ukVYBr2Fo5SCJuNq7xBVju44SIUOJxpR"
# ==============================================================

# 初始化NLP客户端
client = AipNlp(APP_ID, API_KEY, SECRET_KEY)

def recognize_address():
    """地址识别核心函数"""
    input_text = text_input.get(1.0, tk.END).strip()
    if not input_text:
        messagebox.showwarning("提示", "请输入待识别的地址文本！")
        return

    try:
        # 调用百度地址识别接口
        result = client.address(input_text)
        # 清空结果区
        text_result.delete(1.0, tk.END)

        # 结构化输出
        output = "✅ 地址识别结果（结构化）\n"
        output += "="*50 + "\n"
        output += f"原文：{result.get('text', '无')}\n\n"
        output += f"省：{result.get('province', '无')}\n"
        output += f"市：{result.get('city', '无')}\n"
        output += f"区：{result.get('county', '无')}\n"
        output += f"街道：{result.get('town', '无')}\n"
        output += f"详细地址：{result.get('detail', '无')}\n\n"
        output += f"姓名：{result.get('person', '无')}\n"
        output += f"电话：{result.get('phonenum', '无')}\n"

        text_result.insert(tk.END, output)

    except Exception as e:
        messagebox.showerror("错误", f"识别失败：{str(e)}")

# ===================== GUI界面 =====================
root = tk.Tk()
root.title("百度AI地址识别工具")
root.geometry("700x550")

# 输入区域
tk.Label(root, text="输入地址文本（如快递单、收货信息）：", font=("微软雅黑", 12)).place(x=20, y=20)
text_input = tk.Text(root, width=80, height=8)
text_input.place(x=20, y=50)
text_input.insert(tk.END, "广东省东莞市寮步镇文昌路一号 刘梓钦 202335020628")

# 识别按钮
btn_recognize = ttk.Button(root, text="🔍 开始地址识别", command=recognize_address)
btn_recognize.place(x=20, y=180, width=150)

# 结果区域
tk.Label(root, text="识别结果：", font=("微软雅黑", 12)).place(x=20, y=220)
text_result = tk.Text(root, width=80, height=18)
text_result.place(x=20, y=250)

root.mainloop()