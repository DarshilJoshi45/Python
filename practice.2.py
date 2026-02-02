"""Dictionary
---------------------------
    Create Dictionary store 10 different types of detail about you. 
    add dob into it.
    display Dictionary
    remove dob from Dictionary 
    get only keys 
    get only values 
    update age key 
    update city key using update method 
    copy Dictionary into another Dictionary using shallow copy technique
    empty copied Dictionary 
    display empty Dictionary """ 

Darshil = {"Name":"Darshil","Age":18,"Weight":74,"Collage":"GMIU","Course":"IT","Height":5.7,"Sport":"Basketball","SGPI":7,"Address code":364001,"Mobile":9054775595}
print(Darshil)

Darshil.update({"DOB":19-12-2007})
print(Darshil)

Darshil.pop("DOB")
print(Darshil)

print(Darshil.keys())
print(Darshil.values())

Darshil.update({"Age":19})
print(Darshil)

Darshil2 = Darshil.copy()
Darshil2.clear()

print("Darshil2",Darshil2)
print("Darshil",Darshil)