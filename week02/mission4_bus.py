# বাস টিকিট কাউন্টার 🚌
# ঢাকা → চট্টগ্রাম রুটের টিকিট বিক্রি, ছাড়ের হিসাব, বাকি সিট আর দিনের হিসাব রাখে।

# ---------- ১. বাসের তথ্য (শুরুতেই variable বানিয়ে রাখি) ----------
ROUTE = "ঢাকা → চট্টগ্রাম"
TOTAL_SEATS = 40
FARE = 800              # প্রতি টিকিটের ভাড়া
STUDENT_DISCOUNT = 20   # ছাত্র: 20% ছাড়
CHILD_DISCOUNT = 50     # শিশু: 50% ছাড়
GROUP_SIZE = 5          # এত বা তার বেশি টিকিট হলে
GROUP_DISCOUNT = 100    # মোট দাম থেকে আরো ৳100 ছাড়

# দিনের হিসাব রাখার variable
seats_left = TOTAL_SEATS
tickets_sold = 0
total_money = 0

# ---------- ২. while True দিয়ে মেনু ----------
while True:
    print("\n" + "=" * 30)
    print(f"🚌 {ROUTE} | বাকি সিট: {seats_left}")
    print("=" * 30)
    print("১. টিকিট কাটুন")
    print("২. বাকি সিট দেখুন")
    print("৩. আজকের হিসাব")
    print("৪. কাউন্টার বন্ধ করুন")
    choice = input("অপশন দিন: ").strip()

    # ---------- অপশন ১: টিকিট কাটা ----------
    if choice == "1" or choice == "১":
        if seats_left == 0:
            print("হাউসফুল! 🎉 আর কোনো সিট নেই।")
            continue

        # ⭐ বোনাস: "abc" বা "-2" দিলে crash হবে না
        # .isdigit() শুধু তখনই True দেয় যখন সব অক্ষর সংখ্যা (0-9)।
        # "-2" এর '-' সংখ্যা না, তাই সেটাও False হবে।
        qty_text = input("কয়টা টিকিট লাগবে? ").strip()
        if not qty_text.isdigit():
            print("❌ শুধু ধনাত্মক সংখ্যা দিন (যেমন 3)")
            continue
        qty = int(qty_text)
        if qty == 0:
            print("❌ অন্তত 1টা টিকিট নিতে হবে")
            continue

        # বাকি সিটের চেয়ে বেশি চাইলে
        if qty > seats_left:
            print(f"দুঃখিত, মাত্র {seats_left}টা সিট বাকি")
            continue

        print("যাত্রী কোন ধরনের?  1. সাধারণ   2. ছাত্র   3. শিশু")
        ptype = input("ধরন দিন (1/2/3): ").strip()
        if ptype in ("1", "১", "সাধারণ"):
            ptype_name, discount_percent = "সাধারণ", 0
        elif ptype in ("2", "২", "ছাত্র"):
            ptype_name, discount_percent = "ছাত্র", STUDENT_DISCOUNT
        elif ptype in ("3", "৩", "শিশু"):
            ptype_name, discount_percent = "শিশু", CHILD_DISCOUNT
        else:
            print("❌ সঠিক যাত্রীর ধরন দিন")
            continue

        # ছাড়ের হিসাব
        base_price = qty * FARE
        type_discount = base_price * discount_percent // 100
        price = base_price - type_discount
        group_discount = GROUP_DISCOUNT if qty >= GROUP_SIZE else 0
        price -= group_discount

        # হিসাব আপডেট
        seats_left -= qty
        tickets_sold += qty
        total_money += price

        # রসিদ
        print("\n------- 🧾 রসিদ -------")
        print(f"রুট          : {ROUTE}")
        print(f"যাত্রীর ধরন   : {ptype_name}")
        print(f"টিকিট        : {qty}টা × ৳{FARE} = ৳{base_price}")
        if type_discount > 0:
            print(f"{ptype_name} ছাড় ({discount_percent}%) : −৳{type_discount}")
        if group_discount > 0:
            print(f"গ্রুপ ছাড় ({GROUP_SIZE}+ টিকিট) : −৳{group_discount}")
        print(f"মোট দিতে হবে  : ৳{price}")
        print("-----------------------")

        if seats_left == 0:
            print("হাউসফুল! 🎉")

    # ---------- অপশন ২: বাকি সিট ----------
    elif choice == "2" or choice == "২":
        print(f"বাকি সিট: {seats_left}টা")

    # ---------- অপশন ৩: আজকের হিসাব ----------
    elif choice == "3" or choice == "৩":
        print(f"বিক্রি হয়েছে: {tickets_sold}টা টিকিট")
        print(f"মোট আয়     : ৳{total_money}")

    # ---------- অপশন ৪: কাউন্টার বন্ধ ----------
    elif choice == "4" or choice == "৪":
        print("\n📊 শেষ হিসাব")
        print(f"বিক্রি হয়েছে: {tickets_sold}টা টিকিট")
        print(f"বাকি সিট    : {seats_left}টা")
        print(f"মোট আয়     : ৳{total_money}")
        print("কাউন্টার বন্ধ হলো। ধন্যবাদ! 👋")
        break

    # ---------- অন্য কিছু দিলে ----------
    else:
        print("সঠিক অপশন দিন")
