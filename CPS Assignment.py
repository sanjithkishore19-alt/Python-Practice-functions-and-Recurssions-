#Question 1
'''def ops(a,b,c):
    if a>b and a>c:
        print('The maximum among the three is:',end='')
        return a
    elif b>a and b>c:
        print('The maximum among the three is:',end='')
        return b
    else:
        print('The maximum among the three is:',end='')
        return c
a=int(input('Enter the number 1:'))
b=int(input('Enter the number 2:'))
c=int(input('Enter the number 3:'))
print(ops(a,b,c))'''
#Question 2
'''def ops(a):
    c=0
    for i in a:
        c+=i
    print('The sum of all elements in the list is:',end='')
    return c
n=int(input('Enter how many elements should be present:'))
l=[]
for i in range(1,n+1):
    a=int(input('Enter the elements:'))
    l.append(i)
print(ops(l))'''
#Question 3
'''def ops(a,b,c):
        if a>b and a<c:
            print('The number lies between the range!!',end='')
            return a
a=int(input('Enter the number:'))
b=int(input('Enter the left limit:'))
c=int(input('Enter the right limit:'))
print(ops(a,b,c))'''
#Question 4
'''def ops(a):
    return a[::-1]
a=input('Enter the String:')
print(ops(a))'''
#Question 5
'''def ops(a):
    b=c=0
    for i in a:
        if i in 'QWERTYUIOPASDFGHJKLZXCVBNM':
            b+=1
        if i in 'qwertyuiopasdfghjklzxcvbnm':
            c+=1
    print(f'The count of upper case letters in the string is {b}')
    print(f'The count of lower case letters in the string is {c}')
a=input('Enter the String:')
ops(a)'''
#Question 6
'''def ops(a):
    b=a.split()
    l=[]
    d={}
    for i in range(len(b)):
        c=b.count(b[i])
        l.append(c)
        for j in l:
            d[b[i]]=j
    return d
a=input('Enter the string:')
print(ops(a))'''
#Question 7
'''def ops(a):
    s=set()
    for i in a:
        s.add(i)
        b=list(s)
    return b
n=int(input('Enter the number of elements to be present inside the list:'))
l=[]
for i in range(n):
    a=int(input('Enter the elements:'))
    l.append(a)
print(ops(l))'''
#Question 8
'''def ops(a):
    if a>0:
        l=[]
        c=0
        for i in range(1,a+1):
            if a%i==0:
                l.append(i)
        for j in l:
            c+=j
        if c/2==a:
            return 'It is a Perfect number'
        else:
            return 'It is not a Perfect number'
a=int(input('Enter the number to be checked:'))
print(ops(a))'''
#Question 9
''''def ops(a):
    b=a.split()
    c=''
    for j in b:
        c+=j
    f=c[::-1]
    if f == c:
        return('Its a Palindrome')
    else:
        return('Its not a Palindrome')
a=input('Enter a string:')
print(ops(a))'''
#Question 10
'''def ops(a):
    if a <= 0:
        return
    b = [] 
    c = 0 
    while c < a:
        d = [] 
        d = d + [1]
        if c > 0:
            e = b[c - 1] 
            f = c - 1
            g = 0 
            while g < f:
                h = e[g] + e[g + 1] 
                d = d + [h]
                g = g + 1
            d = d + [1]
        b = b + [d]
        k = "" 
        l = 0 
        m = 0 

        while l <= c:
            r = str(d[l])
            k = k + r
            s = 0 
            t = r 
            while t:
                t = t[1:]
                s = s + 1
            m = m + s
            if l < c:
                k = k + " "
                m = m + 1 
            l = l + 1
        M = 50 
        u = M - m
        p = 0
        q = 0
        while q <= u:
            p = q
            q = q+2
        v = "" 
        w = 0
        while w < p:
            v = v + " "
            w = w + 1
        print(v + k)
        c = c + 1
n=int(input('Enter the number of rows:'))
print(ops(n))'''
#Question 11
'''def ops(a):
    b=a.split()
    c=''
    for i in b:
        c+=i
    for i in range(len(c)):
        if c[i] in 'qwertyuiopasdfghjklzxcvbnm' or c[i] in 'QWERTYUIOPASDFGHJKLZXCVBNM':
            return 'It is a Panagram'
        else:
            return 'It is not a Panagram'
a=input('Enter the String:')
print(ops(a))'''
#Question 12
'''def ops(a,n):
    b={}
    c=0
    d=0
    for i in range(len(a)):
        c+=a[i]
        if c==n:
            d=i+1
        e=c-n
        if e in b:
            f=i-b[e]
            d=max(d,f) 
        if c not in b:
            b[c]=i
    return d
a=[10,5,2,7,1,-10]  
print(ops(a,15))''' 
#Question 13 (A menu driven Phonebook )
'''n=int(input('Enter the number of elements to be presented:')) 
d={}
for i in range(n):
    a=input('Enter the names:')
    b=int(input('Enter the phone number:'))
    d[a]=b
print(f'The current contacts are:{d}')
print()
def menu():
    print('Enter the options to perform the function')
    print('[1-adding a contact]'
    '[2-Searching for a contact]'
    '[3-Deleting a Contact]'
    '[4-Display all contacts]')
    x=int(input('Enter the desired function (1/2/3/4): '))
    if x==1:
        print('\n')
        return add(d)
    elif x==2:
        print('\n')
        return search(d)
    elif x==3:
        print('\n')
        return delete(d)
    elif x==4:
        print('\n')
        return display(d)
print()
def add(a):
    print('Performing function 1........')
    n=int(input('Enter the number of contacts to be added:'))
    for i in range(n):
        b=input('Enter the name to be added:')
        c=int(input('Enter the phone number to be added:'))
        a[b]=c
    print('The updated Phonebook is: ',end='')
    return a
def search(a):
    print('Performing Function 2.........')
    print('What info do you have about the contact')
    print('[1-Name]'
          '[2-Phone number]')
    g=int(input('Enter your info (1/2):'))
    if g==1:
        o=input('Enter the name to be Searched:')
        for i,j in a.items():
            if i==o:
                 print('The contact Searched is:')
                 print(i,':',end='')
                 return j
    elif g==2:
        p=int(input('Enter the Phone number to be Searched:'))
        for i,j in a.items():
            if j==p:
                print('The contact Searched is:')
                print(i,':',end='')
                return j
    else:
        return 'Enter a valid info about the contact'
def delete(a):
    print('Performing Function 3..........')
    print('What info do you have about the contact to delete')
    print('[1-Name]'
          '[2-Phone number]')
    g=int(input('Enter your info (1/2):'))
    if g==1:
        o=input('Enter the name:')
        for i,j in a.items():
            if i==o:
                del a[i]
        print('The Phonebook after deleting the contact is',end='')
        return a
    elif g==2:
        p=int(input('Enter the Phone number:'))
        l=[]
        for i,j in a.items():
            if j==p:
                l.append(i)
        for v in l:
            del a[v]
        print('The Phonebook after deleting the contact is: ',end='')
        return a
    else:
        return 'Enter a valid info about the contact'
def display(a):
    print('The contacts are:')
    for i,j in a.items():
        print(f'{i}:{j}')
    return 'The contacts are Displayed!!'
print(menu())
m=input('Do you want to continue(Y/N): ')
if m=='Y':
    print(menu())
else:
    print('Thank you for choosing us!!')'''
