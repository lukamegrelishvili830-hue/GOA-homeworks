# 2) კომენტარების სახით ჩამთვალეთ ყველა შედარებითი ოპერატორები და გააკეთეთ 5-5 ნაგალითი თითოეულზე.
# == - უდრის
print(6 == 6)
print(6 == 8)
print(9 == 56)
print(45 == 56)
print(35 == 57)
# < - ნაკლებია
print(4 < 4)
print(9 < 2)
print(7 < 6)
print(3 < 9)
print(6 < 9)
# > - მეტია
print(5437457378 > 7859849534)
print(5678 > 890)
print(90 > 98)
print(5 > 34)
print(7 > 2)
# <= - ნაკლები ან ტოლი
print()
print(2345678900 <= 98765432123456789)
print(1234 <= 987)
print(456 <= 987)
print(678 <= 678)
# >= - მეტი ან ტოლი
print(987 >= 987)
print(56789 >= 56789)
print(345 >= 345)
print(567 >= 87)
print(876 >= 789)
# != - არ უდრის
print(67 != 67)
print(34 != 67)
print(123 != 123)
print(45 != 89)
print(678 != 678)

# 3) კომენტარების სახით ახსენით რა არის logical operators, ჩამოწერეთ თითოეული და განმარტეთ რომელი რა დროს რა შედეგს გვიბრუნებს.
# logikuri operatorebi gamoiyeneba imistvis rom ertmanets davukavshirot an shevuertot ramdenime piroba. isini shedegs boolean tipad gvibruneben.sul sami dziritadi operatoria:and,or,not.
# and - trues abrunebs mxolod mashin roca true and true weria sxva shemtxvevashi abrunebs false.
# or - false abrunebs mxolod mashin roca false or false weria sxva shemtxvevashi abrunebs yvelgan trues.
# not - cvlis mnishvnelobas sapirispirod tu true weria mashin false iqneba xolo tu false true iqneba.
# 4) გააკეთეთ 3-3 მაგალითი logical operator-ებზე.
#and
print(5 > 3 and 10>2)
print(8 == 8 and 4 < 1)
print(15 >= 10 and 20 != 5)
#or
print(5 > 10 or 7 == 7)
print(3 < 1 or 9 > 20)
print(12 <= 12 or 4 == 5)
#not
print(not (5 > 10))
print(not (4 == 4))
print(not (10 < 3 and 2 == 2))
# 5) მომხმარებელს შემოატანინეთ რიცხვი, შეინახეთ იგი ცვლადში და შეადარეთ იგი მეტია თუ არა თქვენს მიერ წინასწარ გამზადებულ რიცხვზე.
num = 10
user_num = int(input("enter the number: "))
print(user_num > num)
# 6) მომხმარებელს შემოატანინეთ სახელი, შეინახეთ იგი ცვლადში და მკაცრად შეამოწმეთ უდრის თუ არა იგი თქვენს სახელს.
my_name = "luka"
user_name = input("enter your name: ")
print(user_name == my_name)
# 7) მომხმარებელს შემოატანინეთ თავისი ასაკი, შეინახეთ იგი ცვლადში და შეამოწმეთ მეტია თუ არა იგი 18.
age = int(input("enter age: "))
print(age > 18)