class PlainText:
    text_name = ""
    content = ""

    def getText_name(self):
        return self.text_name

    def getContent(self):
        return self.content

    def __init__(self, text_name, content):
        self.text_name = text_name
        self.content = content

    def writing(self, target_file, text_name, content):     #check file exist or not
        with open(target_file, "w") as f:
            f.write("text_name: " + text_name + ": \n" +
                    "content: " + content + "\n")

