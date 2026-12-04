#Kindly Enter Fullscreen in The noVNC(GUI) Module(second button on top right)

import tkinter as tk

def Caluculate_Fare():
    start = startstation.get()
    stop = stopstation.get()
    card = MetroCard.get()
    offpk = OffPeak.get()
    agecat = category.get()
    if start in stn_Al:
        startline=stn_Al
    else:
        startline = stn_oAl
    if stop in stn_Al:
        stopline=stn_Al
    else:
        stopline = stn_oAl
    if startline is stopline:
        nstops=abs(startline.index(stop) - startline.index(start))
    else:
        nstops = abs(startline.index('Wibyte')-startline.index(start))
        nstops = nstops+abs(stopline.index(stop)- stopline.index('Wibyte'))
    fare = nstops*40
    dct = 0
    dct = 0.1*card*fare
    dct = dct+ 0.5*offpk*(fare-dct)
    fare = fare - dct
    if agecat == 1:
        dct = 0.1*fare
    elif agecat == 2:
        dct = 0
    elif agecat==3:
        dct = 0.15*fare
    fare = fare - dct
    Farelabel.configure(text= "FARE = INR" + str(round(fare,2)))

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
#allstations = stn_Al
#for loop for line
for stn in stn_Al:
    # line and stn name
    if stn != stn_Al[-1]:
        c.create_line(x_s,y_s,x_s+d_stn,y_s,fill = 'DarkOrange')
    c.create_oval(x_s-r_stn,y_s-r_stn,x_s+r_stn,y_s + r_stn, fill = 'DarkOrange')
    c.create_text(x_s,y_s+30,text = stn)
    x_s=x_s+d_stn
stn_oAl=["Mount Natagumo", "Tsuzumi Mansion","Wibyte", "Mount Fujikasane", "Wano Country", "Enies Lobby","Impel Down", "Sabaody Archipelago", "Yasohachi Bridge", "Sendai Colony", "Gojo Estate"]
x_s = 690
y_s = 40
d_stn= 80
r_stn=6
allstations = stn_Al + stn_oAl
#for loop for line
for stn in stn_oAl:
    # line and stn name
    if stn != stn_oAl[-1]:
        c.create_line(x_s,y_s,x_s,y_s+d_stn,fill = 'blue')
    c.create_oval(x_s-r_stn,y_s-r_stn,x_s+r_stn,y_s + r_stn, fill = 'blue')
    c.create_text(x_s+70,y_s,text = stn)
    y_s=y_s+d_stn
allstations.remove('Wibyte')
startstation=tk.StringVar()
stopstation=tk.StringVar()
d_start= tk.OptionMenu(window,startstation,*allstations)
d_start.place(x=50,y=350)
d_stop= tk.OptionMenu(window,stopstation,*allstations)
d_stop.place(x=250,y=350)
MetroCard = tk.IntVar()
c1= tk.Checkbutton(window, text = 'Metro Card Holder', variable = MetroCard, onvalue = 1, offvalue = 0)
c1.place(x = 50 , y = 570)
OffPeak = tk.IntVar()
c2= tk.Checkbutton(window, text = 'Off Peak Hours', variable = OffPeak, onvalue = 1, offvalue = 0)
c2.place(x = 50 , y = 590)
category = tk.IntVar()
    category.set(2)
    r1 = tk.Radiobutton(window, text = 'Student', variable = category, value = 1)
    r1.place(x = 200,  y = 400)
    
    r2 = tk.Radiobutton(window, text = 'Adult', variable = category, value = 2)
    r2.place(x = 250,  y = 400)
    
    r3 = tk.Radiobutton(window, text = 'Senior Citizen', variable = category, value = 3)
    r3.place(x = 300,  y = 400)
button = tk.Button(window, text = 'Caluculate Fare!' ,command = Caluculate_Fare)

button.place(x=400,y=350)

Farelabel=tk.Label(window,text='FARE=',font = ('Helvetica 12 bold'))
Farelabel.place(x=550,y=350)
























tk.mainloop()