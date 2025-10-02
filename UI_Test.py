from tkinter import *

def calculate() :
    d1 = int(dsi_entry.get())
    m1 = int(msi_entry.get())
    y1 = int(ysi_entry.get())
    d2 = int(dso_entry.get())
    m2 = int(mso_entry.get())
    y2 = int(yso_entry.get())
    a = int(type_entry.get())
    e = 0
    if d1 != None and m1 != None and y1 != None and d2 != None and m2 != None and y2 != None and a in [30, 22, 16]:
      m_31 = [1, 3, 5, 7, 8, 10, 12]
      m_30 = [4, 6, 9, 11]
      m_28 = [2]

      if y1 > y2 :
        print('Invalid input !')
        e += 1

      elif y1 == y2 :
        if m1 > 12 or m1 < 1 or m2 > 12 or m2 < 1 or m1 > m2:
          print('Invalid input !')
          e += 1

        if m1 == m2 :
          if d1 > d2 :
            print('Invalid input !')
            e += 1

        if m1 in m_31 :
          dsi = 32 - d1
          if dsi > 31 or dsi < 1 :
            print('Invalid input !')
            e += 1
        elif m1 in m_30 :
          dsi = 31 - d1
          if dsi > 30 or dsi < 1 :
            print('Invalid input !')
            e += 1
        elif m1 in m_28 :
          if y1 % 4 != 0 :
            dsi = 29 - d1
            if dsi > 28 or dsi < 1 :
              print('Invalid input !')
              e += 1
          elif y1 % 4 == 0 :
            dsi = 30 - d1
            if dsi > 29 or dsi < 1 :
              print('Invalid input !')
              e += 1

        if m2 in m_31 :
          dso = d2
          if dso > 31 or dso < 1 :
            print('Invalid input !')
            e += 1
        elif m2 in m_30 :
          dso = d2
          if dso > 30 or dso < 1 :
            print('Invalid input !')
            e += 1
        elif m2 in m_28 :
          if y2 % 4 != 0 :
            dso = d2
            if dso > 28 or dso < 1 :
              print('Invalid input !')
              e += 1
          elif y2 % 4 == 0 :
            dso = d2
            if dso > 29 or dso < 1 :
              print('Invalid input !')
              e += 1

        m = (m2 - m1) - 1
        if (dsi == 31 and m1 in m_31) or (dsi == 30 and m1 in m_31) or (dsi == 30 and m1 in m_30) or (dsi == 29 and m1 == 2 and y1 % 4 == 0) or (dsi == 28 and m1 == 2 and y1 % 4 != 0) :
          m += 1
          dsi = 0
        if (dso == 31 and m2 in m_31) or (dso == 30 and m2 in m_31) or (dso == 30 and m2 in m_30) or (dso == 29 and m2 == 2 and y2 % 4 == 0) or (dso == 28 and m2 == 2 and y2 % 4 != 0) :
          m += 1
          dso = 0
        d = dsi + dso
        while d >= 30 :
          d = d - 30
          m += 1

        if m1 == m2 :
          d -= 1

      elif y1 < y2 :
        if m1 > 12 or m1 < 1 or m2 > 12 or m2 < 1:
          print('Invalid input !')
          e += 1

        if m1 in m_31 :
          dsi = 32 - d1
          if dsi > 31 or dsi < 1 :
            print('Invalid input !')
            e += 1
        elif m1 in m_30 :
          dsi = 31 - d1
          if dsi > 30 or dsi < 1 :
            print('Invalid input !')
            e += 1
        elif m1 in m_28 :
          if y1 % 4 != 0 :
            dsi = 29 - d1
            if dsi > 28 or dsi < 1 :
              print('Invalid input !')
              e += 1
          elif y1 % 4 == 0 :
            dsi = 30 - d1
            if dsi > 29 or dsi < 1 :
              print('Invalid input !')
              e += 1

        if m2 in m_31 :
          dso = d2
          if dso > 31 or dso < 1 :
            print('Invalid input !')
            e += 1
        elif m2 in m_30 :
          dso = d2
          if dso > 30 or dso < 1 :
            print('Invalid input !')
            e += 1
        elif m2 in m_28 :
          if y2 % 4 != 0 :
            dso = d2
            if dso > 28 or dso < 1 :
              print('Invalid input !')
              e += 1
          elif y2 % 4 == 0 :
            dso = d2
            if dso > 29 or dso < 1 :
              print('Invalid input !')
              e += 1

        m3 = m2 + ((y2 - y1) * 12)
        m = (m3 - m1) - 1
        if (dsi == 31 and m1 in m_31) or (dsi == 30 and m1 in m_31) or (dsi == 30 and m1 in m_30) or (dsi == 29 and m1 == 2 and y1 % 4 == 0) or (dsi == 28 and m1 == 2 and y1 % 4 != 0) :
          m += 1
          dsi = 0
        if (dso == 31 and m2 in m_31) or (dso == 30 and m2 in m_31) or (dso == 30 and m2 in m_30) or (dso == 29 and m2 == 2 and y2 % 4 == 0) or (dso == 28 and m2 == 2 and y2 % 4 != 0) :
          m += 1
          dso = 0
        d = dsi + dso
        while d >= 30 :
          d = d - 30
          m += 1

      if e == 0 :
        mlabel.configure(text = 'No. of months : ' + str(m))
        dlabel.configure(text = 'No. of days : ' + str(d))

        total = (m * a) + ((d / 30) * a)
        total = round(total)
        initial_total = total

        mainhlabel.configure(text = 'Total no. of holidays : ' + str(total))

        if m2 in [1, 3, 5, 7, 8, 10, 12]:
          if total+dso>31:
            total = total + dso - 31
            hd1.configure(text = str(31 - dso) + ' days')
          else:
            hd1.configure(text = str(total) + ' days')
            total += dso
        elif m2 in [4, 6, 9, 11] :
          if total+dso>30:
            total = total + dso - 30
            hd1.configure(text = str(30 - dso) + ' days')
          else:
            hd1.configure(text = str(total) + ' days')
            total += dso
        elif m2 == 2 and y2 % 4 == 0 :
          if total+dso>29:
            total = total + dso - 29
            hd1.configure(text = str(29 - dso) + ' days')
          else:
            hd1.configure(text = str(total) + ' days')
            total += dso
        elif m2 == 2 and y2 % 4 != 0 :
          if total+dso>28:
            total = total + dso - 28
            hd1.configure(text = str(28 - dso) + ' days')
          else:
            hd1.configure(text = str(total) + ' days')
            total += dso
        if total<=initial_total:
          m2 += 1
        m = 0
        while total >= 30 :
          total -= 30
          m2 += 1
          m += 1
        hm2.configure(text = str(m) + ' months')
        while m2 > 12 :
          m2 -= 12
          y2 += 1
        hd2.configure(text = str(total) + ' days') if total<=initial_total else hd2.configure(text = str(0) + ' days')

        if total == 29 and m2 == 2 and y2 % 4 == 0 :
          a1.configure(text = 'Return to duty on 01/03/{}'.format(y2))
          a2.configure(text = 'Leave ends on 29/02/{}'.format(y2))
        elif total == 29 and m2 == 2 and y2 % 4 != 0 :
          a1.configure(text = 'Return to duty on 02/03/{}'.format(y2))
          a2.configure(text = 'Leave ends on 01/03/{}'.format(y2))
        elif total == 28 and m2 == 2 and y2 % 4 != 0 :
          a1.configure(text = 'Return to duty on 01/03/{}'.format(y2))
          a2.configure(text = 'Leave ends on 28/02/{}'.format(y2))
        else :
          a1.configure(text = 'Return to duty on {}/{}/{}'.format(int(total + 1), m2, y2))
          if total == 0 :
            m2 -= 1
            if m2 == 0 :
              y2 -= 1
              a2.configure(text = 'Leave ends on 31/12/{}'.format(y2))
            elif m2 in [1, 3, 5, 7, 8, 10, 12] :
              a2.configure(text = 'Leave ends on 31/{}/{}'.format(m2, y2))
            elif m2 in [4, 6, 9, 11] :
              a2.configure(text = 'Leave ends on 30/{}/{}'.format(m2, y2))
            elif m2 == 2 and y2 % 4 == 0 :
              a2.configure(text = 'Leave ends on 29/02/{}'.format(y2))
            elif m2 == 2 and y2 % 4 != 0 :
              a2.configure(text = 'Leave ends on 28/02/{}'.format(y2))
          else :
            a2.configure(text = 'Leave ends on {}/{}/{}'.format(int(total), m2, y2))



