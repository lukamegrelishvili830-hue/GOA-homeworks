# დავალება 1 — დადებითი და უარყოფითი რიცხვი
# შექმენით ცვლადი number და მიანიჭეთ მას ნებისმიერი რიცხვითი მნიშვნელობა.
number=22
# პროგრამამ უნდა განსაზღვროს:
# - თუ რიცხვი დადებითია, დაბეჭდოს Positive.
if number > 0:
    print("Positive")
# - თუ რიცხვი უარყოფითია, დაბეჭდოს Negative.
elif number < 0:
    print("Negative")
# - თუ რიცხვი ნულის ტოლია, დაბეჭდოს Zero.
else:
    print("Zero")


# დავალება 2 — ასაკის შემოწმება
# შექმენით ცვლადი age და მიანიჭეთ ასაკი.
age=22
# - თუ ასაკი 18 ან მეტია, დაბეჭდეთ Adult.
if age >= 18:
    print("Adult")
# - სხვა შემთხვევაში დაბეჭდეთ Minor.
else:
    print("Minor")


# დავალება 3 — ქულების სისტემა
# შექმენით ცვლადი grade და მიანიჭეთ ქულა 0-დან 100-მდე.
grade=99
# პროგრამამ უნდა განსაზღვროს შეფასება:
# - 90-100 — A
if grade >= 90:
    print("A")
# - 80-89 — B
elif grade >= 80:
    print("B")
# - 70-79 — C
elif grade >= 70:
    print("C")
# - 60-69 — D
elif grade >= 60:
    print("D")
# - 0-59 — F
elif grade >= 0:
    print("F")
# გაითვალისწინეთ არასწორი ქულაც.
else:
    print("Invalid grade")




# davaleba no1
# პროგრამამ უნდა დაბეჭდოს შესაბამისი კვირის დღე:
# - 1 — Monday
# - 2 — Tuesday
# - 3 — Wensday
# - 4 — Thursday
# - 5 — Friday
# - 6 — Saturday
# - 7 — Sunday
# თუ შეყვანილი რიცხვი 1-ზე ნაკლები ან 7-ზე მეტია, დაბეჭდოს Invalid day.
day = int(input("enter a number (1-7):"))
if day == 1:
        print("Monday")
elif day == 2:
        print("Tuesday")
elif day == 3:
     print("Wensday")
elif day == 4:
     print("Thursday")
elif day == 5:
     print("Friday")
elif day == 6:
     print("Saturday")
elif day == 7:
     print("Sunday")
else:
     print("Invalid day")
# davaleba no2
# მომხმარებელმა შეიყვანოს პროდუქტის საწყისი ფასი.
# პროგრამამ უნდა განსაზღვროს ფასდაკლება:
# - თუ ფასი 500 ლარზე მეტია, ფასდაკლება არის 20%.
# - თუ ფასი 200-დან 500 ლარამდეა, ფასდაკლება არის 10%.
# - თუ ფასი 200 ლარზე ნაკლებია, ფასდაკლება არ მოქმედებს.
price = float(input("Enter the product price: "))
if price > 500:
     discount = 20
elif price >= 200:
     discount = 10
else:
     discount = 0
final_price = price * discount / 100
print("discount:", str(discount) + "%")
print("Final price:", final_price, "GEL")
# davaleba no3
# მომხმარებელმა შეიყვანოს მთელი რიცხვი.
# პროგრამამ უნდა განსაზღვროს:
# - თუ რიცხვი ლუწია — Even.
# - თუ რიცხვი კენტია — Odd.
# გამოიყენეთ % ოპერატორი.
number = int(input("enter an integer: "))
if number % 2 == 0:
     print("even")
else:
     print("odd")