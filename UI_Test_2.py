from tkinter import *



def calculate() :
    d1 = int(dsi_entry.get())
    m1 = int(msi_entry.get())
    y1 = int(ysi_entry.get())
    d2 = int(dso_entry.get())
    m2 = int(mso_entry.get())
    y2 = int(yso_entry.get())
    nd = int(ndsi_entry.get())
    nm = int(nmsi_entry.get())
    ny = int(nysi_entry.get())
    t = int(type_entry.get())
    e = 0
    if d1 != None and m1 != None and y1 != None and d2 != None and m2 != None and y2 != None and nd != None and nm != None and ny != None and t in [7, 8]:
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

        if m<t:
            m_left = t - m - 1
            d_left = 30 - d
            if d_left>=30:
              d_left -= 30
              m_left += 1

            mainhlabel.configure(text = 'Seatime required until next increment : ' + str(m_left) + ' months and ' + str(d_left) + ' days')

            if nd+d_left<31 and nm in [1, 3, 5, 7, 8, 10, 12]:
              m_left -= 1
              d_left += 30
            elif nd+d_left<30 and nm in [4, 6, 9, 11]:
              m_left -= 1
              d_left += 30
            elif nd+d_left<28 and nm==2 and ny%4!=0:
              m_left -= 1
              d_left += 30
            elif nd+d_left<29 and nm==2 and ny%4==0:
              m_left -= 1
              d_left += 30

            nd += d_left
            if nd>31 and nm in [1, 3, 5, 7, 8, 10, 12]:
              nm += 1
              nd -= 31
            elif nd>30 and nm in [4, 6, 9, 11]:
              nm += 1
              nd -= 30
            elif nd>28 and nm==2 and ny%4!=0:
              nm += 1
              nd -= 28
            elif nd>29 and nm==2 and ny%4==0:
              nm += 1
              nd -= 29
            nm += m_left
            while nm > 12 :
                nm -= 12
                ny += 1

            a2.configure(text = f'Next increment (actual) on {nd}/{nm}/{ny}')

            if nd>15:
              nm += 1
            while nm > 12 :
                nm -= 12
                ny += 1

            a1.configure(text = f'Next increment on 01/{nm}/{ny}')
            





window = Tk()
window.title('Seatime Calculator (for wage increment)')
window.geometry('1000x800')
window.resizable(True, True)

instructions = Label(window, text = 'PLEASE DO NOT ENTER FALSE VALUES AS IT MIGHT GIVE UNWANTED RESULTS AND ERRORS', font = ('Calibri', 14))
instructions.grid(column = 0, row = 0)

dsi_label = Label(window, text = 'Enter numerical value of day of last increment. (Eg : 1, 25 etc.) : ')
dsi_label.place(x = 100, y = 50)
dsi_entry = Entry(window)
dsi_entry.place(x = 800, y = 50)

msi_label = Label(window, text = 'Enter the NUMBER OF THE MONTH of last increment. (Eg : 9 for september, 1 for january etc.) : ')
msi_label.place(x = 100, y = 70)
msi_entry = Entry(window)
msi_entry.place(x = 800, y = 70)

ysi_label = Label(window, text = 'Enter the full year of of last increment. (Eg : 2022, 1995 etc.) : ')
ysi_label.place(x = 100, y = 90)
ysi_entry = Entry(window)
ysi_entry.place(x = 800, y = 90)

dso_label = Label(window, text = 'Enter numerical value of day of last sign off. (Eg : 1, 25 etc.) : ')
dso_label.place(x = 100, y = 150)
dso_entry = Entry(window)
dso_entry.place(x = 800, y = 150)

mso_label = Label(window, text = 'Enter the NUMBER OF THE MONTH of last sign off. (Eg : 9 for september, 1 for january etc.) : ')
mso_label.place(x = 100, y = 170)
mso_entry = Entry(window)
mso_entry.place(x = 800, y = 170)

yso_label = Label(window, text = 'Enter the full year of last sign off. (Eg : 2022, 1995 etc.) : ')
yso_label.place(x = 100, y = 190)
yso_entry = Entry(window)
yso_entry.place(x = 800, y = 190)

type_label = Label(window, text = 'Rate of increment in months (7 or 8) : ')
type_label.place(x = 100, y = 230)
type_entry = Entry(window)
type_entry.place(x = 800, y = 230)

ndsi_label = Label(window, text = 'Enter numerical value of day of next sign on. (Eg : 1, 25 etc.) : ')
ndsi_label.place(x = 100, y = 270)
ndsi_entry = Entry(window)
ndsi_entry.place(x = 800, y = 270)

nmsi_label = Label(window, text = 'Enter the NUMBER OF THE MONTH of sign on. (Eg : 9 for september, 1 for january etc.) : ')
nmsi_label.place(x = 100, y = 290)
nmsi_entry = Entry(window)
nmsi_entry.place(x = 800, y = 290)

nysi_label = Label(window, text = 'Enter the full year of sign on. (Eg : 2022, 1995 etc.) : ')
nysi_label.place(x = 100, y = 310)
nysi_entry = Entry(window)
nysi_entry.place(x = 800, y = 310)

cal_button = Button(window, text = '---Calculate next increment date---', bg = 'white', fg = 'red', command = calculate)
cal_button.place(x = 450, y = 360)

l1 = Label(window, text = '=' * 187)
l1.place(x = 0, y = 410)

mainlabel = Label(window, text = 'Previous Seatime is as follows :', font = ('Calibri', 15))
mainlabel.place(x = 300, y = 430)

mlabel = Label(window, text = 'No. of months : ', font = ('Calibri bold', 14))
mlabel.place(x = 350, y = 470)

dlabel = Label(window, text = 'No. of days : ', font = ('Calibri bold', 14))
dlabel.place(x = 350, y = 510)

l2 = Label(window, text = '-' * 300)
l2.place(x = 0, y = 550)

mainhlabel = Label(window, text = 'Seatime required until next increment : ', font = ('Calibri bold', 14))
mainhlabel.place(x = 300, y = 590)

a1 = Label(window, text = '', font = ('Calibri bold', 14))
a1.place(x = 300, y = 630)

a2 = Label(window, text = '', font = ('Calibri bold', 14))
a2.place(x = 300, y = 670)

l3 = Label(window, text = '=' * 187)
l3.place(x = 0, y = 710)

window.mainloop()