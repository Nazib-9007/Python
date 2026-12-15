#Dictionary...
student = {
    "name": "John Doe",
    "id": 10,
    "course": {
        "name": "Optical Communication",
        "code": "ICE4105"
    },
    "year": 2026
}
print(student.get("name"))
print(student["course"]["name"])
print(list(student.keys()))
print(len(student))
x = list(student.items())
print(x[2])
student.update({"city": "Dhaka"})
print(student)

#Set()==> must resture unique value not print the duplicate value...
collection = {1,2,3,1,4,2,"Python", "Typescript", "Python"}
print(collection)
print(len(collection))

newSet = set()
for i in range(5):
    newSet.add(i)
print(newSet)

newSet.remove(4)
print(newSet)

newSet.pop()
print(newSet)

set1 = {1,2,3}
set2 = {2,3,4}
print(set1.union(set2))
print(set1.intersection(set2))
userSet = set ()
for i in range(9):
    userIn = int(input())
    userSet.add(userIn);
print(userSet)

meaning = {
    "table": [
        "a piece of furniture",
        "list of facts and figure"
    ],
    "cat":"a small animal"
}
print(meaning)
print(meaning.get("table"))
subject = {"Python", "Java", "C++", "Python", "Typescript", "Javascript", "C", "C++", "Java","Javascript"}
print(f"Subjects are: {subject}")
print(f"Classroom required for each subject: {len(subject)}")