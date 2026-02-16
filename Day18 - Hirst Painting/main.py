import colorgram

c = colorgram.extract('image.jpg', 10)
colors = []

for count in c:
    r = count.rgb.r
    g = count.rgb.g
    b = count.rgb.b
    new_tuple=(r, g, b)
    colors.append(new_tuple)

print(colors[0])