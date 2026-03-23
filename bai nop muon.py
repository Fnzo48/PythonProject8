#1
# Tạo danh sách 4 môn học
subjects = ["Toán", "Lý", "Hóa", "Sinh"]

print("Số lượng môn học:", len(subjects))
for subject in subjects:
    print(subject)
#2
friends = ["Anh", "Bình", "Cường"]

print("Danh sách ban đầu:", friends)

friends.append("Dũng")         # Thêm bạn mới vào cuối
print("Sau khi thêm:", friends)

friends.pop(1)                 # Xóa bạn ở vị trí thứ 2 (index 1)
print("Sau khi xóa:", friends)
#3
colors = ["Red", "Blue", "Green", "Yellow", "Purple"]

print("Danh sách ban đầu:", colors)

try:
    colors.remove("Green")
    print("Sau khi xóa Green:", colors)
except ValueError:
    print("Green không có trong danh sách")
#4
numbers = [3, 1, 4, 1, 5, 9]

print("Danh sách ban đầu:", numbers)

numbers.sort()                 # Sắp xếp tăng dần
print("Sau khi sắp xếp:", numbers)

numbers.reverse()              # Đảo ngược danh sách
print("Sau khi đảo ngược:", numbers)

so_can_dem = 5
count = numbers.count(so_can_dem)
print("Số lần xuất hiện của", so_can_dem, ":", count)
#5
def insertion_sort_desc(arr):
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        while j >= 0 and arr[j] < key:  # giảm dần
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key
    return arr

# Ví dụ danh sách số thực (bạn có thể thay đổi hoặc input từ người dùng)
arr = [3.5, 1.2, 4.8, 2.1, 3.9]
print("Danh sách ban đầu:", arr)
sorted_arr = insertion_sort_desc(arr.copy())
print("Sắp xếp giảm dần:", sorted_arr)
#6
def bubble_sort_with_count(arr):
    count = 0
    n = len(arr)
    for i in range(n):
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                count += 1
    return arr, count

arr = [6, 3, 8, 2, 1]
print("Danh sách ban đầu:", arr)
sorted_arr, swaps = bubble_sort_with_count(arr.copy())
print("Sau khi sắp xếp tăng dần:", sorted_arr)
print("Số lần hoán đổi:", swaps)
#7
def linear_search(arr, target):
    for i in range(len(arr)):
        if arr[i] == target:
            return i
    return -1   # không tìm thấy

arr = [10, 20, 30, 40, 50]
target = 30
index = linear_search(arr, target)
print("Chỉ số của", target, "là:", index)
#8
arr = [5, 8, 12, 7, 15]

found = False
for num in arr:
    if num > 10:
        print("Số đầu tiên lớn hơn 10:", num)
        found = True
        break

if not found:
    print("Không có số nào lớn hơn 10.")
#9
arr = [1, 2, 3, 4, 5, 6, 7, 8, 9]

odd_nums = [x for x in arr if x % 2 == 1]
print("Các số lẻ:", odd_nums)
#10
arr = [1, 2, 3, 4, 5, 6, 7, 8]

even_nums = [x for x in arr if x % 2 == 0]
print("Các số chẵn:", even_nums)
print("Tổng các số chẵn:", sum(even_nums))
#11
arr = [10, 3, 25, 7, 14]

print("Giá trị lớn nhất:", max(arr))
print("Giá trị nhỏ nhất:", min(arr))
#12
m, n = 2, 3   # ví dụ ma trận 2x3

A = [
    [1, 2, 3],
    [4, 5, 6]
]

B = [
    [7, 8, 9],
    [10, 11, 12]
]

C = [[0]*n for _ in range(m)]

for i in range(m):
    for j in range(n):
        C[i][j] = A[i][j] + B[i][j]

print("Ma trận C = A + B:")
for row in C:
    print(row)
#13
s = input("Nhập chuỗi: ").strip().lower()

if s == s[::-1]:
    print("Chuỗi là Palindrome")
else:
    print("Chuỗi không phải là Palindrome")
#14
def count_vowels(s):
    vowels = "aeiou"
    count = 0
    for char in s.lower():
        if char in vowels:
            count += 1
    return count

s = "Hello World"
print("Số nguyên âm:", count_vowels(s))
#15
s = input("Nhập chuỗi: ")

# Cách 1: dùng slicing
reversed_s1 = s[::-1]
print("Đảo ngược bằng slicing:", reversed_s1)

# Cách 2: không dùng slicing
reversed_s2 = ""
for char in s:
    reversed_s2 = char + reversed_s2
print("Đảo ngược không dùng slicing:", reversed_s2)
