from translate import Translator
"""
translates any known language to any known language
"""
translator = Translator(from_lang="English", to_lang="French")  # takes argument of language to convert from and to.
translation = translator.translate("It's complicated")  # takes string of language to convert from
print(translation)