from tkinter import *
import Database
import math
win=Tk()
win.title("Ionic Bond")
w = win.winfo_screenwidth()
h = win.winfo_screenheight()
win.configure(background="#55d0e0")
win.attributes("-fullscreen", True)
win.resizable(0,0)
db=Database.ionic_bond()
under={"1":"","2":"₂","3":"₃","4":"₄","5":"₅","6":"₆","7":"₇","8":"₈","9":"₉"}
metals_datas=db.select_metals_eleman()
metals_datas= sorted(metals_datas, key=lambda x: x[0])
not_metals=db.select_not_metals()
ions=db.select_ions()
#funtions
def show():
    lst.delete(0,END)
    global text
    fg = "black"
    lst.config(fg=fg)
    if metal.get() != "0":
        latin_name=""
        for metal_datas in metals_datas:
            if metal_datas[1] == metal.get():
                latin_name=metal_datas[3]
                mass_number_metal=metal_datas[4]
        lbl_element.config(text=f"{metal.get()}\n{latin_name}")
        charge=0
        for metal_datas in metals_datas:
            if metal_datas[1] == metal.get():
                charge=metal_datas[2]
        for not_metal in not_metals:
            metal_charge = abs(charge)
            nonmetal_charge = abs(not_metal[2])
            g = math.gcd(metal_charge, nonmetal_charge)
            metal_count = nonmetal_charge // g
            nonmetal_count = metal_charge // g
            metal_sub = "" if metal_count == 1 else under[str(metal_count)]
            nonmetal_sub = "" if nonmetal_count == 1 else under[str(nonmetal_count)]
            mass_number_not_metal = not_metal[4]
            mass_mol=(int(mass_number_metal))*int(metal_count)+(int(mass_number_not_metal))*int(nonmetal_count)
            text = [metal.get()+metal_sub+not_metal[1]+nonmetal_sub,not_metal[3]+latin_name,mass_mol]
            lst.insert(END, text)
        if metal.get() == "H" or metal.get() == "Mg" or metal.get() == "Al":
            if metal.get() == "Mg":
                text = ["Mg"+under["2"]+"C",'Carbide'+latin_name,60]
            elif metal.get() == "H":
                text = ["CH"+under["4"],'Methane',16]
            else:
                text = ["Al"+under["4"]+"C"+under["3"],'Carbide'+latin_name,144]
            lst.insert(END, text)
        for ion in ions:
            metal_charge = abs(charge)
            nonmetal_charge = abs(ion[2])
            g = math.gcd(metal_charge, nonmetal_charge)
            metal_count = nonmetal_charge // g
            ion_count = metal_charge // g
            metal_sub = "" if metal_count == 1 else under[str(metal_count)]
            ion_sub = "" if ion_count == 1 else under[str(ion_count)]
            mass_number_ion = ion[4]
            mass_mol_ionic = (int(mass_number_metal)) * int(metal_count) + (int(mass_number_ion)) * int(ion_count)
            if (ion_count) >1:
                text = [metal.get() + metal_sub +"(" +ion[1]+")"+  ion_sub, ion[3] + latin_name, mass_mol_ionic]
            else:
                text = [metal.get() + metal_sub +ion[1]+ ion_sub, ion[3] + latin_name, mass_mol_ionic]
            lst.insert(END, text)
def select_ionic(event):
    index=lst.curselection()
    datas=lst.get(index)
    data=""
    for navigation in datas:
        data+=f"{navigation}\n"
    lbl_ionic.config(text=data)
#wigets
lbl_title=Label(win,text="Ionic bond",font=('Consolas', 30),bg="#55d0e0",fg="#F2F999").pack(pady=5)
btn_exit = Button(win, text="r", font=("Wingdings", 18),command=win.destroy, bg="red", fg="white",bd=0, highlightthickness=0).place(relx=1.0, rely=0.0, anchor="ne")
metal=StringVar()
metal.set("0")
metals = []
for q in metals_datas:
    metals.append(q[1])
x = 40
y = 100
for i, m in enumerate(metals):
    rb = Radiobutton(win, text=m, variable=metal, value=m, font=('Consolas', 12),bg="#55d0e0",command=show)
    rb.place(x=x, y=y)
    y += 25
    if (i+1) % 8 == 0:
        x += 60
        y = 100
lbl_element=Label(win,text="",font=('Consolas', 40),bg="#55d0e0")
lbl_element.pack(side=BOTTOM,pady=10)
lst=Listbox(win,font=('Arial', 15),width=45,height=15)
lst.place(x=20,y=320)
sc=Scrollbar(win,command=lst.yview,orient="vertical")
sc.place(x=520,y=320,height=364)
lst.configure(yscrollcommand=sc.set)
lbl_ionic=Label(win,text="",font=('Arial', 40),bg="#55d0e0")
lbl_ionic.place(x=540,y=320)
lst.bind("<<ListboxSelect>>", select_ionic)
win.mainloop()