import contact, event, plainText, task

def create_new_file():
    return open("myPIM.pim", "x")

c1 = str(input())
c2 = str(input())
c3 = str(input())
c = contact.Contact(c1, c2, c3)
c.printing()