window = Tk()
window.title('Seatime Calculator')
window.geometry('1000x800')
window.resizable(True, True)

instructions = Label(window, text = 'PLEASE DO NOT ENTER FALSE VALUES AS IT MIGHT GIVE UNWANTED RESULTS AND ERRORS', font = ('Calibri', 14))
instructions.grid(column = 0, row = 0)

dsi_label = Label(window, text = 'Enter numerical value of day of sign on. (Eg : 1, 25 etc.) : ')
dsi_label.place(x = 100, y = 50)
dsi_entry = Entry(window)
dsi_entry.place(x = 800, y = 50)

msi_label = Label(window, text = 'Enter the NUMBER OF THE MONTH of sign on. (Eg : 9 for september, 1 for january etc.) : ')
msi_label.place(x = 100, y = 70)
msi_entry = Entry(window)
msi_entry.place(x = 800, y = 70)

ysi_label = Label(window, text = 'Enter the full year of sign on. (Eg : 2022, 1995 etc.) : ')
ysi_label.place(x = 100, y = 90)
ysi_entry = Entry(window)
ysi_entry.place(x = 800, y = 90)

dso_label = Label(window, text = 'Enter numerical value of day of sign off. (Eg : 1, 25 etc.) : ')
dso_label.place(x = 100, y = 150)
dso_entry = Entry(window)
dso_entry.place(x = 800, y = 150)

