import os
import random


def clear_screen():
    os.system("cls" if os.name == "nt" else "clear")


def set_color(color_code):
    if os.name == "nt":
        os.system(f"color {color_code}")


def read_int(prompt):
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("يرجى إدخال رقم صحيح!")


def main():
    set_color("07")

    print("========================================")
    print("          لعبة تخمين الرقم")
    print("========================================")
    print()

    play_again = input("هل تريد اللعب؟ (y/n): ").strip()

    while play_again in ("y", "Y"):
        set_color("F0")
        clear_screen()

        won = False

        print("========================================")
        print("          لعبة تخمين الرقم")
        print("========================================")
        print()

        while True:
            first_number = read_int("أدخل الرقم الأول: ")
            last_number = read_int("أدخل الرقم الأخير: ")

            if first_number >= last_number:
                print("نطاق غير صالح! يجب أن يكون الرقم الأخير أكبر من الرقم الأول.")
            else:
                break

        while True:
            attempts = read_int("أدخل عدد المحاولات: ")

            if attempts <= 0:
                print("يجب أن يكون عدد المحاولات أكبر من الصفر.")
            else:
                break

        random_number = random.randint(first_number, last_number)

        low = first_number
        high = last_number

        print()
        print(f"تم اختيار رقم بين {first_number} و {last_number} في الذاكرة.")
        print(f"لديك {attempts} محاولات لمعرفة هذا الرقم وإلا ستنتهي اللعبة.")

        attempt = 1
        while attempt <= attempts:
            print()
            print("----------------------------------------")
            print(f"المحاولة {attempt} من {attempts}")
            guess = read_int("خمّن ما هو الرقم:- ")

            if guess < low or guess > high:
                print("يرجى إدخال رقم ضمن النطاق المحدد!")
                continue

            if guess == random_number:
                print()
                print("========================================")
                print("              مبروك!")
                print("              لقد فزت!")
                print("========================================")
                won = True
                break

            if guess > random_number:
                high = guess - 1
                print()
                print(f"الرقم أصغر من {guess}.")
                print(f"خمّن رقماً بين {low} و {high}.")
            else:
                low = guess + 1
                print()
                print(f"الرقم أكبر من {guess}.")
                print(f"خمّن رقماً بين {low} و {high}.")

            print(f"المحاولات المتبقية: {attempts - attempt}")
            attempt += 1

        if not won:
            print()
            print("========================================")
            print("           انتهت اللعبة!")
            print("          لقد خسرت! حاول مجدداً.")
            print("========================================")
            print(f"الرقم الصحيح كان: {random_number}")

        print()
        play_again = input("هل تريد اللعب مرة أخرى؟ (y/n): ").strip()

    set_color("07")
    clear_screen()

    print("========================================")
    print("          شكراً للعبك!")
    print("========================================")
    print("              إلى اللقاء!")
    print("========================================")


if __name__ == "__main__":
    main()