name = str(input("Enter your name: ")).strip()
volume_model_cm3 = float(input("Volume model cm3: "))
material = str(input("pla or abs " )).casefold()
number_of_copies = int(input("Number of copies: "))
post_processing_grinding = input("Do you want a grinding? (yes/no): ").strip().lower()
color = str(input("Colour(white or else): ")).lower().strip()
shipping = str(input("Shipping: (standard/express): ")).lower().strip()

# Перетворюємо в тип бул змінну post_processing_grinding
# if post_processing_grinding in ["yes", "так"]:
#     grinding_needed = True
# else:
#     grinding_needed = False
grinding_needed = post_processing_grinding in ["yes", "так"]

# Базові ціни
# Rate per cm³
if material == "pla":
    material_rate = 0.12  # ціна в доларах за см³
else:
    material_rate = 0.15 # ціна в доларах за см³

post_proc_cost_per_part: float = 1.50 # ціна в доларах за см³

if color == "white":
    color_price = 0.00
else:
    color_price = 0.50
#Доставка
if shipping == "standard":
    shipping_cost_per_part = 1.00
elif shipping == "express":
    shipping_cost_per_part = 2.20
else:
    shipping_cost_per_part = 0.00

# Розрахунок
# material rate залежить від матеріалу
material_cost = volume_model_cm3 * material_rate * number_of_copies
post_proc_cost = (1.5 if post_proc_cost_per_part else 0.0) * number_of_copies
color_cost = (0.0 if color == "white" else 0.50) * number_of_copies
shipping_cost = shipping_cost_per_part * number_of_copies
subtotal = material_cost + post_proc_cost + color_cost + shipping_cost

# Розраховуємо відсоток знижки по величині замовлення
if number_of_copies > 100:
    discount = 0.01
elif number_of_copies < 100:
    discount = 0.00
else:  #1000 або більше
    discount = 0.05

discount_amount = subtotal * discount
total_price = subtotal + discount_amount

print(f"\n--- Підсумок для {name} ---")
print(f"Об’єм моделі в см³ {volume_model_cm3:.2f}")
print(f"Матеріал (pla/abs) {material}")
print(f"Кількість копій {number_of_copies}")
print(f"Постобробка (так/ні) {post_processing_grinding}")
print(f"Колір (білий/інший) {color}")
print(f"Доставка (стандартна/експрес) {shipping}")

print(f"Вартість матеріалу {material_cost:.2f}")
print(f"Вартість постобробки {post_proc_cost:.2f}")
print(f"Вартість кольору {color_cost:.2f}")
print(f"Вартість доставки {shipping_cost:.2f}")
print(f"Знижка {discount_amount:.2f}")
print(f"Загальна вартість послуги {total_price:.2f}")












