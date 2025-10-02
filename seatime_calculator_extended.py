import math
while True :
  print('=' * 100)
  x = input('Enter sign-off date (dd/mm/yyyy) : ')
  dso = int(x[: 2])
  mso = int(x[3 : 5])
  yso = int(x[6 :])
  months = int(input('Enter no. of months : '))
  days = int(input('Enter no of days : '))
  a = int(input('22 or 16? : '))
  print('-' * 100)
  total = (months * a) + ((days / 30) * a)
  total = math.ceil(total)
  print('Total no. of holidays :', int(total))
  if mso in [1, 3, 5, 7, 8, 10, 12] :
    total = total + dso - 31
    print((31 - dso), 'days')
  elif mso in [4, 6, 9, 11] :
    total = total + dso - 30
    print((30 - dso), 'days')
  elif mso == 2 and yso % 4 == 0 :
    total = total + dso - 29
    print((29 - dso), 'days')
  elif mso == 2 and yso % 4 != 0 :
    total = total + dso - 28
    print((28 - dso), 'days')
  mso += 1
  m = 0
  while total >= 30 :
    total -= 30
    mso += 1
    m += 1
  print(m, 'months')
  while mso > 12 :
    mso -= 12
    yso += 1
  print(int(total), 'days')
  if total == 29 and mso == 2 and yso % 4 == 0 :
    print('Return to duty on 01/03/{}'.format(yso))
    print('Leave ends on 29/02/{}'.format(yso))
  elif total == 29 and mso == 2 and yso % 4 != 0 :
    print('Return to duty on 02/03/{}'.format(yso))
    print('Leave ends on 01/03/{}'.format(yso))
  elif total == 28 and mso == 2 and yso % 4 != 0 :
    print('Return to duty on 01/03/{}'.format(yso))
    print('Leave ends on 28/02/{}'.format(yso))
  else :
    print('Return to duty on {}/{}/{}'.format(int(total + 1), mso, yso))
    if total == 0 :
      mso -= 1
      if mso == 0 :
        yso -= 1
        print('Leave ends on 31/12/{}'.format(yso))
      elif mso in [1, 3, 5, 7, 8, 10, 12] :
        print('Leave ends on 31/{}/{}'.format(mso, yso))
      elif mso in [4, 6, 9, 11] :
        print('Leave ends on 30/{}/{}'.format(mso, yso))
    else :
      print('Leave ends on {}/{}/{}'.format(int(total), mso, yso))

  print('-' * 100)
  c = input('Continue? (y/n) : ')
  if c in 'Nn' :
    break