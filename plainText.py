import json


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

    def printing(self):
        print("Text: ", self.text_name, self.content, "\n")

    def writing(self, target_file, text_name, content):
        with open(target_file, "a") as f:
            f.write("Text:\n" +
                    "text name: " + json.dumps(text_name) + "\n" +
                    "content: " + json.dumps(content) + "\n\n")

    def deleting(self, target_file):
        pass