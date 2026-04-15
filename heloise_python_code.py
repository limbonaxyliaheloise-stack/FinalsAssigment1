family = ["mom", "dad", "brother"]

family.append("sister")
family.remove("dad")
family.sort()

print("List:", family)


members = ("mom", "dad", "brother")

print("Tuple:", members)
print("Explanation: Tuple cannot be changed because it is immutable.")


family_set = {"mom", "dad", "brother"}

family_set.add("sister")
family_set.remove("dad")

print("Set:", family_set)


student = {
    "name": "Heloise",
    "age": 19
}

student["grade"] = 12
student["age"] = 20

print("Keys:", student.keys())
print("Dictionary:", student)