mso_label = Label(window, text = 'Enter the NUMBER OF THE MONTH of sign off. (Eg : 9 for september, 1 for january etc.) : ')
mso_label.place(x = 100, y = 170)
mso_entry = Entry(window)
mso_entry.place(x = 800, y = 170)

yso_label = Label(window, text = 'Enter the full year of sign off. (Eg : 2022, 1995 etc.) : ')
yso_label.place(x = 100, y = 190)
yso_entry = Entry(window)
yso_entry.place(x = 800, y = 190)

type_label = Label(window, text = '30 or 22 or 16? (For calculating no. of holidays) : ')
type_label.place(x = 100, y = 250)
type_entry = Entry(window)
type_entry.place(x = 800, y = 250)

cal_button = Button(window, text = '---Calculate seatime and vacation time---', bg = 'white', fg = 'red', command = calculate)
cal_button.place(x = 450, y = 300)

l1 = Label(window, text = '=' * 187)
l1.place(x = 0, y = 350)

mainlabel = Label(window, text = 'Seatime is as follows :', font = ('Calibri', 15))
mainlabel.place(x = 300, y = 390)

mlabel = Label(window, text = 'No. of months : ', font = ('Calibri bold', 14))
mlabel.place(x = 350, y = 430)

dlabel = Label(window, text = 'No. of days : ', font = ('Calibri bold', 14))
dlabel.place(x = 350, y = 470)

l2 = Label(window, text = '-' * 300)
l2.place(x = 0, y = 510)

mainhlabel = Label(window, text = 'Total no. of holidays : ', font = ('Calibri bold', 14))
mainhlabel.place(x = 300, y = 550)

hd1 = Label(window, text = '', font = ('Calibri bold', 14))
hd1.place(x = 350, y = 590)

hm2 = Label(window, text = '', font = ('Calibri bold', 14))
hm2.place(x = 350, y = 615)

hd2 = Label(window, text = '', font = ('Calibri bold', 14))
hd2.place(x = 350, y = 640)

a1 = Label(window, text = '', font = ('Calibri bold', 14))
a1.place(x = 300, y = 680)

a2 = Label(window, text = '', font = ('Calibri bold', 14))
a2.place(x = 300, y = 710)

l3 = Label(window, text = '=' * 187)
l3.place(x = 0, y = 750)

window.mainloop()