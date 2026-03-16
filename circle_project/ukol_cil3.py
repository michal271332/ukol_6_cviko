import ukolcil3fce
import ukolcil3vykresleni

circle_1 = {"x": 0, "y": 0, "r": 2}
circle_2 = {"x": 3, "y": 0, "r": 1}


alb = ukolcil3fce.has_intersection(circle_1, circle_2)
fr = alb["is_intersection"]
num = alb["intersections_count"]

if fr == True:
    print(f"Kružnice se protínají a mají {num} průniky")
else:
    print("Kruznice se neprotinaji")

ukolcil3vykresleni.vykres_kruznic(circle_1, circle_2)