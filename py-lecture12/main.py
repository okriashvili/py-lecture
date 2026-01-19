# os module / csv files / working with files / binary files
import csv
import os
# ოს მოდული გვაძევს იმის საშუალებას რომ ტერმინალის ბრძანებები გავუშვათ ედიტორებში
# (os.rmdir("over.txt"))
### შეგვიძლია if-else გამოვიყენოთ რათა კოდი ერორზე არ გავიდეს
# if os.path.exists("over.txt"):
#     os.remove("over.txt")
# else:
#     print("directory doesn't exists")
# os.mkdir("over_fifty")
print(os.getcwd())
# getcwd pathს გვიჩვენებს რომელ საქაღალდეშია

# if os.path.exists('over_fifty'):
#     os.rmdir('over_fifty')
# else:
#     print("directory doesn't exists")

# os.mkdir("over")
# if not os.path.exists('over'):
#     os.mkdir('over')
# else:
#     print("directory already exists")


# if os.path.exists('over'):
#     os.mkdir('over')
# else:
#     print("over directory can't be deleted")
# # mkdir ბრძანებას არ შეუძლია წაშალოს ფოლდერი თუკი შინგნით რაიმეს ვინახავთ
# # ამიტომ საჭიროა ჯერ შიგნით არსებული ფაილების ამოვშალოთ და შემდგომ წავშალოთ ფაილი
# უნდა დავაიმპორტოთ shiutil
import shutil
# shutil.rmtree ით უნდა წავშალოთ შეგნით არსებული ფაილები, შემდგომ წავშალოთ ფოლდერები
# shutil.rmtree("over")
if not os.path.exists("over"):
    os.mkdir("over")
else:
    shutil.rmtree("over")

# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
# binary ფაილებთან მუშაობისათვის საჭიროა ფაილის ფორმატებს წინ დავუწეროთ "b"
# მაგ:
with open("text.txt", "wb") as over_fifty:
    full_name = "malkhaz okriashvili\n"
    my_name = full_name.encode("utf-8")
    over_fifty.write(my_name)
    print(my_name)
    name = "მალხაზ ოქრიაშვილი"
    encoded_name = name.encode("utf-8")
    over_fifty.write(encoded_name)
    print(encoded_name)
# ბინარული ფაილების შესაქმნელად გამოიყეება .bin გაფართოება
with open("text.bin", "wb") as binary_file:
    name = "მალხაზ ოქრიაშვილი"
    binary_file.write(name.encode("utf-8"))
    print(name.encode("utf-8"))

















# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
# csv (comma seperated values "მძიმით გამოყოფილი მშნიშვნელობები") ფაილებთან მუშაობა
# დიდ ფაილებთან სამუშაოდ, ფაილი სადაც სვეტური და ცხრიილური სახთ გვაქვს ინფორმაცია.

# პირველ რიგში ვაიმპორტებთ import csv
# csv ს r ფორმატს გააჩნია 2 მეთოდი,
# 1: csv.reader() რომელიც გვიპირნტავს csv ფაილის ელემენტებს, ლისტის სახით გამოაქვს
# import csv
# with open("file.csv", "r") as file_csv:
#     reader = csv.reader(file_csv)
#     for row in reader:
#         print(row)
#     print(reader)
# გააჩნია a append ფორმატიც, მაგრამ, თუკი გვსურს რომ ინორმაცია ჩავამატოთ უნდა გადავცეთ ლისტის სახით, რადგანაც ლისტის სახით გვიბრუნებს
# თუკი reader მეთოდს ვიყენებთ / ლისტის სახით უნდა გადავცეთ


# csv ფაილის პირველ ხაზზე აუცილებლად იწერება header რომელსაც dictwriter აღიქვამს key-დ



# 2: DictWriter
with open("file.csv", "r") as file_csv:
    reader = csv.DictReader(file_csv)
    for row in reader:
        print(row)
    print(reader)
# ამ შემთვევაში, რადგანაც dictwriterს ვიყენებთ / თუკი გვსურს ინფორმაციის ჩამატება უნდა გადავცეთ დიქტის სახით




# w ფორმატი csv ფაილებთან სამუშაოდ
# ვიძახებთ writer მეთოდს რომელითავ ვწერთ, შეგვყავს ელემენტები ფაილში
# writerს გააჩნია ორი მეთოდი:
# 1: writerows რომელიც, მრავალ ხაზზე წერს ელემენტებს, და შეგვიძლია ლისტში შექმნილი ლისტი გადავცეთ
# ლისტის გადაცემა csv ფაილებისთვიის
# name = [
#     ["ika", "gogidze", "26"],
#     ["toro", "gogochuri", "27"],
# ]
# with open("file.csv", "a",  newline="") as file_csv:
#     writer = csv.writer(file_csv)
#     writer.writerows(name)




# დიქტის გადაცემა csv ფაილებისათვის, უნდა გადავცეთ დიქტის სახით
# პლიუს ამას მას დასჭირდება fieldnames, რომელსაც გადაეცემა
# name = [
#     {"name" : "barkala", "surname" : "bakuradze", "age" : "22",},
#     {"name" : "beqa", "surname" : "beradze", "age" : "21",}
# ]
# header = ["name", "surname", "age"]
#
# with open("file.csv", "a", newline="") as file_csv:
#     writer = csv.DictWriter(file_csv, fieldnames=header)
#     writer.writerows(name)
# fieldnames ში გადაეცემა headerები, შეგვიძლია keyები ცალკე ლისტში შევინახოთ და ის გადავცეთ ან უშუალოდ ლისტიდან მივწვდეთ keyებს keys() მეთოდით
# headerები წარმოადგენს keyებს csv ფაილებში
# name = [
#     {"name" : "simon", "surname" : "doe", "age" : "27",},
#     {"name" : "john", "surname" : "sparrow", "age" : "29",}
# ]
# header = ["name", "surname", "age"]
#
# with open("file.csv", "a", newline="") as file_csv:
#     writer = csv.DictWriter(file_csv, fieldnames=name[0].keys())
#     writer.writerows(name)
# name ლისტიდან, ინდექსაციით წვდომა განვახორციელეთ key()ზე




# faker მოდული
# fakerდან შეგვიძლია რემდომად წამოვიღოთ რაღაც სახის ინფორმაცია / მაგ სახელები, გვარი, ქვეყნები ქალაქები
# ჩვენით რომ არ ვწეროთ სახელები, გვარები / faker მოდულით შეგვიძლია ინფორმაცია წამოვიღოთ







# საკლასო დავალება
import faker
import random
with open("faker.csv", "w+", newline="") as file_csv:
    faker = faker.Faker()

    headers = ["name", "surname", "age", "address"]

    writer = csv.DictWriter(file_csv, fieldnames=headers)

    writer.writeheader()

    for i in range(50):
        age = random.randint(20, 80)
        writer.writerow({"name": faker.first_name() , "surname": faker.last_name() , "age": age , "address" : faker.address() })


with open("faker.csv", "r") as file_csv:
    faker_dict = csv.DictReader(file_csv)
    for row in faker_dict:
        print(row)































