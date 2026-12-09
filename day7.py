#STRING
#a)string creation
name='py'
print(name)
name="py"
print(name)
name='''py'''
print(name)
name="""py"""
print(name)
#b)String method
#i.upper()
name="Python proGRAming"
print(name.upper())

#ii.lower()
print(name.lower())

#iii.strip()
name="   python   "
print(name.strip())
print(name.lstrip())
print(name.rstrip())

#iv.split()
m="java python c c++"
r=m.split()
print(r)
data="apple,banana,orange"
print(data.split(","))

#v.title()
name='PYTHON program'
print(name.title())

#vi.join()
w=["python","java","c++"]
r=" ".join(w)
print(r)

#vii.replace()
m="I like Java"
r=m.replace("Java","Python")
print(r)

#viii.find()
n="Python Program"
print(n.find("P"))
print(n.find("Program"))

#ix.index()
print(n.index("P"))
print(n.index("Program"))

#x.count()
print(n.count("P"))

#xi.startswith()
print(n.startswith("Python"))

#xii.endswith()
f="student.pdf"
print(f.endswith(".pdf"))

#xiii.isalpha()
print(n.isalpha())

#xiv.isdigit()
n="123"
print(n.isdigit())























      
      

















      
