import math
print('=' * 100)
print()
print('---Instructions---')
print('Enter numerical value of day of sign on or sign off. (Eg : 1, 25 etc.)')
print('Enter the NUMBER OF THE MONTH of sign on or sign off. (Eg : 9 for september, 1 for january etc.)')
print('Enter the full year of sign on or sign off. (Eg : 2022, 1995 etc.)')
print('Please note that giving incorrect input may result in miscalculations !')
while True :
  e = 0
  print()
  print('=' * 100)
  d1 = int(input('\nEnter the day of sign on : '))
  m1 = int(input('Enter the month of sign on : '))
  y1 = int(input('Enter the year of sign on : '))
  print()
  d2 = int(input('Enter the day of sign off : '))
  m2 = int(input('Enter the day of sign off : '))
  y2 = int(input('Enter the year of sign off : '))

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
      if y2 & 4 != 0 :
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
      if y2 & 4 != 0 :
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
    print()
    print('Sea time is as follows :')
    print('\tNo. of months =', m)
    print('\tNo. of days =', d)
    print()
    print('-' * 100)
    print()

  a = int(input('22 or 16? : '))
  total = (m * a) + ((d / 30) * a)
  total = math.ceil(total)
  print()
  print('Total no. of holidays :', int(total))
  if m2 in [1, 3, 5, 7, 8, 10, 12] :
    total = total + dso - 31
    print((31 - dso), 'days')
  elif m2 in [4, 6, 9, 11] :
    total = total + dso - 30
    print((30 - dso), 'days')
  elif m2 == 2 and y2 % 4 == 0 :
    total = total + dso - 29
    print((29 - dso), 'days')
  elif m2 == 2 and y2 % 4 != 0 :
    total = total + dso - 28
    print((28 - dso), 'days')
  m2 += 1
  m = 0
  while total >= 30 :
    total -= 30
    m2 += 1
    m += 1
  print(m, 'months')
  while m2 > 12 :
    m2 -= 12
    y2 += 1
  print(int(total), 'days')
  print()
  if total == 29 and m2 == 2 and y2 % 4 == 0 :
    print('Return to duty on 01/03/{}'.format(y2))
    print('Leave ends on 29/02/{}'.format(y2))
  elif total == 29 and m2 == 2 and y2 % 4 != 0 :
    print('Return to duty on 02/03/{}'.format(y2))
    print('Leave ends on 01/03/{}'.format(y2))
  elif total == 28 and m2 == 2 and y2 % 4 != 0 :
    print('Return to duty on 01/03/{}'.format(y2))
    print('Leave ends on 28/02/{}'.format(y2))
  else :
    print('Return to duty on {}/{}/{}'.format(int(total + 1), m2, y2))
    if total == 0 :
      m2 -= 1
      if m2 == 0 :
        y2 -= 1
        print('Leave ends on 31/12/{}'.format(y2))
      elif m2 in [1, 3, 5, 7, 8, 10, 12] :
        print('Leave ends on 31/{}/{}'.format(m2, y2))
      elif m2 in [4, 6, 9, 11] :
        print('Leave ends on 30/{}/{}'.format(m2, y2))
    else :
      print('Leave ends on {}/{}/{}'.format(int(total), m2, y2))
  print()
  print('-' * 100)
  print()
  c = input('Continue? (Type N for no...type anything else for yes) : ')
  if c in 'Nn' :
    print()
    print('=' * 100)
    break
