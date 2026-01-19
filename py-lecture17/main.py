# print("17th ecture / data structure / Big O notation / linked lists")
# Big O'notation - ათემატიკური ნოტალია, რომელიც აღნიშნავს თუკი რამდენად სწრაფად მუშაობს კოდი, შსული ინფორმიაციის ოარალელურად
# განსაზღვრავს ალგორითმის ეფექტურობას, ხარისხს და სისწრაფეს
from http.cookiejar import cut_port_re


# linked list!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
# დაკავშირებული სიები - მონაცემთა სტრუქტურა, ჯაჭვის სახით ინახავს რაღაც მონაცემს, კავშირს შემდგომთან და ა შ.
# node - ეწოდება დაკავშირებულ სიაში შენახულ მონაცემს - კვანძები / რომელიც ინახავს თავის/შემდგომ/წინა მონაცემს
# დამოკიდებულია რა სახის დაკავშირებული სია გვაქ

# არის 3 სახის დაკავშირებული სია:
# 1) singe linked list - ერთმაგად დაკავშირებულ, ინახავს მონაცემს და ბმულს შედგომ კვანძთან
# 2) double linked list - ორმაგად დაკავშირებული, ინახავს მოანცემს და ბმულს შემდგომ და წინა კვანძთან
# 3) circular linked list - წრიულად არის დაკავშირებული,

# single - () > () > () > () > null, თუ ბოლოს არ ყავს შემდგომი კვანძი, მისი შემმდგომი იქნება null

# double - წინას და შემდგომს ინახავს, პირველ კვანძს არ ექნება წინა კვანძი ამიტომ მისი მონაცემი იქება null,
#          აგრეთევ ბოლოს არ ექნება შემდგომი კვანძი, ამიტომ შემდგომი იქნება null

# circular - წრიულად დაკავშირებული, პირველი კვანძის წინა იქნება ბოლო, ხოლო ბოლოს შემდგომი იქნება წინა
#            წრიულად მოძრაობს მონაცემები





# single linked list
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None
# კვანძის შესანახად და შესაქმდენლად გვჭირდება ინიციალიზაცია, რომელსაც ვარქმევთ data
# პლიუს ამას უნდა უნახავდეს შემდეგი მონაცემის მისამართს, next რომელის უნდა იყოს none
# თუ შემდეგი მონაცემი არ ქონდა self.data-ს იქნება none, ხოლო თუ შმდეგი აღმოაჩნდა მისი მნიშვნელობა ჩაანაცვლებს


