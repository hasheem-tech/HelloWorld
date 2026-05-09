import tkinter as tk
print("Hello World")
root = tk.Tk()
root.title("Hello World")
label = tk.Label(root, text="Hello World!")
label.pack(padx=100, pady=5)
size_scale = tk.Scale(root, from_=1, to=50, orient=tk.HORIZONTAL, label="Font Size:")
size_scale.pack()

def Change_Size():
    font_size = size_scale.get()
    label.config(font=("Arial", font_size))

tk.Button(root, text="Change Font Size", command=Change_Size).pack()

font_styles = {
    "1": "Arial",
    "2": "Times New Roman",
    "3": "Courier New",
    "4": "Verdana",
    "5": "Helvetica",
    "6": "Comic Sans MS",
    "7": "Georgia",
    "8": "Impact",
    "9": "Trebuchet MS",
    "10":"Lucida Console"
}


def Change_style(value):
    label.config(font=(font_styles.get(value), size_scale.get()))
font_scale = tk.Scale(root, from_=1, to=10, orient=tk.HORIZONTAL, label="Change Font Style", command=Change_style)
font_scale.pack()
root.mainloop()