from pymongo import MongoClient
from pymongo.topology_description import SRV_POLLING_TOPOLOGIES

# client = MongoClient('localhost', 27017)
# ორივე კოდი იგივე შედეს მოგვცემს იმისათვის რომ დავუკავშირდეთ mongoDBს
# client = MongoClient('mongodb://localhost:27017/')

client = MongoClient('mongodb://localhost:27017/', )

print(client.list_database_names())
# ეს კოდი გამოგვიტანს ყველა იმ მონაცემთა საცავის სახელებს რომლებიც შექმნილი გვაქვს

# ცვლადში შეინახავს IT_step მონაცემთა ბაზას
db = client["IT_step"]

# ხოლო IT_step ბაზაში გვაქვს Students ქოლექშენი(ცხრილი) შენახული
# Students ცვლადში შეინახავს Students ქოლექშენს(ცხრილს)
Students = db["Students"]
# print(Students.find())

# მონაცემებე სამუშაოდ კი გვაქვს ჩაშენებული მეთოდები
print(f"We have {Students.count_documents({})} Documents")
# ციფრის სახით გამოიტანს , თუკი რამდენი დოკუმენტი გვაქვს
# დოკუმენტი არის იგივე რაც row რიგი PostgreeSQLში

# ან შეგვიძლია და გადავცეთ ფლტრაცია, და გაფილტვრის შემდეგ რამდენი დოკუმენტიც დარჩება იმდენ ციფრს გამოიტანს
print(f"We have {Students.count_documents({"first_name" : "Malkhaz"})} Documents, Where First name is 'MALKHAZ'")




print("CREATE/INSERT: ##################################################################################################################################")
# create ოპერაცია / მონაცემების შეტანა, insert into ბრძანება
student = [
    {"first_name": "nika", "age": 24 },
    {"first_name": "barkala", "age": 22},
    {"first_name": "torgva", "age": 28},
    {"first_name": "Beqa", "age": 22},
]
# ამისათვის გვაქვს რამდენი გზა
# 1: insert_one ის დახამრებით დიქტში შევიტანოთ მონაცემები და გავიშვათ, მაგრამ მხოლოდ 1 დიქტი უნდა იყოს რადგანაც insert_one-ს ვიყენებთ
# Students.insert_one({"first_name": "Ika", "age": 26})

# 2: შეგვიძლია ცვლადში შევინახოთ და იქიდან გავუშვათ, მაგრამ რადგანაც ვიყენებთ insert_oneს, მხოლოდ ერთი დოკუმენტი უნდა გავატანოთ
# Students.insert_one(student[3])

# 3: თუკი გვინდა რომ მრავალი დოკუმენტი გავატანოთ ვიყენებთ insert_many() მეთოდს
# რომელშიც შეგვიძლია გადავეთ ცვლადის სახით მონაცემები, ასევე უშუალოდ შიგნით ჩავწეროთ რამდენიმე დოკუმენტი და ისე გავატანოთ
# Students.insert_many(student)
# Students.insert_many([{"first_name": "torgva", "age": 28}, {"first_name": "Beqa", "age": 22}])



















print("RETRIVE OPERATION: ##################################################################################################################################")
# retrive ოპერაცია find მეთოდით
# .find_one() წამოიღებს პირველ მონაცემს რაც შეხვდება
print(f"Our very first document is: {Students.find_one()}")
# ან შეგვიძლია აქაც გადავეთ ფილტრაცია
print(f"Our very first document is, where age is 22 is: {Students.find_one({"age": 22})}")
# აქ წამოიღო პირველი მონაცემი სადაც ასაკი არის 22


# .find() მეთოდი გამოიყენება მონაცემების წამოსაღებად
print(Students.find({"first_name" : "Malkhaz"}))
# მხოლოდ find() მეთოდი არ იმუშავებს თუკი მასზე for ციკლით არ გადავიარეთ, არც ფილტრაცია არ იმუშავებს
# წინააღმდეგ შემთხვევაში წამოიღებს pymangoს მისამართს

#  მონაცემების წამოსაღებად და გამოსატანად for ციკლი უნდა გადავიაროთ მასზე .find() მეთოდის დახმარებით
# for student in Students.find():
#     print(student)



print("FILTRATION: ##################################################################################################################################")
# ({}) - ფრჩხილებში  შეგვიძლია ფილტრაციით სხვადასხვა მონაცემებზე განვახორციელოთ წვდომა
# ფილტრაციებისთვის ყოველ ბრანებაზე წინ უნდა გავუწეროთ $ დოლარის ნიშანი
# ასაკზე გავაკეთოთ ფილტრაცია
# ეს წამოიღებს იმ მონაცემებს სადაც ასაკი 22ზე მეტია
# for student in Students.find({"age": {"$gt": 22}}):
#     print(f"Students whose age is more than 22: {student}")