# მონაცემთა სტრუქტურა და დაკავშირებული სიები ცალკე კლასში იქმნება, რომელსაც უნდა გადავცეთ head საწყისი, პირველი მონაცემი
class Linkedlist:
    def __init__(self):
        # აუცილებლად უნდა ქონდეს საწყისი პირველი დატა რომელსაც ვეძახით head
        # რადგანაც არ გვაქვს მისი მნიშვნელობა, უნდა იყოს none, რადგანაც არ გვაქვს მონაცემები შეტანილი
        self.head = None
        # როცა შევიტანთ none ჩანაცვლდება ახალი მნიშვნელობით





    # append მეთოდით უნდა მოვახდინოთ მონაცემის ჩამატება, რომელიც ჩაამატებს ელემენტს ბოლოში, ყოველი ახალი ელემენტი ჩ
    def append(self, data):
        new_node = Node(data)
        # new_node-ს ვქმნით როგორ Node() ის ობიექეტს რომელსაც უნდა გადაეცეს შემოსული მონაცემი
        # წინა კლასის ინსტანსს ვქმნით

        # შემოსული მონაცემი უნდა გავხადოთ head, საწყისი მონაცემი
        if self.head == None:
            # ჯერ უნდა მოვახდინოთ ინიციალიზაცია, რომ self.headში მონაცემი არ გვაქვს და გავხადოთ ახალი შემოსული კვანძი
            self.head = new_node
            return
        # თუკი ერთი ელემენტი გვაქვს: ამჟამინდელი, საწყისი, წინა და შემდგომი ელემენტიც იქნება ეს კონკრეტული ელემენტი
        current = self.head
        # ანუ current იქნება self.headიც

        # ამიტომ თუკი მეორე ელემენტი შემოვა, ვქმნით while ციკლს, რათა ახალი შემოსული ელემენტი გახდეს current
        # ახალი current იმიტომ უნდა გახდეს რომ head გავქვს
        while current.next:
            current = current.next
        # currentს ვუტოლებთ current.next, რათა შემმდეგი ელემენტი გახდეს current
        current.next = new_node


    # მონაცემის ჩამატება თავში, ახალი მონაცემი გახდეს head
    def prepend(self, data):
        new_node = Node(data)
        new_node.next = self.head
        print(self.head)



    def test(self, data):
        current = self.head
        print(f"current in test is {current}")

        print(f"current.data id in test is {current.data}")






    def print_data(self):
        current = self.head
        while current:
            # print(f"current is {current.data}")
            print(current.data, end= ' - ')
            current = current.next

            #
            # print(f"self.head is {self.head.data}")
            # print(f"current.data is: {current.data}")
            #
            # print(f"current.next.data is: {current.next.data}")



        # მონაცემის წაშლა
    def remove_data(self, data):
        current = self.head

        if current and current.data == data:
            self.head = current.next
            current = None
            return

        prev = None

        while current and current.data != data:
            prev = current
            current = current.next

        if current is None:
            return

        prev.next = current.next
        current = None



        # new_node არის Node კლასიდან შემოსული მონაცემის ინსტასი,
        # ახალი შემოსული მონაცემის მნიშვნელობა რომ მიიღოს, current.next უნდა გავუტოლოთ new_node-ს
# ეს არის დააფენდების შემთხვევაში როგორ უნდა მოიქცეს პროგრამა, ანუ ახალი მონაცემის შემოსვლის შეთხვევაში
# ყოველი შემდეგი ელემენტი გაუტოლდება current.next-ს


# ინსტანსის შექმნა
ll = Linkedlist()


ll.append(1)
ll.append(2)
ll.append(3)
ll.append(4)
ll.append(5)
ll.append(6)

print("#############################################")

ll.remove_data(6)
ll.remove_data(1)
print(f"\ndeleted data is {ll.print_data()}")

print(f"ll head is {ll.head.data}")
print(f"ll head next data is {ll.head.next.data}")
print(f"ll head next next data is {ll.head.next.next.data}")
print(f"ll head next next next data is {ll.head.next.next.next.data}")
ll.test(7)


print(f"all data is {ll.print_data()}")

# ll.remove_data(1)
print(f"removed data, rest data is {ll.print_data()}")
ll.remove_data(2)
print(f"removed data, rest data is {ll.print_data()}")



# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
# stach - სტეკი Filo(first in/last out) ან Lifo(lart in/first out)
print("stack#################################################################################################################")
class NodeStack:
    def __init__(self, data):
        self.data = data
        self.next = None

    def __str__(self):
        return self.data
# stack-ში ყოველი ახალი შემოსული ელემენტი აჩოჩებს ძველ ელემენტს და მის ადგილს იკავებს, ძველი ელემენტი კი ინდექსაციით +1 ხდება
# ახალი ელემენტი ზემოდან ედება ქვედა ელემენტს - ამ შემთხვევაში ზედა ელემენტის next იქნება ქვედა ელემენტი


