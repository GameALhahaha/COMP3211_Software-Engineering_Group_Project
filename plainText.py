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
        try:  # check file exist or not
            with open(target_file, "r") as f:
                f.close()
        except FileNotFoundError:
            print("File Not Found!", "\n")
        except Exception as e:
            print("Other errors founded" , e, "\n")
        else:
            with open(target_file, "a") as f:
                f.write("Text:\n" +
                        "text name: " + text_name + "\n" +
                        "content: " + content + "\n\n")
                print("writing done\n")

    def deleting(self, target_file):
        try:
            with open(target_file, "r") as f:
                content = f.read()
        except FileNotFoundError:
            print("File Not Found!", "\n")
        except Exception as e:
            print("Other errors founded" , e, "\n")
        else:
            dtext = (f"Text:\n"
                     f"text name: {self.text_name}\n"
                     f"content: {self.content}\n\n")
            updated_content = content.replace(dtext, "")
            with open(target_file, "w") as f:
                f.write(updated_content)
                print("deleting done\n")


