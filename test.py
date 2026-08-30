import models as m
import pyperclip


generator = m.CodeGenerator(ignoredList=[])

code = generator.generateCode(1, 8)
pyperclip.copy(code)
print(code)
