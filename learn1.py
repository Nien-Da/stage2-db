#huynh thinh da2
name="nien 100k"
age=10
height=1.78
subjects=["toan","ly","hoa"]
scores={"toan":4,"ly":6.3,"hoa":8}
print('ten la: '+name)
print('tuoi: '+str(age)+'\n va chieu cao: '+str(height))
#cau dieu kien
if age>=18:
    print('Adult')
elif age<18 and age>=13:
    print('Teenager')
else:
    print('child')
#vong lap
for i in subjects:
    print(i)
n=1
while n<=10:
    print(n)
    n+=1
#function
def caculate_average(scores_list):
    return sum(scores_list)/len(scores_list)

def highest_score(scores_list):
    return max(scores_list)

print("diem trung binh: "+str(caculate_average(scores.values())))
print(f"Diem TB: {caculate_average(scores.values()):.2f}")

print(f"diem cao nhat: {highest_score(scores.values()):.2f}")

#OOP
# class Student:
#     def __init__(self,name,mssv,scores):
#         self.name=name
#         self.mssv=mssv
#         self.scores=scores
#     def calculate_gpa(self):
#         return sum(self.scores)/len(self.scores)
    
#     def print_info(self):
#         print(f"Ten:  {self.name}- MSSV: {self.mssv} - Gpa: {self.calculate_gpa()} - kha nang: {"Pass" if self.calculate_gpa()> 6.5 else 'Fail'}")

# #oop inheritance
# class GraduateStudent(Student):
#     def is_eli(self):
#         return self.calculate_gpa()>=6.5

# s1=Student("nien","SV001",[8,9,7])
# s2=Student("Thinh","SV002",[4,8,5])
# s3=Student("Baob","SV003",[8.6,6.5,7])

# d1=GraduateStudent("Haa","SV004",[8,4,8])
# d2=GraduateStudent("gay","SV005",[7,7,3])
# s1.print_info()
# if d1.is_eli():
#     print('ok')

# scores_list = list(scores.values()) 
# print(scores_list)

#1
class Student:
    def __init__(self,name,mssv,scores):
        self.__name=name
        self.__mssv=mssv
        self.__scores=scores
    def calculate_gpa(self):
        return sum(self.__scores)/len(self.__scores)
    def print_info(self):
        print(f"Ten: {self.__name} - MSSV: {self.__mssv} - GPA:{self.calculate_gpa()} - {"Pass" if self.calculate_gpa()>=5 else "Fail"}")

#2
class GraduateStudent(Student):
    def is_eligible_for_internship(self):
        return self.calculate_gpa()>6.5
#3
s1 = Student("Nien", "SV001", [6,7,8])
s2 = Student("Thinh", "SV002", [4,8,5])
s3 = Student("Baob", "SV003", [8.6,6.5,7])

# GraduateStudent
d1 = GraduateStudent("Haa", "SV004", [8,4,8])
d2 = GraduateStudent("Gay", "SV005", [7,7,3])

# Gộp tất cả vào list
all_students = [s1, s2, s3, d1, d2]

for student in all_students:
    student.print_info()   # in info chung
    if isinstance(student, GraduateStudent):  # kiểm tra nếu là GraduateStudent
        eligible = "Eligible for internship" if student.is_eligible_for_internship() else "Not eligible"
        print(eligible)
    print("-"*40)  # line để dễ nhìn