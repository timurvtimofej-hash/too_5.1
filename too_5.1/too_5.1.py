# Ülessanne 4. Keskmine arv
def average(numbers):
    if len(numbers) == 0:
        return None
    return sum(numbers) / len(numbers)
print(average([2, 4, 9]))
print(average([]))
print(average([10, 20, 30]))
#Ülessanne 5. Suurim ja väikseim
def min_max(numbers):
    return min(numbers), max(numbers)
print(min_max([5, -2, 9]))
print(min_max([1, 7, 3]))
#Ülessanne 10. Liigaasta
def is_year_leap(year):
    if year % 400 == 0:
        return True
    elif year % 100 == 0:
        return False
    elif year % 4 == 0:
        return False
print(is_year_leap(2024))
print(is_year_leap(1900))
print(is_year_leap(2000))
#Ülessanne 19. Alg- ja kordarvud
def is_prime(number):
    if number < 2:
        return False
    jagajad = []
    for i in range(2, number):
        if number % i == 0:
            jagajad.append(i)
    if len(jagajad) > 0:
        print("Jagajad:", *jagajad)
        return False
    return True
print(is_prime(7))
print(is_prime(12))
print(is_prime(17))
print(is_prime(20))
#Ülessanne 20. XOR-krüpteerimine
def XOR_cipher(text, key):
    result = ""
    for letter in text:
        result += chr(ord(letter) ^ key)
    return result
def XOR_uncipher(text, key):
    result = ""
    for letter in text:
        result += chr(ord(letter) ^ key)
    return result
print(XOR_cipher("Tere", 5))
print(XOR_cipher("Hello", 3))
print(XOR_uncipher("Q`w`", 5))
print(XOR_uncipher("Kfool", 3))