# თუკი გვინდა მეტია ან ტოლი მაშინ gt-ს უნდა მივუწეორთ e
# for student in Students.find({"age": {"$gte": 22}}):
#     print(f"Students whose age is more or equal than 22: {student}")
# ნაკლები და ნაკლები ან ტოლი : $gteს ნაცვლად lt ან $lte
# for student in Students.find({"age": {"$lte": 22}}):
    # print(f"Students whose age is less or equal than 22: {student}")

# $lt:
# for student in Students.find({"age": {"$lt": 24}}):
#     print(f"Students whose age is less than 22: {student}")

# დიაპაზონის გასაწერად შეგვიძლია ფილტრაციის დროს მუვუთითოთ, ასაკი იყოს "$lte" : 29, "$gte" : 24
# როგორც ვწერდით მეტი და ნაკლებია მსგავსად და მძიმით გამოვყოთ ისინი
# for student in Students.find({"age": {"$lt": 29, "$gt" : 24}}):
#     print(f"Students whose ages are between 24 ანდ 29: {student}")



print("OR/AND operators: ##################################################################################################################################")
# for student in Students.find({"$or": [ {"age": 28}, {"age" : 24} ]}):
#     print(f"Students whose ages is 24 or 28: {student}")
#

# წამოიღებს იმ დოკუმენტს რომლის ასაკიც არის 28 და first_name არის torgva, ორივე პირობა უნდა დააკმაყოფილოს
# for student in Students.find({"$and": [{"age": 28}, {"first_name" : "torgva"} ]}):
#     print(f"Students whose ages is 28 and name is 'torgva': {student}")











print("UPDATE: ##################################################################################################################################")
# update დროს ვიძახებთ update_one მეთოდს და ის მხოლოდ პირველ მონაცემს დააფდეითებს რომელიც შეხვდება / ან შეგვიძლია გადავცეთ ფილტრაცია
# Students.update_one({"first_name" : "shako"}, {"$set" : {"first_name" : "torgva"}})
# Students.update_one({"first_name" : "shako"}, {"$set" : {"age" : 30}})
# სინტაქსი არის შემდეგი: {} კვადრატულ ფრჩხილებში ვწერთ ჯერ ფიილტრაცია ამ მხრივ ვასელექთებთ დოკუმენტს, მძიმით გამოვყოფთ updateისგან
# updateში შემდგომ კი ისევე {} ფიგურულ ფრჩხილებში ვუწერთ "$set" ბრძანებას : და ისევ ორმაგ ფრჩხილებში ვწერთ რისი შეცვლაც გვინდა
# ასევე გვაქვს updata_many მეთოდით რომელიც ისევე მუშაობს როგორც one მაგრამ, ერთის ნაცვლად რამდენიმე დოკუმენტის ცვლილება შეუძლია



# იმ შემთხვევაში უკი ჩვენს მიერ გადაცემული დასააფდეითებელი მონაცემი არ არსებობს, შეცვლის ნაცვლად შექმნის ამ მონაცემს
# Students.update_many({"first_name" : "torgva"}, {"$set" : {"mail" : "torgva.gogochuri@gmail.com"}})

# თუ გინდა ყველა მონაცემის აფდეითი გავაკეთოთ:
# Students.update_many({}, {"$set" : {"status" : "active"}})
# მაშინ ფილტერში ცარიელი დავტოვოთ




# მაგრამ ტუ არ გინდა რომ მონაცემები წაგვეშალოს და ისე დავააფდეითოთ რომ დაემატოს მონაცემი და არ გადაეწეროს უნდა გამოვიყენოთ - $addToSet
# {"$addToSet"}
# Students.update_one({"grade" : "B"}, {"$addToSet": {"courses" :"English"}})


# print("DELETE: ##################################################################################################################################")
# წასაშლელადაც გვაქვს როგორც delete_one და delete_many მეთოდები
# deleted_student = Students.delete_one({"first_name" : "Malkhaz"})
# ფრჩხულებში შეგვიძლია გადავცეთ ფილატრაცია / ხოლო თუ არ გადავცემთ მაშინ პირველ შემხვედრს წაშლის
# deleted_student = Students.delete_one({})


# იგივენაირად შეგვიძლია გამოვიყენოთ delete_many({}) ფილტრაციით და ფილტრაციის გარეშე
# Students.delete_many({})
# თუკი ფილტრაციას ცარიელს დავტოვებთ მაშინ ყველა მონაცემი წაიშლება