#Question 14 (A menu to store the marks of students and functions to perfrom!!)
'''d={}
def close():
    x=input('Do you want to continue(Y/N):')
    if x=='Y':
        print(menu())
    elif x=='N':
        print('Thank you for choosing our system!!')
    else:
        print('Enter a Valid response!!')

def menu():
    print('The following are the instructions!!')
    print('\n')
    print('[1-Adding a new student]'
    '[2-Adding marks for a student]'
    '[3-Calculating Average for the student]'
    '[4-Assigning grades for each mark for each student]')
    i=int(input("Enter the operation's number (1/2/3/4):"))
    if i==1:
        print('\n')
        print(add(d))
        return close()
    elif i==2:
        print('\n')
        print(add1(d))
        return close()
    elif i==3:
        print('\n')
        print(avg(d))
        return close()
    elif i==4:
        print('\n')
        print(grade(d))
        return close()
    else:
        return 'Enter a valid function number!!'

def add(a):
    print('Performing function 1......')
    n=int(input('Enter the number of students to enter:'))
    for i in range(n):
        c=input("Enter the student's name:")
        a[c]=None
    return a

def add1(a):
    print('Performing function 2......')
    x=input("Enter the student's name which you want to enter the marks:")
    n=int(input('Enter the number of subjects:'))
    l=[]
    for i in range(n):
        y=int(input('Enter the marks:'))
        l.append(y)
    a[x]=l
    print('The dictionary with the students details are: ',end='')
    return a

def avg(a):
    print('Performing function 2......')
    x=input("Enter the student's name which you want to calculate the average:")
    for i,j in a.items():
        if x==i:
            d=0
            for n in j:
                d+=n
                e=d/len(j)
        elif x!=i:
            print("The student's marks are  not entered!!")
    print(f'The average of the student {x} is : ',end='')
    return e
def grade(a):
    for i,j in a.items():
        for x in j:
            if x>0 and x<25:
                return 'Failed!! your grade (F)'
            elif x>25 and x<50:
                return 'Passed!! your grade (C)'
            elif x>50 and x<75:
                return 'Passed!! your grade (B)'
            else:
                return 'Passed with distinction!! your grade (A)'
print(menu())'''
#Question 15 (A menu driven daily weather report )
'''l=[]
n=int(input('Enter the number of entries:'))
for i in range(1,n+1):
    print('\n')
    print(f'Enter input no {i}')
    d={}
    a=input('Enter date:')
    b=int(input('Enter temperature:'))
    c=int(input('Enter Rain:'))
    d['date']=a
    d['temp']=b
    d['rain']=c
    l.append(d)
print(l)

def close():
    x=input('Do you want to continue(Y/N):')
    if x=='Y':
        print(menu())
    elif x=='N':
        print('Thank you for choosing our system!!')
    else:
        print('Enter a Valid response!!')

def menu():
    print('The following are the instructions!!')
    print('\n')
    print('[1-Getting average of temperature]'
    '[2-Finding day with most rain]'
    '[3-Returning all days above a temperature Threshold]')
    print('\n')
    i=int(input("Enter the operation's number (1/2/3):"))
    if i==1:
        print('\n')
        print(avg(l))
        return close()
    elif i==2:
        print('\n')
        print(maxday(l))
        return close()
    elif i==3:
        print('\n')
        print(temp(l))
        return close()
    else:
        return 'Enter a valid function number!!'
def avg(a):
    print('Performing function 1......')
    c=0
    for i in a:
        c+=i['temp']
    d=c/len(a)
    print('The average vlaue of all temperatures is ',end='')
    return d

def maxday(a):
    print('Performing function 2.......')
    c=0
    for i in a:
        if c>i['rain']:
            c=i['rain']
        else:
            print('The day with maximum rain is :',end='')
        return i['date']
    
def temp(a):
    print('Performing function 3........')
    x=int(input('Enter the threshold temperature'))
    for i in a:
        if i['temp']>x:
            print(f'The days which are above the threshold temp is {i['date']}')
            return 'These are the days exceeding threshold temperature'
        else:
            return 'No days exceeding the threshold temperature'

print(menu())'''
#Question 16 (A menu driven orderiing system )
'''d={}
n=int(input('Enter the number of items:'))
for i in range(1,n+1):
    print('\n')
    print(f'Input of item no {i}')
    a=input('Enter the food item:')
    b=float(input('Enter the Price:'))
    d[a]=b

def close():
    x=input('Do you want to continue(Y/N):')
    if x=='Y':
        print(menu())
    elif x=='N':
        print('Thank you for choosing our system!!')
    else:
        print('Enter a Valid response!!')

def menu():
    print('The following are the instructions!!')
    print('\n')
    print('[1-Display of Menu]'
    '[2-Your Order]'
    '[3-Your total bill]'
    '[4-Bill after all the Discounts]')
    print('\n')
    i=int(input("Enter the operation's number (1/2/3/4):"))
    if i==1:
        print('\n')
        print(disp(d))
        return close()
    elif i==2:
        print('\n')
        print(order(d))
        return close()
    elif i==3:
        print('\n')
        print(bill(d,l))
        return close()
    elif i==4:
        print('\n')
        print(dis(d))
        return close()
    else:
        return 'Enter a valid function number!!'
def disp(a):
    print('Performing function 1......')
    print('The menu of Restaurant!!!')
    c=1
    for i,j in a.items():
        print(f'{c}.Item-{i} cost-{j}')
        c+=1
    return 'Have a nice day!!'
def order(a):
    print('Performing function 2........')
    print('Please confirm Your Order!')
    n=int(input('Enter the no items:'))
    global l
    l=[]
    for i in range(1,n+1):
        b=input('Enter your item:')
        l.append(b)
    print('\n')
    c=1
    for j in l:
        print(f'{c}.{j}')
        c+=1
    return 'Your order!!'

def bill(a,b):
    print('Performing function 3........')
    global c
    c=0
    for i in b:
        for x,y in a.items():
            if i==x:
                c+=y
    print('Your total bill : ',c)
    return 'Confirm your payment:(cash/card/UPI)'
def dis(a,b):
    print('Burger has a 10% discount')
    print('pizza has a 5% discount')
    for i in b:
        if i =='burger':
            c=(a['burger']-a['burger']*(10/100))
            for x,y in a.items():

    
    















print(menu())'''
#Question 17 (A menu driven library catalog) 
'''c = {}
a = int(input('Enter the number of initial books to enter:'))
for i in range(1, a + 1):
    print('\n')
    print(f'Enter input no {i}')
    b = input("Enter the book title:")
    d = input("Enter the author's name:")
    
    c[b] = {'d': d, 'e': True}
print(c)

def close():
    x=input('Do you want to continue(Y/N):')
    if x=='Y':
        print(menu())
    elif x=='N':
        print('Thank you for choosing our system!!')
    else:
        print('Enter a Valid response!!')

def menu():
    print('The following are the instructions!!')
    print('\n')
    print('[1-Add a new book]'
    '[2-Borrow a book]'
    '[3-Return a book]'
    '[4-Show all available books]')
    print('\n')
    try:
        i=int(input("Enter the operation's number (1/2/3/4):"))
    except ValueError:
        return 'Enter a valid function number!!'

    if i==1:
        print('\n')
        print(add_book(c))
        return close()
    elif i==2:
        print('\n')
        print(borrow_book(c))
        return close()
    elif i==3:
        print('\n')
        print(return_book(c))
        return close()
    elif i==4:
        print('\n')
        print(show_available(c))
        return close()
    else:
        return 'Enter a valid function number!!'

def add_book(a): 
    print('Performing function 1......')
    b = input("Enter the book title:")
    d = input("Enter the author's name:")
    
    if b in a:
        print(f"Book '{b}' already in catalog.")
    else:
        a[b]={'d': d, 'e': True}
        print(f"Book '{b}' by {d} added and is available.")
        
    print('The updated catalog is: ',end='')
    return a

def borrow_book(a):
    print('Performing function 2.......')
    b = input("Enter the book title to borrow:")
    
    if b not in a:
        return f"Book '{b}' not found in catalog."

    if a[b]['e'] == True:
        a[b]['e'] = False
        print(f"Book '{b}' borrowed successfully.")
    else:
        print(f"Book '{b}' is already checked out or unavailable.")
        
    print('The updated catalog is: ',end='')
    return a
    
def return_book(a):
    print('Performing function 3........')
    b = input("Enter the book title to return:")
    
    if b not in a:
        return f"Book '{b}' not found in catalog."
 
    if a[b]['e'] == False:
        a[b]['e'] = True
        print(f"Book '{b}' returned successfully.")
    else:
        print(f"Book '{b}' was already available.")
        
    print('The updated catalog is: ',end='')
    return a

def show_available(a): 
    print('Performing function 4........')
    e = [] 
    for b, i in a.items(): 
        if i['e'] == True:
            
            e.append(f"Title: {b}, Author: {i['d']}")
            
    if e:
        print('The following books are currently available:')
        for v in e: 
            print(f'- {v}')
        return 'Available books shown successfully.'
    else:
        return 'No books are currently available.'

print(menu())'''
#Question 18 (A menu driven expense tracker)
'''e = {} 
n = int(input('Enter the number of initial days to track:'))
for i in range(1, n + 1):
    print('\n')
    print(f'Enter input no {i}')
    d = input("Enter the date (e.g., YYYY-MM-DD):")
    m = int(input("Enter number of expenses for this day:")) 
    r = {} 
    for j in range(m):
        c = input(f"Enter category for expense {j+1}:") 
        a = float(input(f"Enter amount for {c}:"))
        r[c] = a
    e[d] = r
print(e)

def close():
    x=input('Do you want to continue(Y/N):')
    if x=='Y':
        print(menu())
    elif x=='N':
        print('Thank you for choosing our system!!')
    else:
        print('Enter a Valid response!!')

def menu():
    print('The following are the instructions!!')
    print('\n')
    print('[1-Add an expense]'
    '[2-Get total expenses for a day]'
    '[3-Get total expenses by category]')
    print('\n')
    try:
        i=int(input("Enter the operation's number (1/2/3):"))
    except ValueError:
        return 'Enter a valid function number!!'

    if i==1:
        print('\n')
        print(add_expense(e))
        return close()
    elif i==2:
        print('\n')
        print(total_day_expenses(e))
        return close()
    elif i==3:
        print('\n')
        print(total_category_expenses(e))
        return close()
    else:
        return 'Enter a valid function number!!'

def add_expense(a): 
    print('Performing function 1......')
    d = input("Enter the date (e.g., YYYY-MM-DD):")
    c = input("Enter the expense category:")
    try:
        m = float(input("Enter the amount:"))
    except ValueError:
        return 'Invalid amount entered.'
    
    if d not in a:
        a[d] = {c: m}
        print(f"New day '{d}' created with expense.")
    else:
        r = a[d] 
        r[c] = r.get(c, 0) + m
        print(f"Expense of {m} added to category '{c}' on {d}.")
        
    print('The updated expenses are: ',end='')
    return a

def total_day_expenses(a): 
    print('Performing function 2.......')
    d = input("Enter the date to calculate total expenses for:")
    
    if d not in a:
        return f"No expenses found for date '{d}'."

    r = a[d]
    t = sum(r.values())
        
    print(f"The total expense for {d} is: {t:.2f} ",end='')
    return t

def total_category_expenses(a)
    print('Performing function 3........')
    r = {}
    
    for d, s in a.items(): 
        for c, m in s.items(): 
            r[c] = r.get(c, 0) + m
            
    if r:
        print('Total expenses broken down by category:')
        for c, t in r.items():
            print(f'- {c}: {t:.2f}')
        return 'Category totals calculated successfully.'
    else:
        return 'No expenses found in the system.'

print(menu())'''
#Question 19 (A menu driven employee mapper system) 
'''d = {}
n = int(input('Enter the number of initial departments to enter:'))
for i in range(1, n + 1):
    print('\n')
    print(f'Enter input no {i}')
    a = input("Enter the department name:")
    d[a] = {}
print(d)

def close():
    x=input('Do you want to continue(Y/N):')
    if x=='Y':
        print(menu())
    elif x=='N':
        print('Thank you for choosing our system!!')
    else:
        print('Enter a Valid response!!')

def menu():
    print('The following are the instructions!!')
    print('\n')
    print('[1-Add a new department]'
    '[2-Add or remove an employee]'
    '[3-List all employees in a department]')
    print('\n')
    try:
        i=int(input("Enter the operation's number (1/2/3):"))
    except ValueError:
        return 'Enter a valid function number!!'

    if i==1:
        print('\n')
        print(add_department(d))
        return close()
    elif i==2:
        print('\n')
        print(manage_employee(d))
        return close()
    elif i==3:
        print('\n')
        print(list_employees(d))
        return close()
    else:
        return 'Enter a valid function number!!'

def add_department(a):
    print('Performing function 1......')
    b = input("Enter the new department name:")
    
    if b in a:
        print(f"Department '{b}' already exists.")
    else:
        a[b] = {}
        print(f"Department '{b}' added.")
        
    print('The updated system is: ',end='')
    return a

def manage_employee(a):
    print('Performing function 2.......')
    b = input("Enter department name to manage employee:")
    
    if b not in a:
        return f"Department '{b}' not found."

    print('[1] Add Employee [2] Remove Employee')
    try:
        c = int(input('Enter operation (1/2):'))
    except ValueError:
        return 'Invalid input.'
        
    e = a[b]

    if c == 1:
        f = input("Enter employee name to add:")
        g = input("Enter employee role:")
        if f in e:
            print(f"Employee '{f}' already exists in {b}. Updating role.")
        e[f] = g
        print(f"Employee '{f}' added/updated in {b}.")
    elif c == 2:
        f = input("Enter employee name to remove:")
        if f in e:
            del e[f]
            print(f"Employee '{f}' removed from {b}.")
        else:
            print(f"Employee '{f}' not found in {b}.")
    else:
        return 'Invalid operation choice.'
        
    print('The updated system is: ',end='')
    return a
    
def list_employees(a):
    print('Performing function 3........')
    b = input("Enter department name to list employees:")
    
    if b not in a:
        return f"Department '{b}' not found."
    
    e = a[b]
    
    if e:
        print(f"Employees in {b}:")
        for f, g in e.items():
            print(f'- {f}: {g}')
        return 'Employee list shown successfully.'
    else:
        return f"No employees found in department '{b}'."

print(menu())'''
#Question 20 (A menu driven inventory)
'''i = {}
n = int(input('Enter the number of initial products to enter:'))
for x in range(1, n + 1):
    print('\n')
    print(f'Enter input no {x}')
    p = input("Enter the product name:")
    a = float(input("Enter the price:"))
    s = int(input("Enter the stock quantity:"))
    
    i[p] = {'a': a, 's': s}
print(i)

def close():
    x=input('Do you want to continue(Y/N):')
    if x=='Y':
        print(menu())
    elif x=='N':
        print('Thank you for choosing our system!!')
    else:
        print('Enter a Valid response!!')

def menu():
    print('The following are the instructions!!')
    print('\n')
    print('[1-Add new item]'
    '[2-Update stock after sale]'
    '[3-Display total inventory value]')
    print('\n')
    try:
        x=int(input("Enter the operation's number (1/2/3):"))
    except ValueError:
        return 'Enter a valid function number!!'

    if x==1:
        print('\n')
        print(add_item(i))
        return close()
    elif x==2:
        print('\n')
        print(update_stock(i))
        return close()
    elif x==3:
        print('\n')
        print(display_total_value(i))
        return close()
    else:
        return 'Enter a valid function number!!'

def add_item(i):
    print('Performing function 1......')
    p = input("Enter the product name:")
    try:
        a = float(input("Enter the price:"))
        s = int(input("Enter the stock quantity:"))
    except ValueError:
        return 'Invalid input for price or stock.'
    
    if p in i:
        print(f"Product '{p}' already exists. Updating price and stock.")
    
    i[p]={'a': a, 's': s}
    print(f"Product '{p}' added/updated.")
        
    print('The updated inventory is: ',end='')
    return i

def update_stock(i):
    print('Performing function 2.......')
    p = input("Enter the product name sold:")
    
    if p not in i:
        return f"Product '{p}' not found in inventory."
    
    try:
        q = int(input("Enter the quantity sold:"))
    except ValueError:
        return 'Invalid quantity entered.'

    s = i[p]['s']
    
    if q <= s:
        i[p]['s'] = s - q
        print(f"Sale recorded. New stock for '{p}': {i[p]['s']}")
    else:
        print(f"Error: Only {s} units of '{p}' are in stock. Sale not recorded.")
        
    print('The updated inventory is: ',end='')
    return i
    
def display_total_value(i):
    print('Performing function 3........')
    t = 0.0
    
    for p, v in i.items():
        t += v['a'] * v['s']
            
    print(f'The total value of the current inventory is: {t:.2f} ',end='')
    return t

print(menu())'''
#Recurssions

