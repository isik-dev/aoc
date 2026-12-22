

p1 = 0
p2 = 0
with open("2015/day_2.txt", mode="r", encoding="utf-8") as file:
    for line in file:

        # Part one

        sl = line.strip()
        #print(f"{sl=}")

        o = sl.split("x")
        #print(f"{o=}")

        l, w, h = o

        #print(f"{l=}")
        #print(f"{w=}")
        #print(f"{h=}")


        lw = int(l)*int(w) 
        wh = int(w)*int(h)
        hl = int(h)*int(l)

        surface_area = 2*lw + 2*wh + 2*hl
        sm_area = min(lw, wh, hl)
        #print(f"{surface_area=}")
        p1 += surface_area + sm_area



        # Part two
        smallest_two = sorted([int(l), int(w), int(h)])[:2]
        present_ribbon = smallest_two[0]*2 + smallest_two[1]*2
        bow_ribbon = int(l)*int(w)*int(h)

        p2 += present_ribbon + bow_ribbon

print(f"{p1=}")
print(f"{p2=}")
