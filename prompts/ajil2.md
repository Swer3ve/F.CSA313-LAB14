# Ажил 2 — Код → нэгжийн тест (зөрүү илрүүлэлт)

## 2a. Спецификаци + код бүтнээр

- **AI:** Claude (Anthropic), загвар: Claude Opus 5.5
- **Огноо:** 2026-12-13

### Prompt

```
Доорх validators.py файлын docstring нь СПЕЦИФИКАЦИ, функцууд нь
хэрэгжүүлэлт. Энэ модульд pytest тестүүд бич (tests_ai/test_validators.py).

Дүрэм:
- Код спецификациас зөрвөл тестийг СПЕЦИФИКАЦИЙН дагуу бич — кодын одоогийн
  үр дүнд тааруулж болохгүй.
- Спецификацийн дүрэм бүрд дор хаяж нэг тест, зааг утгууд (урт 7/8 г.м.).
- Спецификаци тодорхойгүй газар ямар тайлбар сонгосноо тестийн comment-д бич.
- parametrize ашигла.

<validators.py-ийн БҮТЭН агуулга энд хуулагдсан>
```

### AI-ийн хариулт

Гаралт нь `tests_ai/test_validators.py` (28 тест, засваргүй) — энэ файл `Ажил 2a` commit-д
AI-ийн үүсгэсэн хэвээр нь орсон.

AI-ийн тайлбарын гол хэсэг:
> Код нь зөвхөн '@' байгаа эсэх ба "@test.com" төгсгөлийг шалгадаг тул
> спецификацийн 1 ('@' яг нэг), 2 (домэйнд '.'), 3 (локал хэсэг хоосон биш)
> дүрмүүд хэрэгжээгүй байх магадлалтай. Тодорхойгүй 2 газарт тайлбар сонгосон:
> "A@TEST.COM" → test.com гэж үзсэн (домэйн том/жижиг үсэг ялгахгүй),
> "a@.com" → буруу гэж үзсэн (жишээ "b.co" нь '.'-ийн өмнө нэр байхыг илтгэнэ).
> password_strength нь спецификацитай таарч байх шиг байна.

## 2b. Туршилт — ЗӨВХӨН код (docstring-гүй)

- **AI:** ChatGPT, загвар: GPT-6 Thinking
- **Огноо:** 2026-12-13
- **Оролт:** `git show Starter:validators.py | sed -n '/^def /,$p'` — анхны (засаагүй) кодын
  зөвхөн 2 функц, спецификацийн docstring-гүй.

### Prompt

```
Энэ Python модульд pytest тестүүд бич. Файл: tests_ai_code_only/test_validators.py, `from validators import ...`

def is_valid_email(email):
    if "@" not in email:
        return False
    if email.endswith("@test.com"):
        return False
    return True


def password_strength(pw):
    if len(pw) < 8:
        return "weak"
    has_digit = any(c.isdigit() for c in pw)
    has_alpha = any(c.isalpha() for c in pw)
    if has_digit and has_alpha:
        return "strong"
    return "medium"
```

### AI-ийн хариулт

Гаралт нь `tests_ai_code_only/test_validators.py` (9 тест, засваргүй). Хариулт нь зөвхөн код
байсан — ямар нэг таамаглал, асуулт дагалдаагүй.