#Question 1
'''def sum_natural(n):
    if n == 0:
        return 0
    return n + sum_natural(n - 1)

a = int(input("Enter N:"))
if a < 0:
    print("Enter positive number")
else:
    r = sum_natural(a)
    print(f"Result: {r}")'''
#Question 2
'''def factorial(n):
    if n == 0:
        return 1
    return n * factorial(n - 1)

a = int(input("Enter N:"))
if a < 0:
    print("Enter non-negative integer")
else:
    r = factorial(a)
    print(f"Result: {r}")'''
#Question 3
'''def array_sum(a):
    if not a:
        return 0
    return a[0] + array_sum(a[1:])

l = [10, 20, 30, 40, 50]
r = array_sum(l)
print(f"The array is: {l}")
print(f"The sum is: {r}")'''
#Question 4
'''def sum_digits(n):
    if n == 0:
        return 0
    return (n % 10) + sum_digits(n // 10)

a = int(input("Enter N:"))
if a < 0:
    print("Enter non-negative integer")
else:
    r = sum_digits(a)
    print(f"The sum of the digits of {a} is: {r}")'''
#Question 5
'''def gcd(a, b):
    if b == 0:
        return a
    return gcd(b, a % b)

a = int(input("Enter first number (A):"))
b = int(input("Enter second number (B):"))

if a < 0 or b < 0:
    print("Enter non-negative integers")
else:
    r = gcd(a, b)
    print(f"The GCD of {a} and {b} is: {r}")'''
