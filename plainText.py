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

    def writing(self, target_file, text_name, content):
        try:  # check file exist or not
            with open(target_file, "r") as f:
                f.close()
        except FileNotFoundError:
            print("File Not Found!", "\n")
            return False
        except Exception as e:
            print("Other errors founded" , e, "\n")
            return False
        else:
            with open(target_file, "a") as f:
                f.write("Text:\n" +
                        "text name: " + text_name + "\n" +
                        "content: " + content + "\n\n")
            return True
