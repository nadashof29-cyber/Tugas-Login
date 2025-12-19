import tkinter as tk
from tkinter import messagebox
master = tk.Tk()
master.title("Program login")
tk.Label(master, text="Username ").grid(row=0)
tk.Label(master, text="Password").grid(row=1)
el = tk.Entry(master)
e2 = tk.Entry(master)
el.grid(row=0, column=1)
e2.grid(row=1, column=1)

def show_data():
    
    usn = str(el.get())
    if usn.isdigit():
        messagebox.showerror('Kesalahan input ', 'harap masukkan huruf')
    
    try:
        pss = int(e2.get())
    except ValueError:
        messagebox.showerror("Kesalahan input", "Harap masukkan angka")
    
    if usn == "Nada" and pss == 12345 :
        messagebox.showinfo("berhasil", "Login berhasil")
    else:
        messagebox.showinfo("gagal", "Login gagal")
        
bt_show = tk.Button(master, text='log in', command=show_data)
bt_show.grid(row=3, column=0, sticky=tk.W, pady=4)

tk.mainloop()


