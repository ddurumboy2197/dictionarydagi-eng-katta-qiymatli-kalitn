def eng_katta_qiymatli_kalit(dictionary):
    return max(dictionary, key=dictionary.get)

dictionary = {"a": 10, "b": 20, "c": 30, "d": 40, "e": 50}
print(eng_katta_qiymatli_kalit(dictionary))  # Chiqaradi: e