class StackList:
    def __init__(self):
        self.top = None
        self.size = 0
        # head - პირველ ელემენტს აქ ვუწოდებთ - top-s


    def empty(self):
        return self.size == 0
    # დააბრუნებს ცარიელი არის თუ არა სტეკი
    # შევქმენით size ატრიბუტი, რომელსაც გადავეცით 0
    # თუკი მონაცემების size == 0 მაშინ დააბრუნებს რომ იგი ცარიელია
    # ხოლო მონაცემების ჩამატებისას size გაიზრდება იმდენით რამდენ ელემენტსაც შევიტანთ


    # შემდეგი მეთოდია peek რომელსაც შეეძლება გვიჩვენოს გვავს თუ არა რაიმე მონაცემი სტეკში
    def peek(self):
        # თუკი ცარიელია დაბეჭდავს რომ "Stack is empty"
        if self.size == 0:
            return "stack is empty"
        # ხოლო მონაცემი თუ გავქვს შიგნოთ გვიჩვენებს მხოლოდ self.top-ს ანუ იგივე head-ს
        return self.top.data

    # push() მეთოდით ვამატებთ მონაცემს, ყოველი ახალი დამატებული მონაცემი ხდება self.top data
    def push(self, data):
        # პირველრგიში new_node ცვლადს NodeStack კლასის დატას
        new_node = NodeStack(data)
        # რათა, ყოველი ახალი ელემენტი dataში ჩაიყაროს

        # new_node ის ყოველ შემდგომ ელემენტს ვხდით self.top -ს
        new_node.next = self.top
        # რადგანაც ყოველი ახალი ელემენტი იკავებს self.top ის ადგილს
        # new_node.next გავხადეთ None
        # შემდგომ self.top გავხადეთ new_node
        self.top = new_node
        # ახალმა შემოსულმა ელემენტმა დაიკავა selt.topის ადგილიუ

        self.size += 1
        # ბოლოს კი ელემენტების რაოდენობა გავზარდეთ +1 ით



    # ელემენტის ამოშლა: ხდება მხოლოდ ბოლო-self.top ელემენტის ამოშლა
    def pop(self):
        # ჯერ ვამოწმებთ ცარიელია თუ არა, თცარიელია if ბლოკი გაეშვება და გამოგვიტანს რომ ცარიელია
        if self.empty():
            return "stack is empty"

        #თუკი არაა ცარიელი, მაშინ::::

        # self.top.data გახდება popped_data
        popped_data = self.top.data

        # ხოლო თვითონ self.top კი შემდეგი-.next მონაცემი გახდება
        self.top = self.top.next
        # ბოლოს კი ზომას შევამცირებთ ერთით
        self.size -= 1

        # მონაცემის წალშა ხდება, მაშინ როდესაც self.topს ვიტოლებთ მის შემდეგ მონაცემს
        # და ზომას ვამცირებთ ერთით

        # იდეაში უშიუალოდ წაშლა არ ხდება, დაკავშირებული სიიდან მისი შეცვლა ხდება შემდგომი ელემენტით და ზომას ვაპატარავებთ 1ით
        # ელემენტს ვანაცვლებთ და ვიღებთ სიიდან, თუმცა მასზე წვდომა მაინც შეგვიძლია popped_data-ს მეშვეობით, რადგანაც მასში ვინახავთ ამ ელემენტს

        # და დავაბრუნებთ popped_data რომელიც ინახავს იმ მონაცემს რომელიც ამოვაგდეთ
        return popped_data

    def length(self):
        if self.empty():
            return 0
        return self.size


SL = StackList()
print(SL.empty())

# ელემენტების დამატება
SL.push(1)
SL.push(2)
SL.push(3)
SL.push(11)
SL.push(5)
SL.push(12)
SL.push(7)
SL.push(98)
SL.push(9)
print(f"If we have data in stack if will print once on the top data, which is: {SL.top.data}\nIf we don't have it will shows boolean :{SL.empty()}")
print(SL.peek())

# self.top ელემენტის ამშლა
SL.pop()

print(f"we removed self.top data and new self.top is: {SL.peek()}")
# SL.pop()
print(f"we removed self.top data again and new self.top is: {SL.peek()}")

print(SL.length())























