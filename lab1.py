def read_file(filename):
    with open(filename, 'r', encoding='utf-8') as file:
        return file.read()

def get_digit_word(digit):
    digit_words = {
        '0': 'ноль', '1': 'один', '2': 'два', '3': 'три', '4': 'четыре',
        '5': 'пять', '6': 'шесть', '7': 'семь', '8': 'восемь', '9': 'девять'
    }
    return digit_words.get(digit, digit)

def check_number(number_str):
    if not number_str or not number_str.isdigit():
        return False
    
    number = int(number_str)
    if number < 1 or number > 1000000:
        return False
    
    if len(number_str) < 2 or number_str[1] != '3':
        return False
    
    return True

def process_number(number):
    num_str = str(number)
    digits_after_3 = num_str[2:]
    
    odd_digits = []
    for digit in digits_after_3:
        if int(digit) % 2 == 1:
            odd_digits.append(digit)
    
    if not odd_digits:
        return None
    
    result = []
    for i in range(len(odd_digits)):
        if (i + 1) % 2 == 1:
            result.append(get_digit_word(odd_digits[i]))
        else:
            result.append(odd_digits[i])
    
    return ' '.join(result)

def main():
    filename = 'input.txt'
    
    try:
        text = read_file(filename)
        
        current_number = ""
        found_numbers = []
        
        for char in text:
            if char.isdigit():
                current_number += char
            else:
                if current_number and check_number(current_number):
                    found_numbers.append(int(current_number))
                current_number = ""
        
        if current_number and check_number(current_number):
            found_numbers.append(int(current_number))
        
        if found_numbers:
            for number in found_numbers:
                result = process_number(number)
                if result:
                    print(f"Число: {number} → {result}")
        else:
            print("Подходящие числа не найдены")
            
    except Exception as e:
        print(f"Ошибка: {e}")

if __name__ == "__main__":
    main()