#Question 6
'''def power(m, n):
    if n == 0:
        return 1
    return m * power(m, n - 1)

m = int(input("Enter base (M):"))
n = int(input("Enter exponent (N):"))

if n < 0:
    print("Exponent (N) must be non-negative")
else:
    r = power(m, n)
    print(f"Result: {m} raised to {n} is {r}")'''
#Question 7
'''def find_max(l):
    if len(l) == 1:
        return l[0]
    
    m = find_max(l[1:])
    return l[0] if l[0] > m else m

def find_min(l):
    if len(l) == 1:
        return l[0]
    
    m = find_min(l[1:])
    return l[0] if l[0] < m else m

a = [8, 3, 15, 1, 9, 2]
r = find_max(a)
s = find_min(a)

print(f"The collection of numbers is: {a}")
print(f"The largest number is: {r}")
print(f"The smallest number is: {s}")'''
#Question 8
'''def binary_search(a, e, l, u):
    if l > u:
        return -1
    
    m = (l + u) // 2
    
    if a[m] == e:
        return m
    elif e < a[m]:
        return binary_search(a, e, l, m - 1)
    else:
        return binary_search(a, e, m + 1, u)

a = [10, 20, 30, 40, 50, 60, 70, 80]
e = int(input("Enter the element to search:"))
n = len(a)
r = binary_search(a, e, 0, n - 1)

print(f"The list is: {a}")
if r != -1:
    print(f"Element {e} found at index: {r}")
else:
    print(f"Element {e} is not present in the list.")'''
