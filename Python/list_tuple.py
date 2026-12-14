list1 = [2,1,10,5,4,6]
list1.append(3)
# print(list1)

x = list1.sort()
# print(x)
# print(list1)

list1.reverse()
# print(list1)

list1.insert(3,6)
# print(list1)

list1.pop(3)
# print(list1)

list1.remove(6)
# print(list1)

#Tuple...
tup = (2,1,10,5,4,6)
# print(type(tup))

#practise problem...
list = []
# print("Enter 5 movie name: ")
# for i in range(5):
#     user = input()
#     list.append(user);
# print(list)

list2 = [1,2,1]
list3 = [1,2,3]
copy_list = list2.copy()
print(copy_list)
copy_list.reverse()

if (copy_list == list2):
    print("Palindrom list");
else:
    print("Not palindrom list");

grade = ('C', 'D', 'A', 'A', 'B', 'B', 'A')
print(grade.count('A'))

grade_list = ['C', 'D', 'A', 'A', 'B', 'B', 'A']
grade_list.sort()
print(grade_list)