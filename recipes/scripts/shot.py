import sys,tkinter as tk
sys.path.insert(0,".")
from studio import gui
from PIL import ImageGrab
root=tk.Tk(); root.geometry("1280x800+40+40"); root.attributes("-topmost",True)
v=gui.Review(root); v.pack(fill="both",expand=True); v.character.current(0); v.load(); root.update()
v.entries.selection_set(v.data["entries"][0]["id"]); root.update()
v.text.configure(state="normal"); v.text.delete("1.0","end"); v.text.insert("end","[book passage hidden for this screenshot]"); root.update(); root.after(400,root.quit); root.mainloop()
x,y=root.winfo_rootx(),root.winfo_rooty(); ImageGrab.grab((x,y,x+root.winfo_width(),y+root.winfo_height())).save(sys.argv[1]); print(v.summary.cget("text")); root.destroy()
