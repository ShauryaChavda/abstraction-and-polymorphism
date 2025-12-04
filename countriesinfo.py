class India:
    def capital(self):
        print("New Delhi is the capital of India.")
    def language(self):
        print("Hindi is the most spoken language in India.")
    def type(self):
        print("India is a developing country.")
class USA:
    def capital(self):
        print("Washinton, D.C is the capital of The United States of America.")
    def language(self):
        print("Eniglish is the most spoken language in The United States of America.")
    def type(self):
        print("The United States of America is a developed country.")
i=India()
usa=USA()
for a in (i,usa):
    a.capital()
    a.language()
    a.type()