#Question 9
#(i)
'''def print_pattern(n):
    if n == 0:
        return
    print_pattern(n - 1)
    print('*' * n)

n = int(input("Enter number of rows (N):"))
if n > 0:
    print_pattern(n)
else:
    print("Enter positive number")'''
#(ii)
'''def print_pattern(n, c=1):
    if c > n:
        return
    
    s = ""
    for i in range(1, c + 1):
        s += str(i) + " "
    print(s)
    
    print_pattern(n, c + 1)

n = int(input("Enter number of rows (N):"))
if n > 0:
    print_pattern(n)
else:
    print("Enter positive number")'''
#(iii)
'''def print_pattern(n, c=1):
    if c > n:
        return
    
    s = str(c)
    print((s + " ") * c)
    
    print_pattern(n, c + 1)

n = int(input("Enter number of rows (N):"))
if n > 0:
    print_pattern(n)
else:
    print("Enter positive number")'''
#Question 10
'''def print_binary(n):
    if n > 1:
        print_binary(n // 2)
    print(n % 2, end='')

a = int(input("Enter a non-negative integer:"))
if a < 0:
    print("Please enter a non-negative integer.")
elif a == 0:
    print("Binary equivalent: 0")
else:
    print("Binary equivalent: ", end='')
    print_binary(a)
    print()'''
#Question 11
r = 0
'''def reverse_number(n):
    global r
    if n == 0:
        return
    
    d = n % 10
    r = r * 10 + d
    
    reverse_number(n // 10)

a = int(input("Enter an integer:"))
reverse_number(a)

print(f"The reverse of {a} is: {r}")'''

   
    



     

    
    
    
        
        
        