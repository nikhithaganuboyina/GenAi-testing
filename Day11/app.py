class Parent:
    def hellop(self):
        print("Hello parent")
class child(Parent):
    def helloc(self):
       print("Hello child")
c=child()
c.hellop()
c.helloc()