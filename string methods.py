# rstrip
a="????soumen?????"
print(a.rstrip("?"))
#upper
a="soumen"
print(a.upper())
#lower
a="soumen"
print(a.lower())
#replace
a="soumen and ram is a good boy"
print(a.replace("ram","shyam"))
#split
a="soumen  and ram is a  goodboy"
print(a.split("  "))
#capitalize
a="intro to data science"
print(a.capitalize())
a="intro to daTa scieNce"
print(a.capitalize())
#center
a="welcome to my home."
print(len(a))
print(a.center(40))
print(len(a.center(40)))
#count
a="soumen is very very good boy"
print(a.count("very"))
#endswith
a="welcome to my home!!"
print(a.endswith("!!"))
b="welcome to my home!!"
print(b.endswith("??"))
#find
a="soumen is a good boy.he is honest"
print(a.find("is"))
b="soumen is a good boy.he is honest"
print(b.find("ishh"))
#index
a="he is a good boy. boy is honest"
print(a.index("boy"))
c="soumen is a good boy.he is honest"
# print(c.index("boys"))
#isalnum
a="hiwhatsup"
print(a.isalnum())
b="hi whats up"
print(b.isalnum())
#isalpha
a="soumen"
print(a.isalpha())
b="soumen12"
print(b.isalpha())
#islower
a="hi soumen"
print(a.islower())
#isprintable
a="soumen is a good boy"
print(a.isprintable())
b="soumen is a good boy\n"
print(b.isprintable())
#isspace
a=" "
print(a.isspace())
b="hi"
print(b.isspace())
c=""
print(c.isspace())
#istitle
a="He Is A Good Boy"
print(a.istitle())
b="He Is a Good boy"
print(b.istitle())
#isupper
a="SOUMEN IS A BOY"
print(a.isupper())
b="SOUMEN iS A BoY"
print(b.isupper())
#stratswith
a="python is a language"
print(a.startswith("python"))
b="python is a com language"
print(b.startswith("is"))
#swapcase
a="Soumen Is A Good Boy"
print(a.swapcase())
#title
a="His name is Soumen"
print(a.title())







