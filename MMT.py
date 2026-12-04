#Kindly Enter Fullscreen in The noVNC(GUI) Module(second button on top right)

import tkinter as tk

def Caluculate_Fare():
    start = startstation.get()
    stop = stopstation.get()
    startline = stn_Al
    nstops=abs(startline.index(stop) - startline.index(start))
    fare = nstops*40
    Farelabel.configure(text= "FARE = INR" + str(fare)) 
window=tk.Tk()
window.title('Anime City Metro Map')
window.geometry('100x100')
window.configure(bg='Violet')

c=tk.Canvas(window, width = 1500, height = 1000)
c.pack()

stn_Al=['Infinity Castle','Manevolent Shrine','Infinite Void','Gum-Gum Airport','Chimaera Garden','Wibyte','Butterfly Mansion','Soul Society Park','Shibuya Station','Jujutsu High','Swordsmith Village']
x_s = 50
y_s = 200
d_stn= 130
r_stn=6
allstations = stn_Al
#for loop for line
for stn in stn_Al:
    # line and stn name
    if stn != stn_Al[-1]:
        c.create_line(x_s,y_s,x_s+d_stn,y_s,fill = 'DarkOrange')
    c.create_oval(x_s-r_stn,y_s-r_stn,x_s+r_stn,y_s + r_stn, fill = 'DarkOrange')
    c.create_text(x_s,y_s+30,text = stn)
    x_s=x_s+d_stn
stn_oAl=["Mount Natagumo", "Tsuzumi Mansion", "Mount Fujikasane", "Wano Country", "Enies Lobby", "Impel Down","Wibyte", "Sabaody Archipelago", "Yasohachi Bridge", "Sendai Colony", "Gojo Estate"]
x_s = 50
y_s = 200
d_stn= 130
r_stn=6
allstations = stn_Al
#for loop for line
for stn in stn_Al:
    # line and stn name
    if stn != stn_Al[-1]:
        c.create_line(x_s,y_s,x_s+d_stn,y_s,fill = 'DarkOrange')
    c.create_oval(x_s-r_stn,y_s-r_stn,x_s+r_stn,y_s + r_stn, fill = 'DarkOrange')
    c.create_text(x_s,y_s+30,text = stn)
    x_s=x_s+d_stn

startstation=tk.StringVar()
stopstation=tk.StringVar()
d_start= tk.OptionMenu(window,startstation,*allstations)
d_start.place(x=50,y=350)
d_stop= tk.OptionMenu(window,stopstation,*allstations)
d_stop.place(x=250,y=350)

button = tk.Button(window, text = 'Caluculate Fare!' ,command = Caluculate_Fare)

button.place(x=400,y=350)

Farelabel=tk.Label(window,text='FARE=',font = ('Helvetica 12 bold'))
Farelabel.place(x=600,y=350)
























tk.mainloop()