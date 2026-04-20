def eng_qisqa_soz(sozlar):
    return min(sozlar, key=len)

sozlar = ["men", "kuch", "yulduz", "kun", "suv"]
print(eng_qisqa_soz(sozlar))
