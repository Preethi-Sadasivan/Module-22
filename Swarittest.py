class Reverse:
   def __init__(self, str):
     self.str = str
   def reverse_sentence(self):
     print(self.str[::-1])
sentence = input("Enter a string for reversed version :")
object = Reverse(sentence)
object.reverse_sentence()