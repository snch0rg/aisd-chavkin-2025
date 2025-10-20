import re

def get_digit_word(digit):
    digit_words = {'0': 'ноль', '1': 'один', '2': 'два', '3': 'три', '4': 'четыре',
                   '5': 'пять', '6': 'шесть', '7': 'семь', '8': 'восемь', '9': 'девять'}
    return digit_words[digit]

def process_number(number):
    digits_after_3 = str(number)[2:]
    odd_digits = [d for d in digits_after_3 if int(d) % 2 == 1]
    
    if not odd_digits:
        return None
    
    result = []
    for i, digit in enumerate(odd_digits, 1):
        result.append(get_digit_word(digit) if i % 2 == 1 else digit)
    
    return ' '.join(result)

def main():
    with open('input.txt', 'w', encoding='utf-8') as f:
        f.write("1345 123 305 33333 1000000 27 34567 999999 123456 333 37 13579")
    
    with open('input.txt', 'r', encoding='utf-8') as f:
        text = f.read()
    
    pattern = r'\b[0-9]{2,7}\b'
    numbers = [int(num) for num in re.findall(pattern, text) if 1 <= int(num) <= 1000000 and num[1] == '3']
    
    for number in numbers:
        result = process_number(number)
        if result:
            print(f"Число: {number} → {result}")

if __name__ == "__main__":
    main()